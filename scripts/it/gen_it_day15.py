"""Generate content/it/days/day15.json and content/it/en/day15_en.txt (IT Edition day 15 = 2027-01-15).

Usage (from the project folder):
    python scripts/it/gen_it_day15.py content/it/days/day15.json content/it/en/day15_en.txt
    python scripts/add_en.py content/it/days/day15.json content/it/en/day15_en.txt
    python scripts/it/verify_it_day.py content/it/days/day15.json

Prompts: content/it/candidates_days7-30.json, ids i15r1..i15r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases (empty En = same as Ru, filled by it_util_d14_17.fill).
Shares are eyeball estimates (unverified). Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d14_17 import fill  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i15r1 Unix/Linux terminal command ----------------
# Golden: en.wikipedia.org/wiki/Cowsay (read 2026-12-31): "a program that generates ASCII art pictures of a cow with
# a message"; original author Tony Monroe; first released in 1999.
R1 = """
ls | эл эс, лс | 0.22
cd | си ди | 0.12
grep | греп, грэп | 0.09
cat | кэт, кат | 0.06
rm | рм, remove | 0.06
pwd | пвд | 0.045
mkdir | мкдир, make directory | 0.04
cp | копировать | 0.035
mv | move | 0.035
chmod | чмод | 0.04
sudo | судо | 0.05
echo | эхо | 0.03
touch | тач | 0.025
find | файнд | 0.035
sed | сэд | 0.025
awk | ок, awk | 0.025
tar | тар | 0.03
ssh | ссш | 0.035
curl | курл | 0.025
wget | вгет | 0.02
ps | | 0.02
kill | килл | 0.025
top | топ | 0.02
htop | | 0.008
man | ман | 0.02
head | | 0.012
tail | | 0.015
less | | 0.012
more | | 0.006
wc | | 0.012
sort | | 0.012
uniq | | 0.008
cut | | 0.006
tr | | 0.004
diff | дифф | 0.01
chown | чаун | 0.015
chgrp | | 0.003
ln | | 0.008
df | | 0.012
du | | 0.012
free | | 0.005
uname | юнейм | 0.008
whoami | ху ам ай | 0.01
date | | 0.006
cal | | 0.003
history | | 0.008
alias | | 0.006
export | | 0.006
source | | 0.004
which | | 0.006
whereis | | 0.003
xargs | | 0.008
tee | | 0.003
ping | пинг | 0.025
ifconfig | | 0.01
netstat | | 0.006
scp | | 0.008
rsync | | 0.008
systemctl | | 0.01
journalctl | | 0.004
apt | | 0.01
apt-get | apt get | 0.01
yum | | 0.004
dnf | | 0.003
pacman | | 0.003
git | гит | 0.025
vim | вим | 0.015
nano | нано | 0.012
exit | | 0.008
clear | | 0.01
ls -la | ll | 0.005
passwd | | 0.004
useradd | | 0.002
su | | 0.006
who | | 0.004
last | | 0.0015
uptime | | 0.005
dmesg | | 0.004
env | | 0.004
printenv | | 0.002
lsof | | 0.004
strace | | 0.002
dd | | 0.008
nohup | | 0.004
screen | | 0.003
tmux | | 0.008
crontab | cron | 0.006
watch | | 0.002
basename | | 0.002
dirname | | 0.0015
realpath | | 0.001
stat | | 0.003
file | | 0.003
strings | | 0.0015
hexdump | | 0.002
xxd | | 0.002
od | | 0.0008
split | | 0.002
paste | | 0.0012
join | | 0.001
comm | | 0.0008
fold | | 0.0008
yes | | 0.003
seq | | 0.002
printf | | 0.002
sleep | | 0.004
time | | 0.003
timeout | | 0.0012
nice | | 0.002
renice | | 0.0008
jobs | | 0.003
fg | | 0.002
bg | | 0.002
disown | | 0.0008
lscpu | | 0.002
lsblk | | 0.004
mount | | 0.006
umount | | 0.003
fdisk | | 0.003
mkfs | | 0.0012
fsck | | 0.002
id | | 0.002
groups | | 0.0015
tty | | 0.001
stty | | 0.0006
tput | | 0.0006
reset | | 0.0008
factor | | 0.0008
shuf | | 0.0008
bc | | 0.002
rev | | 0.0012
tac | | 0.0012
nl | | 0.0006
banner | | 0.0006
fortune | | 0.001
sl | steam locomotive | 0.0008
cowsay | коусей, коусэй, cow say | 0.002
"""
ROWS1 = [
    ("dir", "это команда Windows, а не Unix или Linux", "a Windows command, not Unix or Linux"),
    ("cls", "это команда Windows, а не Unix или Linux", "a Windows command, not Unix or Linux"),
    ("ipconfig", "это команда Windows, а не Unix или Linux", "a Windows command, not Unix or Linux"),
    ("powershell", "это оболочка Windows, а не команда Unix", "a Windows shell, not a Unix command"),
    ("firefox", "это программа с окном, а не команда терминала", "a program with a window, not a terminal command"),
    ("chrome", "это программа с окном, а не команда терминала", "a program with a window, not a terminal command"),
    ("bash", "это оболочка, а не команда", "a shell, not a command"),
    ("терминал", "нужна конкретная команда", "terminal", "a specific command is needed"),
    ("команда", "нужна конкретная команда", "command", "a specific command is needed"),
]

# ---------------- i15r2 open-source license ----------------
# Golden: en.wikipedia.org/wiki/Beerware (read 2026-12-31): "Beerware is a tongue-in-cheek software license with
# permissive terms."; text titled "THE BEER-WARE LICENSE" (Revision 42): "As long as you retain this notice you can do
# whatever you want with this stuff."; author is the Danish developer known for FreeBSD (Poul-Henning Kamp).
R2 = """
MIT | mit license, мит, лицензия mit | 0.25
GPL | gnu gpl, gplv3, gpl3, gplv2, gpl2, gpl v3, gpl v2, general public license, гпл | 0.16
Apache 2.0 | apache, apache license, apache-2.0, apache 2, апач, апаче | 0.15
BSD | bsd 3-clause, bsd-3-clause, bsd 2-clause, bsd-2-clause, bsd license, freebsd license, 3-clause bsd, 2-clause bsd, бсд | 0.08
LGPL | lesser gpl, gnu lgpl, lgplv3, lgpl 3, лгпл | 0.03
AGPL | agpl-3.0, agplv3, affero gpl, aGPL, агпл | 0.03
MPL | mozilla public license, mpl 2.0, mpl-2.0, мозилла | 0.02
Creative Commons | cc by, cc-by, cc by-sa, cc0, cc by 4.0, cc-by-sa, креатив коммонс | 0.02
Unlicense | the unlicense | 0.02
WTFPL | do what the fuck you want to, do what the f*** you want to, wtf public license | 0.02
Public domain | паблик домейн, общественное достояние | 0.012
ISC | isc license | 0.006
EPL | eclipse public license, eclipse, epl-2.0, epl 2.0 | 0.005
CDDL | common development and distribution license | 0.003
Artistic License | artistic, perl license | 0.004
Zlib | zlib license, libpng license | 0.004
Boost Software License | boost, bsl-1.0, boost license, буст | 0.004
OFL | sil open font license, open font license | 0.003
Beerware | beer-ware, beer ware, beerware license, пивная лицензия | 0.002
0BSD | zero clause bsd, zero-clause bsd | 0.001
Python Software Foundation License | psf license, psf, python license | 0.003
Ruby License | ruby, лицензия ruby | 0.002
PostgreSQL License | postgresql, postgres license | 0.002
Apple Public Source License | apsl | 0.001
CeCILL | cecill | 0.0008
EUPL | european union public licence, european union public license | 0.003
Mulan PSL | mulan, mulan permissive software license | 0.0008
GNU FDL | gfdl, gnu free documentation license, fdl | 0.003
Common Public License | cpl | 0.001
IBM Public License | ipl | 0.001
Sleepycat License | sleepycat, berkeley db license | 0.0006
OpenSSL License | openssl | 0.002
curl License | curl | 0.0008
MIT-0 | mit 0, mit no attribution | 0.001
JSON License | json, good not evil, the json license | 0.0012
Vim License | vim, charityware | 0.0008
NCSA License | ncsa | 0.0006
Unicode License | unicode | 0.0008
X11 License | x11, x license | 0.001
Open Software License | osl | 0.0008
Academic Free License | afl | 0.0008
Microsoft Public License | ms-pl, mspl | 0.001
Microsoft Reciprocal License | ms-rl | 0.0006
Eiffel Forum License | eiffel | 0.0005
W3C License | w3c software license, w3c | 0.0008
Free Art License | | 0.0006
Open Database License | odbl | 0.001
Zope Public License | zpl | 0.0006
Netscape Public License | npl | 0.0006
Tcl License | tcl/tk license | 0.0005
Apache 1.1 | apache license 1.1 | 0.0008
Educational Community License | ecl | 0.0005
GPL with classpath exception | classpath exception | 0.0008
Open Government Licence | ogl | 0.0006
Hippocratic License | | 0.0005
"""
ROWS2 = [
    ("sspl", "это лицензия с доступным исходным кодом, но не открытая по определению OSI", "server side public license", "a source-available license, not open source by the OSI definition"),
    ("busl", "это лицензия с доступным исходным кодом, но не открытая по определению OSI", "business source license", "a source-available license, not open source by the OSI definition"),
    ("commons clause", "это ограничение, а не открытая лицензия", "a restriction, not an open-source license"),
    ("proprietary", "это закрытая лицензия", "a closed license"),
    ("eula", "это пользовательское соглашение, а не открытая лицензия", "a user agreement, not an open-source license"),
    ("copyright", "это право, а не лицензия", "a right, not a license"),
    ("лицензия", "нужно назвать конкретную лицензию", "license", "name a specific license"),
    ("open source", "это название подхода, а не лицензии", "the name of an approach, not a license"),
]

# ---------------- i15r3 computer vision task ----------------
# Golden: en.wikipedia.org/wiki/Optical_flow (read 2026-12-31): "James J. Gibson gave it its most influential
# treatment, publishing his theory in 1947"; the page adds that he coined the name in 1950.
R3 = """
Image classification | классификация изображений, классификация, распознавание изображений, image recognition | 0.22
Object detection | детекция объектов, обнаружение объектов, детекция, detection | 0.16
Semantic segmentation | семантическая сегментация, segmentation, сегментация, image segmentation, сегментация изображений | 0.07
Instance segmentation | сегментация экземпляров, инстанс сегментация | 0.025
Panoptic segmentation | паноптическая сегментация | 0.006
Face recognition | распознавание лиц, facial recognition, face id | 0.06
Face detection | детекция лиц, обнаружение лиц | 0.03
OCR | optical character recognition, распознавание текста, оптическое распознавание символов, распознавание символов, text recognition | 0.06
Pose estimation | оценка позы, human pose estimation, pose detection | 0.025
Image captioning | описание изображений, подписи к изображениям | 0.02
Image generation | генерация изображений, text-to-image, text to image, text-to-image generation | 0.025
Super-resolution | super resolution, суперразрешение, повышение разрешения, upscaling | 0.015
Image inpainting | inpainting, инпейнтинг, восстановление изображений | 0.01
Style transfer | neural style transfer, перенос стиля | 0.012
Object tracking | tracking, трекинг объектов, трекинг, video tracking | 0.025
Optical flow | оптический поток, оптическое течение | 0.002
Depth estimation | оценка глубины, monocular depth estimation | 0.01
3D reconstruction | 3d реконструкция, трёхмерная реконструкция, 3d-реконструкция | 0.01
Image denoising | denoising, шумоподавление, удаление шума | 0.006
Image colorization | colorization, колоризация | 0.006
Image retrieval | поиск изображений, поиск по изображению, reverse image search | 0.008
Visual question answering | vqa, визуальные вопросы-ответы | 0.008
Scene text recognition | str, распознавание текста на сцене | 0.003
Action recognition | распознавание действий, activity recognition | 0.008
Gesture recognition | распознавание жестов | 0.006
Emotion recognition | facial expression recognition, распознавание эмоций | 0.008
Anomaly detection | поиск аномалий, обнаружение аномалий | 0.008
Keypoint detection | детекция ключевых точек, landmark detection, facial landmark detection | 0.006
Edge detection | детекция границ, поиск границ, выделение границ, canny | 0.012
Feature matching | сопоставление признаков, feature detection | 0.004
Image stitching | сшивка изображений, panorama stitching, панорама | 0.003
Image registration | регистрация изображений | 0.003
Visual odometry | визуальная одометрия | 0.002
SLAM | slam, одновременная локализация и построение карты | 0.004
Structure from motion | sfm | 0.002
Person re-identification | re-identification, reid, person reid, реидентификация | 0.003
Crowd counting | подсчёт людей, подсчет людей | 0.002
Lane detection | детекция полос, распознавание дорожной разметки | 0.003
Traffic sign recognition | распознавание дорожных знаков | 0.002
License plate recognition | anpr, alpr, распознавание номеров, распознавание автомобильных номеров | 0.008
Handwriting recognition | распознавание рукописного текста, распознавание рукописи | 0.008
Barcode recognition | qr code reading, чтение штрихкодов, считывание qr | 0.003
Image matting | matting, матирование | 0.002
Background removal | удаление фона, background subtraction | 0.004
Video classification | классификация видео | 0.004
Video summarization | суммаризация видео | 0.001
Video object segmentation | | 0.001
Saliency detection | saliency, детекция значимости | 0.002
Texture analysis | анализ текстур | 0.001
Image deblurring | deblurring, устранение размытия | 0.003
Image dehazing | dehazing | 0.0008
Medical image analysis | анализ медицинских изображений | 0.006
Change detection | обнаружение изменений | 0.002
Visual grounding | | 0.001
Zero-shot classification | zero shot classification | 0.001
Image-to-image translation | image to image translation, pix2pix | 0.004
Face verification | верификация лиц | 0.003
Deepfake generation | face swap, deepfake, дипфейк, замена лица | 0.004
Hand tracking | | 0.0012
Gaze estimation | eye tracking, gaze tracking, оценка взгляда | 0.0012
Image quality assessment | iqa | 0.0012
Visual place recognition | | 0.0008
Object counting | подсчёт объектов, подсчет объектов, counting | 0.003
Image enhancement | улучшение изображений | 0.004
Human parsing | | 0.0005
"""
ROWS3 = [
    ("yolo", "это модель, а не задача", "a model, not a task"),
    ("opencv", "это библиотека, а не задача", "a library, not a task"),
    ("cnn", "это архитектура, а не задача", "an architecture, not a task"),
    ("resnet", "это модель, а не задача", "a model, not a task"),
    ("машинное обучение", "это область, а не задача", "machine learning", "a field, not a task"),
    ("compute vision", "это название области, а не задачи", "computer vision", "the name of the field, not a task"),
    ("компьютерное зрение", "это название области, а не задачи", "the name of the field, not a task"),
    ("nlp", "это другая область", "another field"),
]

# ---------------- i15r4 type of regression ----------------
# Golden: en.wikipedia.org/wiki/Tobit_model (read 2026-12-31): "The term was coined by Arthur Goldberger in reference
# to James Tobin." Footnote: the name may be a blend of "Tobin's probit", or a reference to a Herman Wouk novel;
# Goldberger never confirmed which.
R4 = """
Linear regression | linear, линейная, линейная регрессия, simple linear regression, multiple linear regression, ols, мнк, метод наименьших квадратов, ordinary least squares | 0.3
Logistic regression | logistic, логистическая, логистическая регрессия, logit, logit regression, логит | 0.25
Polynomial regression | polynomial, полиномиальная, полиномиальная регрессия | 0.07
Ridge regression | ridge, гребневая регрессия, ридж, l2 regularization, tikhonov regression | 0.045
Lasso regression | lasso, лассо, l1 regularization | 0.045
Elastic Net | elasticnet, elastic net regression, эластичная сеть | 0.03
Stepwise regression | stepwise, пошаговая регрессия | 0.008
Quantile regression | quantile, квантильная регрессия | 0.008
Poisson regression | poisson, пуассоновская регрессия, регрессия пуассона | 0.01
Negative binomial regression | negative binomial | 0.003
Cox regression | cox, cox proportional hazards, регрессия кокса, пропорциональные риски | 0.008
Probit regression | probit, пробит | 0.008
Tobit regression | tobit, тобит, tobit model | 0.002
Ordinal regression | ordinal, порядковая регрессия, ordered logit | 0.006
Multinomial regression | multinomial, softmax regression, мультиномиальная регрессия, multinomial logistic regression | 0.005
Bayesian regression | bayesian linear regression, байесовская регрессия, bayesian | 0.01
Support vector regression | svr, support vector machine regression, метод опорных векторов регрессия | 0.01
Decision tree regression | regression tree, регрессионное дерево, decision tree regressor | 0.01
Random forest regression | random forest regressor, случайный лес регрессия | 0.01
Gradient boosting regression | gradient boosting regressor, xgboost regression, градиентный бустинг регрессия | 0.005
Kernel regression | nadaraya-watson, ядерная регрессия | 0.004
Gaussian process regression | gaussian process, kriging, гауссовский процесс, крикинг | 0.004
Nonlinear regression | non-linear regression, нелинейная регрессия, nonlinear | 0.01
Symbolic regression | символьная регрессия | 0.003
Principal component regression | pcr, регрессия на главные компоненты | 0.004
Partial least squares | pls, plsr, частичные наименьшие квадраты | 0.004
Total least squares | tls, orthogonal regression, ортогональная регрессия | 0.0015
Weighted least squares | wls, взвешенный мнк | 0.004
Robust regression | робастная регрессия, huber regression, huber, регрессия хубера | 0.006
Theil-Sen regression | theil sen, theil-sen, тейл-сен | 0.002
Isotonic regression | isotonic, изотоническая регрессия | 0.003
LOESS | lowess, локальная регрессия, local regression | 0.004
Spline regression | splines, сплайновая регрессия | 0.003
Piecewise regression | segmented regression, кусочная регрессия | 0.002
Least angle regression | lars | 0.001
Beta regression | | 0.0012
Gamma regression | | 0.001
Zero-inflated regression | zero-inflated poisson, zip | 0.001
Autoregression | ar model, авторегрессия, autoregressive model | 0.004
Deming regression | | 0.0008
Tweedie regression | | 0.001
Log-linear regression | loglinear, log linear | 0.002
Exponential regression | экспоненциальная регрессия, exponential | 0.004
Logarithmic regression | логарифмическая регрессия, logarithmic | 0.003
Power regression | power law regression, степенная регрессия | 0.001
Ridge logistic regression | | 0.0005
"""
ROWS4 = [
    ("k-means", "это кластеризация, а не регрессия", "clustering, not regression"),
    ("knn", "это метод ближайших соседей, а не вид регрессии", "k nearest neighbors", "a nearest neighbors method, not a type of regression"),
    ("naive bayes", "это классификатор, а не регрессия", "a classifier, not a regression"),
    ("pca", "это снижение размерности, а не регрессия", "dimensionality reduction, not a regression"),
    ("регрессия", "нужен конкретный вид", "regression", "a specific type is needed"),
    ("classification", "это другая задача", "классификация", "another task"),
]

# ---------------- i15r5 Chinese tech company ----------------
# Golden: en.wikipedia.org/wiki/Hikvision (read 2026-12-31): "partly state-owned manufacturer and supplier of video
# surveillance equipment for civilian and military purposes", "headquartered in Hangzhou, Zhejiang"; "Hikvision was
# founded in 2001."
R5 = """
Huawei | хуавей, хуавэй, хуавея | 0.25
Xiaomi | сяоми, ксиаоми, mi, ксяоми | 0.2
Tencent | тенсент, тэнсент | 0.12
Alibaba | алибаба, alibaba group | 0.1
Baidu | байду, баиду | 0.07
ByteDance | байтданс, байт данс | 0.05
Lenovo | леново | 0.045
DeepSeek | дипсик, дип сик | 0.04
ZTE | зте | 0.03
DJI | дджиай, дджи ай, дджи | 0.03
Oppo | оппо | 0.025
Vivo | виво | 0.02
OnePlus | ванплюс, one plus, ван плас | 0.02
BYD | бид, бyd | 0.012
Honor | хонор | 0.015
Realme | реалми | 0.01
JD.com | jd, jd com, jingdong, цзиндун | 0.012
Meituan | мейтуань, мэйтуань | 0.01
Pinduoduo | pdd, пиндуодуо | 0.008
NetEase | нетис, нетийз | 0.01
Didi | дидi, диди, didi chuxing | 0.012
Kuaishou | куайшоу | 0.006
Bilibili | билибили | 0.006
SMIC | смик | 0.008
Hikvision | хиквижн, хиквижен, hikvision digital technology | 0.002
Dahua | дахуа | 0.002
TP-Link | tp link, тп-линк, тп линк | 0.01
Hisense | хайсенс | 0.004
TCL | тсл, ти си эл | 0.008
Unitree | юнитри | 0.003
UBTech | ubtech robotics | 0.001
SenseTime | сенстайм | 0.006
Megvii | мегвии, face++ | 0.003
iFlytek | айфлайтек, iflytek, xunfei | 0.005
Moonshot AI | kimi, кими, мунвшот | 0.006
Zhipu AI | zhipu, chatglm, glm, чжипу | 0.002
MiniMax | минимакс | 0.002
01.AI | 01 ai, yi, 01ai | 0.001
Baichuan | байчуань | 0.001
Qihoo 360 | 360, qihoo, 360 security, кихуу | 0.004
Weibo | вейбо, сина вейбо | 0.004
Sina | сина | 0.002
Sohu | сохо | 0.002
Sogou | сугоу, сого | 0.002
Kingsoft | кингсофт | 0.003
Xpeng | xiaopeng, сяопэн, xpeng motors | 0.004
NIO | нио | 0.006
Li Auto | li xiang, ли авто | 0.002
Hesai | | 0.001
RoboSense | | 0.0008
Horizon Robotics | | 0.001
Cambricon | камбрикон | 0.003
Biren | | 0.0006
Moore Threads | | 0.001
Loongson | лунсон | 0.002
HiSilicon | hisilicon, хайсиликон, kirin | 0.002
Unisoc | spreadtrum | 0.001
YMTC | yangtze memory | 0.001
CXMT | | 0.0006
Ant Group | ant financial, муравьиная группа, ant | 0.01
Zhihu | | 0.003
Xiaohongshu | rednote, red note, сяохуншу | 0.003
Trip.com | ctrip, трип ком | 0.002
Dewu | | 0.0008
Ecovacs | | 0.0012
Roborock | роборок | 0.003
Dreame | | 0.0015
Anker | анкер | 0.004
Insta360 | | 0.002
Meizu | мейзу | 0.004
Coolpad | | 0.0012
Transsion | tecno, infinix, itel | 0.002
Cainiao | | 0.0008
miHoYo | hoyoverse, михойо, хойоверс | 0.008
Perfect World | | 0.0008
NetDragon | | 0.0006
Tencent Music | | 0.001
"""
ROWS5 = [
    ("samsung", "это корейская компания", "a Korean company"),
    ("lg", "это корейская компания", "a Korean company"),
    ("foxconn", "это тайваньская компания", "a Taiwanese company"),
    ("tsmc", "это тайваньская компания", "a Taiwanese company"),
    ("asus", "это тайваньская компания", "a Taiwanese company"),
    ("acer", "это тайваньская компания", "a Taiwanese company"),
    ("tiktok", "это приложение, а не компания", "an app, not a company"),
    ("wechat", "это приложение, а не компания", "an app, not a company"),
    ("компания", "нужно назвать конкретную компанию", "company", "name a specific company"),
]

# ---------------- i15r6 common password ----------------
# Golden: en.wikipedia.org/wiki/List_of_the_most_common_passwords (read 2026-12-31): "trustno1" is in SplashData's
# annual "Worst Passwords List" (25 most common passwords of each year): 2011 rank 9, 2012 rank 12, 2013 rank 24,
# 2014 rank 25, 2017 rank 25.
R6 = """
123456 | | 0.25
password | пароль, password1, passw0rd, p@ssw0rd | 0.2
12345678 | | 0.07
qwerty | | 0.08
123456789 | | 0.07
12345 | | 0.05
1234567 | | 0.025
111111 | | 0.03
123123 | | 0.03
abc123 | | 0.025
1234567890 | | 0.02
1234 | | 0.02
iloveyou | i love you | 0.02
admin | | 0.02
welcome | | 0.012
letmein | let me in | 0.012
monkey | | 0.01
dragon | | 0.01
sunshine | | 0.007
master | | 0.007
football | | 0.008
baseball | | 0.006
princess | | 0.005
login | | 0.005
000000 | | 0.01
654321 | | 0.008
666666 | | 0.004
7777777 | | 0.003
121212 | | 0.003
112233 | | 0.005
qwerty123 | | 0.007
1q2w3e4r | | 0.007
1qaz2wsx | | 0.005
zaq1zaq1 | | 0.002
qazwsx | | 0.003
qwertyuiop | | 0.004
asdfgh | | 0.003
asdfghjkl | | 0.003
zxcvbnm | | 0.003
987654321 | | 0.005
1234qwer | | 0.003
trustno1 | trust no 1, trust no one, trustno 1 | 0.002
hello | | 0.004
freedom | | 0.003
whatever | | 0.003
shadow | | 0.004
michael | | 0.004
jordan | | 0.002
superman | | 0.004
batman | | 0.004
hunter | | 0.002
ranger | | 0.001
harley | | 0.002
soccer | | 0.003
hockey | | 0.002
killer | | 0.002
charlie | | 0.003
tigger | | 0.003
thomas | | 0.002
robert | | 0.002
access | | 0.003
flower | | 0.002
mustang | | 0.003
matrix | | 0.003
cheese | | 0.002
summer | | 0.002
ashley | | 0.002
jessica | | 0.003
lovely | | 0.002
daniel | | 0.002
696969 | | 0.003
11111111 | | 0.007
00000000 | | 0.002
88888888 | | 0.003
12341234 | | 0.002
123321 | | 0.01
159753 | | 0.005
1111 | | 0.007
0000 | | 0.004
йцукен | jcuken | 0.006
123qwe | | 0.005
a123456 | | 0.004
123abc | | 0.003
1q2w3e | | 0.004
q1w2e3r4 | | 0.003
qwe123 | | 0.005
default | | 0.002
guest | | 0.002
root | | 0.003
test | | 0.004
secret | | 0.003
changeme | change me | 0.003
5201314 | | 0.002
password123 | | 0.008
admin123 | | 0.004
"""
ROWS6 = [
    ("мой пароль", "общая фраза, а не пароль из утёкших списков", "my password", "a general phrase, not a password from leaked lists"),
    ("random", "нужен конкретный пароль из списков", "a specific password from the lists is needed"),
    ("qwertyuiopasdfghjkl", "такой пароль не входит в известные списки", "it is not in the known lists"),
]

# ---------------- i15r7 placeholder name ----------------
# Golden: en.wikipedia.org/wiki/Metasyntactic_variable (read 2026-12-31): "Two of these words, plugh and xyzzy, are
# taken from the game Colossal Cave Adventure."
R7 = """
foo | фу, фоо | 0.22
bar | бар | 0.17
baz | баз | 0.1
Alice | алиса, алиса и боб, alice and bob, алиса и боб | 0.08
Bob | боб | 0.06
foobar | foo bar, фубар, фу бар | 0.08
John Doe | джон доу, джон до, john doe | 0.07
Jane Doe | джейн доу | 0.03
Вася Пупкин | vasya pupkin, вася, пупкин, василий пупкин, вася пупкин | 0.06
Иван Иванов | ivan ivanov, иванов иван, иванов, иван иванович иванов | 0.05
test | тест | 0.04
qux | кукс, кьюкс | 0.04
quux | куукс | 0.02
corge | | 0.01
grault | | 0.008
garply | | 0.005
waldo | | 0.007
fred | | 0.01
plugh | | 0.005
thud | | 0.004
xyzzy | иксизи, ксизи | 0.002
Eve | ева, ив | 0.035
Charlie | чарли | 0.025
Mallory | мэллори, мэлори, меллори | 0.012
Trent | трент | 0.005
Carol | кэрол, кэрол | 0.005
Dave | дейв | 0.004
Oscar | оскар | 0.003
Peggy | пегги | 0.004
Victor | виктор | 0.004
Walter | уолтер | 0.003
Sybil | сибил | 0.003
Trudy | труди | 0.003
Craig | крейг | 0.002
Frank | фрэнк | 0.003
Grace | грейс | 0.003
Heidi | хайди | 0.003
Ivan | иван | 0.004
Judy | джуди | 0.002
John Smith | джон смит | 0.02
Jane Smith | джейн смит | 0.004
Joe Bloggs | | 0.004
Joe Schmoe | | 0.002
Max Mustermann | макс мустерманн, mustermann | 0.006
Jan Kowalski | kowalski | 0.0015
Juan Perez | juan pérez | 0.001
Mario Rossi | марио росси | 0.002
Jean Dupont | | 0.002
Richard Roe | | 0.0008
Bobby Tables | little bobby tables, бобби тейблс | 0.004
spam | спам | 0.012
eggs | | 0.008
ham | | 0.003
toto | | 0.002
titi | | 0.0008
tata | | 0.0008
hoge | | 0.002
fuga | | 0.0012
piyo | | 0.0008
asdf | | 0.01
abc | абв | 0.02
xyz | | 0.025
temp | | 0.006
tmp | | 0.006
dummy | | 0.01
sample | | 0.008
example | | 0.015
user | юзер | 0.03
username | | 0.008
Mr. X | mister x, господин икс, мистер икс | 0.003
Петя | петя, petya | 0.01
Петя Петров | | 0.003
Иван Петров | | 0.004
"""
ROWS7 = [
    ("lorem ipsum", "это текст-заглушка, а не имя", "placeholder text, not a name"),
    ("hello world", "это учебная программа, а не имя", "a sample program, not a name"),
    ("placeholder", "нужно конкретное имя-заглушка", "a specific placeholder name is needed"),
    ("заглушка", "нужно конкретное имя-заглушка", "stub", "a specific placeholder name is needed"),
    ("имя", "нужно конкретное имя-заглушка", "name", "a specific placeholder name is needed"),
    ("null", "это значение, а не имя-заглушка", "a value, not a placeholder name"),
]

rare = [
    P("i15r1", "Назовите команду терминала Unix или Linux", "Команда, которую набирают в консоли, а не программа с окном",
      "Name a Unix or Linux terminal command", "A command you type in the shell, not a whole program with a window",
      ["команда", "утилита", "команда терминала"], ["command", "utility", "terminal command", "the", "a"], fill(R1), ROWS1,
      "Засчитывать команды и утилиты Unix и Linux, которые набирают в терминале (ls, grep, chmod, cowsay), в том числе консольные редакторы и менеджеры пакетов (vim, apt). Команды Windows (dir, cls), оболочки (bash) и программы с окном не засчитывать. Команда с параметрами (ls -la) считается той же командой, что и ls.",
      "Count Unix and Linux commands and utilities that you type in a terminal (ls, grep, chmod, cowsay), including console editors and package managers (vim, apt). Windows commands (dir, cls), shells (bash) and programs with a window do not count. A command with options (ls -la) is the same answer as ls.",
      ("cowsay", "эта программа рисует в терминале корову из ASCII-символов с вашей фразой в облачке; её написал Тони Монро, первый выпуск вышел в 1999 году",
       "this program draws an ASCII-art cow in the terminal saying your message; it was written by Tony Monroe and first released in 1999")),
    P("i15r2", "Назовите лицензию открытого ПО", "Как MIT или GPL",
      "Name an open-source license", "Like MIT or GPL",
      ["лицензия", "лицензия открытого по", "license"], ["license", "licence", "open source license", "the", "a"], fill(R2), ROWS2,
      "Засчитывать лицензии открытого ПО и открытого содержимого (MIT, GPL, Apache, BSD, Creative Commons, WTFPL). Версии одной лицензии (GPL v2 и GPL v3) считаются одним ответом, а LGPL и AGPL считаются отдельными. Лицензии с доступным исходным кодом, но не открытые (SSPL, BUSL), закрытые лицензии и общие слова не засчитывать.",
      "Count licenses of open-source software and open content (MIT, GPL, Apache, BSD, Creative Commons, WTFPL). Versions of one license (GPL v2 and GPL v3) are one answer, while LGPL and AGPL are separate. Source-available but not open licenses (SSPL, BUSL), closed licenses and general words do not count.",
      ("Beerware", "Beerware задумана как шуточная лицензия: её текст называется «Revision 42» и разрешает делать с кодом что угодно, пока сохраняется уведомление об авторстве",
       "Beerware is a tongue-in-cheek license: its text is titled Revision 42 and lets you do whatever you want with the code as long as you keep the notice")),
    P("i15r3", "Назовите задачу компьютерного зрения", "Как детекция объектов",
      "Name a computer vision task", "Like object detection",
      ["задача", "компьютерное зрение", "задача компьютерного зрения"], ["task", "computer vision task", "computer vision", "the", "a"], fill(R3), ROWS3,
      "Засчитывать задачи компьютерного зрения: классификация, детекция, сегментация, распознавание (лиц, текста, действий), генерация и улучшение изображений, оценка глубины и позы, трекинг. Разные виды сегментации (семантическая, инстанс) считаются разными ответами, а просто «сегментация» засчитывается как семантическая. Модели, библиотеки и названия самой области не засчитывать.",
      "Count computer vision tasks: classification, detection, segmentation, recognition (faces, text, actions), image generation and enhancement, depth and pose estimation, tracking. Different kinds of segmentation (semantic, instance) are different answers, and plain segmentation counts as semantic. Models, libraries and the name of the field itself do not count.",
      ("Optical flow", "понятие оптического потока ввёл психолог Джеймс Гибсон: он опубликовал свою теорию в 1947 году, а название придумал в 1950-м; сегодня по нему определяют движение между кадрами видео",
       "the psychologist James Gibson introduced the idea of optical flow: he published his theory in 1947 and coined the name in 1950; today it is used to estimate motion between video frames")),
    P("i15r4", "Назовите вид регрессии", "Как линейная или логистическая",
      "Name a type of regression", "Like linear or logistic regression",
      ["регрессия", "вид регрессии", "тип регрессии"], ["regression", "type of regression", "the", "a"], fill(R4), ROWS4,
      "Засчитывать виды регрессии и регрессионные модели из статистики и машинного обучения (линейная, логистическая, ридж, лассо, Кокса, Тобит, SVR). Простая и множественная линейная регрессия считаются одним ответом, а регрессия на деревьях или лесе считается отдельно. Классификаторы, кластеризацию и общие слова не засчитывать.",
      "Count types of regression and regression models from statistics and machine learning (linear, logistic, ridge, lasso, Cox, Tobit, SVR). Simple and multiple linear regression are one answer, while tree-based and forest-based regression are separate. Classifiers, clustering and general words do not count.",
      ("Tobit regression", "название придумал экономист Артур Голдбергер в честь лауреата Нобелевской премии Джеймса Тобина; возможно, это сокращение от «Tobin's probit», но сам Голдбергер этого не подтвердил",
       "the economist Arthur Goldberger coined the name in honour of James Tobin; it may be short for Tobin's probit, but Goldberger never confirmed it")),
    P("i15r5", "Назовите китайскую IT-компанию", "Электроника, интернет или ИИ, как Huawei",
      "Name a Chinese tech company", "Electronics, internet or AI, like Huawei",
      ["компания", "китайская компания", "it-компания"], ["company", "chinese company", "tech company", "the", "a"], fill(R5), ROWS5,
      "Засчитывать китайские технологические компании: электроника, интернет, ИИ, полупроводники, роботы, игры и электромобили (Huawei, Tencent, DeepSeek, DJI, BYD). Компании Тайваня, приложения (WeChat, TikTok) и некитайские компании не засчитывать.",
      "Count Chinese technology companies: electronics, internet, AI, semiconductors, robots, games and electric cars (Huawei, Tencent, DeepSeek, DJI, BYD). Taiwanese companies, apps (WeChat, TikTok) and non-Chinese companies do not count.",
      ("Hikvision", "китайский производитель оборудования для видеонаблюдения основан в 2001 году, штаб-квартира в Ханчжоу, компания частично принадлежит государству",
       "this Chinese maker of video surveillance equipment was founded in 2001, is headquartered in Hangzhou and is partly state-owned")),
    P("i15r6", "Назовите один из самых популярных паролей", "Из опубликованных списков утёкших паролей, как 123456",
      "Name one of the most common passwords", "From published lists of leaked passwords, like 123456",
      ["пароль", "популярный пароль"], ["common password", "the", "a"], fill(R6), ROWS6,
      "Засчитывать пароли, которые входят в опубликованные списки самых частых утёкших паролей (SplashData, NordPass и подобные): цифровые ряды, клавиатурные ряды (qwerty, йцукен), простые слова и имена. Слово «пароль» засчитывается как password, а password1 и passw0rd считаются тем же ответом. Выдуманные длинные пароли и общие фразы не засчитывать.",
      "Count passwords that appear in published lists of the most common leaked passwords (SplashData, NordPass and similar): digit runs, keyboard runs (qwerty, the Russian keyboard row), simple words and names. The word пароль counts as password, and password1 and passw0rd are the same answer. Invented long passwords and general phrases do not count.",
      ("trustno1", "этот пароль попадал в ежегодный список худших паролей SplashData: на 9-м месте в 2011 году и на 12-м в 2012-м",
       "this password appeared in SplashData's annual worst passwords list: 9th in 2011 and 12th in 2012")),
    P("i15r7", "Назовите имя-заглушку из кода или учебных примеров", "Как foo или Алиса и Боб",
      "Name a placeholder name used in code or examples", "Like foo, or Alice and Bob",
      ["имя", "заглушка", "имя-заглушка"], ["name", "placeholder", "placeholder name", "the", "a"], fill(R7), ROWS7,
      "Засчитывать имена и слова-заглушки из кода и учебных примеров: метасинтаксические переменные (foo, bar, baz), криптографические персонажи (Alice, Bob, Eve), условные люди (John Doe, Вася Пупкин, Иван Иванов). Алису и Боба засчитывать по отдельности. Строку lorem ipsum, hello world и общие слова не засчитывать.",
      "Count placeholder names and words from code and teaching examples: metasyntactic variables (foo, bar, baz), cryptography characters (Alice, Bob, Eve), stand-in people (John Doe, Vasya Pupkin, Ivan Ivanov). Alice and Bob count separately. The lorem ipsum text, hello world and general words do not count.",
      ("xyzzy", "это волшебное слово из текстовой игры Colossal Cave Adventure; вместе со словом plugh оно перешло оттуда в список заглушек программистов",
       "it is a magic word from the text game Colossal Cave Adventure; along with plugh it moved from there into programmers' list of placeholder words")),
]

write_day(15, rare, OUT, EN_OUT, "gen_it_day15.py")
