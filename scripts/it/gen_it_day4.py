"""Generate content/it/days/day4.json and content/it/en/day4_en.txt (IT Edition day 4 = 2027-01-04).

Usage (from the project folder):
    python scripts/it/gen_it_day4.py content/it/days/day4.json content/it/en/day4_en.txt
    python scripts/add_en.py content/it/days/day4.json content/it/en/day4_en.txt
    python scripts/it/verify_it_day.py content/it/days/day4.json

Prompts: content/it/candidates_days0-6.json (day 4; i4r8x is a spare and is skipped). Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
Golden facts checked on Wikipedia on 2026-12-30 (URL + quote above each prompt).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from it_lib_d234 import prompt, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i4r1 messenger ----------------
# Golden: en.wikipedia.org/wiki/Briar_(software) (read 2026-12-30): peer-to-peer messenger with no central servers;
# messages sync directly between devices over Bluetooth, Wi-Fi or Tor, and can also travel on USB sticks.
R1 = """
WhatsApp | ватсап, вотсап, ватсапп, вацап | 0.3 | WhatsApp | whats app
Telegram | телеграм, телега, тг | 0.25 | Telegram | tg
Viber | вайбер, вибер | 0.08 | Viber |
Skype | скайп | 0.08 | Skype |
ICQ | аська, исикью, ася | 0.06 | ICQ |
Signal | сигнал | 0.05 | Signal |
Facebook Messenger | мессенджер фейсбука, messenger, фейсбук мессенджер, fb messenger | 0.05 | Facebook Messenger | messenger, fb messenger
iMessage | аймесседж, имесседж | 0.04 | iMessage |
WeChat | вичат, вэчат | 0.035 | WeChat |
Discord | дискорд | 0.03 | Discord |
Slack | слак | 0.03 | Slack |
Microsoft Teams | тимс, teams, майкрософт тимс | 0.025 | Microsoft Teams | teams, ms teams
Line | лайн | 0.02 | Line |
VK Мессенджер | вк, вконтакте, vk, vkontakte, vk messenger | 0.02 | VK Messenger | vk, vkontakte
Google Hangouts | хэнгаутс, хангаутс, hangouts, гугл хэнгаутс | 0.02 | Google Hangouts | hangouts
Google Talk | gtalk, гугл толк | 0.012 | Google Talk | gtalk
MSN Messenger | эм-эс-эн, msn, windows live messenger, live messenger | 0.015 | MSN Messenger | msn, windows live messenger
Yahoo Messenger | ямессенджер, yahoo, yahoo messenger | 0.012 | Yahoo Messenger | yahoo, ymessenger
AIM | aol instant messenger, аим | 0.012 | AOL Instant Messenger | aim, aol
Kik | кик | 0.01 | Kik |
Snapchat | снэпчат, снепчат | 0.01 | Snapchat | snap
Mail.ru Агент | майл агент, mail agent, мэйл агент, агент | 0.01 | Mail.ru Agent | mail agent
Jabber | xmpp, джаббер | 0.01 | Jabber | xmpp
Threema | | 0.008 | Threema |
Element | matrix, element matrix, riot | 0.006 | Element (Matrix) | matrix, riot
Max | макс, max мессенджер, мессенджер max | 0.02 | Max | max messenger
ТамТам | tamtam, там там | 0.01 | TamTam | tam tam
KakaoTalk | kakao, какао токи, kakaotalk, какао | 0.008 | KakaoTalk | kakao
BlackBerry Messenger | bbm, блэкберри мессенджер, bbm мессенджер | 0.006 | BlackBerry Messenger | bbm
Google Chat | hangouts chat, гугл чат | 0.006 | Google Chat | hangouts chat
Яндекс Мессенджер | yandex messenger | 0.006 | Yandex Messenger |
DingTalk | диндин, dingtalk | 0.003 | DingTalk |
Miranda | миранда, miranda im | 0.003 | Miranda IM | miranda
Pidgin | пиджин | 0.003 | Pidgin |
QIP | куип | 0.004 | QIP | qip infium
Trillian | | 0.002 | Trillian |
Wire | | 0.004 | Wire |
Mattermost | | 0.004 | Mattermost |
Rocket.Chat | rocketchat | 0.004 | Rocket.Chat | rocketchat
Zulip | | 0.003 | Zulip |
Tox | | 0.003 | Tox |
Jami | | 0.002 | Jami |
Session | | 0.003 | Session |
Wickr | | 0.003 | Wickr |
Keybase | | 0.003 | Keybase |
Microsoft Lync | lync | 0.003 | Microsoft Lync | lync
Сфера | sfera | 0.002 | Sfera |
Zalo | | 0.002 | Zalo |
Hike | | 0.002 | Hike |
Psi | | 0.001 | Psi |
Adium | | 0.001 | Adium |
Briar | бриар | 0.0005 | Briar |
Ricochet | | 0.0005 | Ricochet |
Bitmessage | | 0.0004 | Bitmessage |
Cwtch | | 0.0003 | Cwtch |
Berty | | 0.0003 | Berty |
Status | status.im | 0.0004 | Status |
Olvid | | 0.0004 | Olvid |
Delta Chat | deltachat | 0.0004 | Delta Chat | deltachat
Silent Circle | silent phone | 0.0003 | Silent Circle |
Bridgefy | | 0.0003 | Bridgefy |
"""

# ---------------- i4r2 statistical test ----------------
# Golden: en.wikipedia.org/wiki/Fisher%27s_exact_test (read 2026-12-30): Fisher devised the test after Muriel Bristol
# claimed she could tell whether the tea or the milk was added to the cup first (the "lady tasting tea" experiment).
R2 = """
t-критерий Стьюдента | t-тест, t test, t-test, критерий стьюдента, тест стьюдента, ттест, t критерий | 0.3 | Student's t-test | t-test, t test, student t test
Хи-квадрат | хи квадрат, chi-squared, chi square, критерий пирсона, хи-квадрат пирсона, критерий хи-квадрат | 0.15 | Chi-squared test | chi square, chi-squared, pearson
ANOVA | дисперсионный анализ, анова | 0.08 | ANOVA | analysis of variance
Критерий Манна-Уитни | манна-уитни, mann-whitney, mann whitney, манн уитни, u-критерий, u-тест, wilcoxon rank-sum | 0.06 | Mann-Whitney U test | mann whitney, u test, wilcoxon rank-sum
Критерий Шапиро-Уилка | шапиро-уилк, шапиро уилка, shapiro-wilk, shapiro wilk, тест шапиро | 0.05 | Shapiro-Wilk test | shapiro wilk, shapiro
Критерий Колмогорова-Смирнова | колмогорова-смирнова, колмогоров смирнов, kolmogorov-smirnov, ks test, ks-тест, тест колмогорова | 0.04 | Kolmogorov-Smirnov test | ks test, kolmogorov smirnov
Z-тест | z-критерий, z test | 0.04 | Z-test | z test
Критерий Уилкоксона | уилкоксон, wilcoxon, критерий знаковых рангов | 0.03 | Wilcoxon signed-rank test | wilcoxon, signed-rank test
Парный t-критерий | paired t-test, парный t-тест, парный тест | 0.02 | Paired t-test | paired t test
Критерий Краскела-Уоллиса | краскела-уоллиса, kruskal-wallis, kruskal wallis | 0.02 | Kruskal-Wallis test | kruskal wallis
Критерий Левена | тест левена, levene, levene test | 0.012 | Levene's test | levene
F-критерий Фишера | f-тест, f test, критерий фишера, f-критерий | 0.012 | F-test | f test, fisher f-test
Тест Тьюки | tukey, критерий тьюки, tukey hsd, tukey test | 0.012 | Tukey's test | tukey, tukey hsd
Критерий Бартлетта | bartlett, тест бартлетта, bartlett test | 0.008 | Bartlett's test | bartlett
Критерий Дарбина-Уотсона | дарбин-уотсон, durbin-watson, дарбина-уотсона | 0.008 | Durbin-Watson test | durbin-watson
Корреляция Пирсона | критерий пирсона для корреляции, pearson correlation, коэффициент пирсона | 0.01 | Pearson correlation test | pearson correlation
Корреляция Спирмена | критерий спирмена, spearman, spearman correlation, ранговая корреляция | 0.01 | Spearman's rank correlation test | spearman, spearman correlation
Критерий знаков | sign test | 0.006 | Sign test |
Критерий Фридмана | friedman, friedman test | 0.006 | Friedman test | friedman
Поправка Бонферрони | тест бонферрони, bonferroni, bonferroni correction | 0.01 | Bonferroni test | bonferroni, bonferroni correction
Тест Дики-Фуллера | дики-фуллер, dickey-fuller, adf, adf test, adf-тест | 0.008 | Dickey-Fuller test | dickey-fuller, adf test, adf
Критерий Андерсона-Дарлинга | андерсона-дарлинга, anderson-darling, anderson darling | 0.006 | Anderson-Darling test | anderson darling
Тест Гранжера | granger, granger causality, причинность по гранжеру | 0.006 | Granger causality test | granger
Тест Бреуша-Пагана | breusch-pagan, бреуш-паган | 0.004 | Breusch-Pagan test | breusch-pagan
Тест Уайта | white test, white's test | 0.003 | White test | white's test
Критерий Крамера-фон Мизеса | cramer-von mises, крамер фон мизес | 0.003 | Cramer-von Mises test | cramer von mises
Критерий Лиллиефорса | lilliefors, lilliefors test | 0.003 | Lilliefors test | lilliefors
Критерий Харке-Бера | jarque-bera, харке-бера | 0.004 | Jarque-Bera test | jarque-bera
Критерий Мак-Немара | mcnemar, макнемара, критерий макнемара | 0.004 | McNemar's test | mcnemar
Критерий Кохрана | cochran, cochran's q, q-тест кохрана | 0.003 | Cochran's Q test | cochran
Критерий Мантеля-Хензеля | mantel-haenszel, мантель хензель | 0.002 | Cochran-Mantel-Haenszel test | mantel-haenszel
Критерий Граббса | grubbs, grubbs test | 0.003 | Grubbs's test | grubbs
Критерий Диксона | dixon, dixon q test, q-тест диксона | 0.002 | Dixon's Q test | dixon
Критерий Хотеллинга | hotelling, hotelling t2, t2 хотеллинга | 0.003 | Hotelling's T-squared test | hotelling
Критерий Брауна-Форсайта | brown-forsythe, brown forsythe | 0.002 | Brown-Forsythe test | brown forsythe
Критерий Уэлча | welch, welch t-test, тест уэлча, t-критерий уэлча | 0.01 | Welch's t-test | welch, welch test
Критерий Ансари-Брэдли | ansari-bradley | 0.001 | Ansari-Bradley test | ansari bradley
Медианный критерий Муда | mood test, mood's test | 0.001 | Mood's median test | mood test
Тест Вальда | wald test, критерий вальда | 0.004 | Wald test | wald
Критерий отношения правдоподобия | likelihood ratio test, lrt, тест отношения правдоподобия | 0.004 | Likelihood ratio test | lrt
Тест множителей Лагранжа | lagrange multiplier test, lm test | 0.002 | Lagrange multiplier test | lm test
Тест Хаусмана | hausman, hausman test | 0.002 | Hausman test | hausman
Тест Рамсея | ramsey reset, reset test | 0.0015 | Ramsey RESET test | ramsey reset
Критерий Чоу | chow test, тест чоу | 0.0015 | Chow test | chow
Тест KPSS | kpss, kpss test | 0.0015 | KPSS test | kpss
Тест Филлипса-Перрона | phillips-perron, pp test | 0.0015 | Phillips-Perron test | phillips-perron
Критерий Льюнга-Бокса | ljung-box, box-ljung, льюнга-бокса | 0.002 | Ljung-Box test | ljung-box
Точный критерий Фишера | fisher exact, fisher's exact test, fisher exact test, тест фишера точный | 0.002 | Fisher's exact test | fisher exact, fisher exact test
Тест Шеффе | scheffe, scheffe test | 0.0012 | Scheffe's test | scheffe
Критерий Даннета | dunnett, dunnett test | 0.0012 | Dunnett's test | dunnett
Критерий Дана | dunn, dunn test | 0.001 | Dunn's test | dunn
Критерий Ньюмена-Кейлса | newman-keuls, student-newman-keuls | 0.0008 | Newman-Keuls test | newman-keuls
Метод Холма | holm, holm-bonferroni, поправка холма | 0.002 | Holm-Bonferroni method | holm, holm bonferroni
Метод Бенджамини-Хохберга | benjamini-hochberg, fdr | 0.0012 | Benjamini-Hochberg procedure | benjamini hochberg
Критерий Пейджа | page test, page's trend test | 0.0006 | Page's trend test | page test
Критерий Джонкхиера | jonckheere, jonckheere-terpstra | 0.0006 | Jonckheere's trend test | jonckheere
Критерий Мозеса | moses test | 0.0004 | Moses test |
Критерий Зигеля-Тьюки | siegel-tukey | 0.0004 | Siegel-Tukey test | siegel tukey
Критерий Кендалла | kendall, kendall tau, тау кендалла | 0.003 | Kendall rank correlation test | kendall, kendall tau
Критерий Шапиро-Франсиа | shapiro-francia | 0.0004 | Shapiro-Francia test | shapiro francia
Критерий Эппса-Палли | epps-pulley | 0.0003 | Epps-Pulley test | epps pulley
Критерий Баумгартнера-Вайса-Шиндлера | baumgartner-weiss-schindler, bws test | 0.0003 | Baumgartner-Weiss-Schindler test | bws test
"""

# ---------------- i4r3 Linux distribution ----------------
# Golden: en.wikipedia.org/wiki/Slackware (read 2026-12-30): "the oldest distribution that is still maintained";
# created by Patrick Volkerding, first release 17 July 1993.
R3 = """
Ubuntu | убунту | 0.3 | Ubuntu |
Debian | дебиан | 0.12 | Debian |
Arch Linux | арч, arch, арч линукс | 0.1 | Arch Linux | arch
Fedora | федора | 0.08 | Fedora |
Linux Mint | минт, mint, линукс минт | 0.08 | Linux Mint | mint
CentOS | центос, сентос | 0.06 | CentOS | cent os
Red Hat Enterprise Linux | rhel, ред хат, red hat, редхат | 0.05 | Red Hat Enterprise Linux | rhel, red hat
openSUSE | опенсьюзе, suse, опенсузе, sles | 0.03 | openSUSE | suse, sles
Kali Linux | кали, kali, кали линукс | 0.04 | Kali Linux | kali
Gentoo | генту | 0.03 | Gentoo |
Manjaro | манжаро | 0.03 | Manjaro |
Android | андроид | 0.02 | Android |
Elementary OS | элементари, elementary | 0.012 | elementary OS | elementary
Pop!_OS | pop os, поп ос, pop_os | 0.015 | Pop!_OS | pop os
Alpine Linux | альпайн, alpine | 0.015 | Alpine Linux | alpine
Rocky Linux | rocky, роки линукс | 0.012 | Rocky Linux | rocky
AlmaLinux | alma, альма, альмалинукс | 0.01 | AlmaLinux | alma
Astra Linux | астра, astra, астра линукс | 0.012 | Astra Linux | astra
ALT Linux | альт, alt, альт линукс | 0.01 | ALT Linux | alt
РЕД ОС | red os, ред ос | 0.006 | RED OS | red os
Mandriva | мандрива, mandrake, мандрейк | 0.01 | Mandriva | mandrake
Slackware | слакварь, слэкваре, слакваре | 0.002 | Slackware |
Zorin OS | zorin, зорин | 0.008 | Zorin OS | zorin
MX Linux | mx, эмикс | 0.008 | MX Linux | mx
Void Linux | void, войд | 0.006 | Void Linux | void
NixOS | nix, никс | 0.008 | NixOS | nix
Tails | тейлс | 0.008 | Tails |
Qubes OS | qubes, кубес | 0.006 | Qubes OS | qubes
Linux Lite | | 0.003 | Linux Lite |
Puppy Linux | puppy, паппи | 0.005 | Puppy Linux | puppy
Knoppix | кноппикс | 0.006 | Knoppix |
Raspberry Pi OS | raspbian, распбиан | 0.01 | Raspberry Pi OS | raspbian
ChromeOS | chrome os, хром ос | 0.006 | ChromeOS | chrome os
Tizen | тизен | 0.004 | Tizen |
Sailfish OS | sailfish, сейлфиш | 0.003 | Sailfish OS | sailfish
Ubuntu Touch | | 0.002 | Ubuntu Touch |
postmarketOS | postmarket, постмаркет | 0.002 | postmarketOS | postmarket
Deepin | дипин | 0.004 | Deepin |
Solus | солус | 0.003 | Solus |
EndeavourOS | endeavour, эндевор | 0.004 | EndeavourOS | endeavour
Garuda Linux | garuda, гаруда | 0.003 | Garuda Linux | garuda
Artix Linux | artix | 0.0015 | Artix Linux | artix
Parrot OS | parrot, паррот | 0.004 | Parrot OS | parrot
BackTrack | бэктрек | 0.004 | BackTrack |
Clear Linux | clear | 0.002 | Clear Linux |
Oracle Linux | oracle | 0.006 | Oracle Linux | oracle
Amazon Linux | amazon | 0.004 | Amazon Linux | amazon
Scientific Linux | scientific | 0.003 | Scientific Linux |
Yellow Dog Linux | yellow dog | 0.001 | Yellow Dog Linux | yellow dog
Mageia | | 0.002 | Mageia |
PCLinuxOS | pclos | 0.002 | PCLinuxOS | pclos
Sabayon | сабайон | 0.002 | Sabayon |
Lubuntu | лубунту | 0.005 | Lubuntu |
Xubuntu | хубунту | 0.005 | Xubuntu |
Kubuntu | кубунту | 0.005 | Kubuntu |
Ubuntu MATE | | 0.002 | Ubuntu MATE |
Trisquel | | 0.001 | Trisquel |
Parabola | | 0.0008 | Parabola GNU/Linux-libre | parabola
Slax | | 0.0008 | Slax |
Tiny Core Linux | tiny core | 0.0008 | Tiny Core Linux | tiny core
Damn Small Linux | dsl | 0.0008 | Damn Small Linux | dsl
Bodhi Linux | bodhi | 0.0008 | Bodhi Linux | bodhi
CRUX | | 0.0006 | CRUX |
Salix | | 0.0006 | Salix |
Zenwalk | | 0.0005 | Zenwalk |
Vector Linux | | 0.0005 | Vector Linux |
Porteus | | 0.0005 | Porteus |
Absolute Linux | | 0.0004 | Absolute Linux |
Linux From Scratch | lfs | 0.003 | Linux From Scratch | lfs
Calculate Linux | calculate | 0.001 | Calculate Linux | calculate
ROSA Linux | rosa, роса | 0.004 | ROSA Linux | rosa
Simply Linux | | 0.0015 | Simply Linux |
Turbolinux | | 0.0008 | Turbolinux |
Caldera OpenLinux | caldera | 0.0008 | Caldera OpenLinux | caldera
Corel Linux | corel | 0.0005 | Corel Linux | corel
"""

# ---------------- i4r4 computer before 1990 ----------------
# Golden: en.wikipedia.org/wiki/Setun (read 2026-12-30): "the first modern ternary computer"; developed in 1958 at
# Moscow State University by Nikolay Brusentsov; only about 50 units were built.
R4 = """
IBM PC | ibm pc, ibm 5150, айбиэм пк | 0.35 | IBM PC | ibm 5150, ibm personal computer
Commodore 64 | c64, комодор 64, коммодор 64, комодор | 0.15 | Commodore 64 | c64
ZX Spectrum | спектрум, zx, зх спектрум, sinclair zx spectrum, синклер | 0.14 | ZX Spectrum | spectrum, sinclair zx spectrum, sinclair
Apple II | эппл 2, apple 2, эппл ii | 0.12 | Apple II | apple 2
ENIAC | эниак | 0.1 | ENIAC |
Macintosh | макинтош, mac, первый mac, apple macintosh, мак | 0.08 | Macintosh | mac, apple macintosh
Altair 8800 | альтаир, altair, альтаир 8800 | 0.07 | Altair 8800 | altair
Atari 800 | атари 800, atari, атари | 0.04 | Atari 800 | atari
UNIVAC | юнивак, univac i | 0.04 | UNIVAC | univac i
Apple I | эппл 1, apple 1 | 0.03 | Apple I | apple 1
Amiga | амига, commodore amiga, amiga 1000 | 0.03 | Amiga | commodore amiga
Электроника БК-0010 | бк-0010, бк 0010, бк, электроника бк | 0.03 | Elektronika BK-0010 | bk-0010, bk 0010
БЭСМ-6 | бэсм, бэсм 6, бэсм6 | 0.03 | BESM-6 | besm, besm 6
Atari ST | атари st | 0.02 | Atari ST |
BBC Micro | bbc, bbc micro, би-би-си микро | 0.02 | BBC Micro | bbc
Amstrad CPC | amstrad, амстрад | 0.015 | Amstrad CPC | amstrad
TRS-80 | trs 80, trs80 | 0.02 | TRS-80 | trs 80
Commodore PET | pet, коммодор пет | 0.015 | Commodore PET | pet
Apple Lisa | lisa, лиза | 0.015 | Apple Lisa | lisa
IBM System/360 | ibm 360, ibm system 360, system/360 | 0.02 | IBM System/360 | ibm 360
PDP-11 | pdp11, пдп-11, пдп 11 | 0.02 | PDP-11 | pdp11
PDP-1 | pdp1, пдп-1 | 0.012 | PDP-1 | pdp1
Колосс | colossus, колоссус | 0.015 | Colossus | colossus computer
Zuse Z3 | z3, цузе z3, z3 цузе | 0.015 | Zuse Z3 | z3
Harvard Mark I | гарвард марк 1, mark 1, марк 1, mark i | 0.012 | Harvard Mark I | mark 1, mark i
EDSAC | эдсак | 0.01 | EDSAC |
Cray-1 | cray 1, крэй 1, cray | 0.015 | Cray-1 | cray 1, cray
Osborne 1 | osborne, осборн | 0.008 | Osborne 1 | osborne
Sinclair ZX81 | zx81, зх81, zx 81 | 0.015 | Sinclair ZX81 | zx81, zx 81
Sinclair ZX80 | zx80, зх80 | 0.006 | Sinclair ZX80 | zx80
Sinclair QL | ql | 0.004 | Sinclair QL | ql
Acorn Archimedes | acorn, archimedes, арчимедес | 0.006 | Acorn Archimedes | acorn
Apple III | apple 3, эппл 3 | 0.006 | Apple III | apple 3
MSX | эмэсикс | 0.012 | MSX |
Агат | agat | 0.008 | Agat | agat computer
Корвет | korvet | 0.004 | Korvet | korvet computer
Радио-86РК | радио 86рк, радио 86, радио-86 | 0.012 | Radio-86RK | radio 86rk
Специалист | specialist | 0.003 | Specialist | specialist computer
Вектор-06Ц | вектор 06ц, вектор | 0.006 | Vector-06C | vector 06c
Орион-128 | orion-128, орион 128, орион | 0.005 | Orion-128 | orion 128, orion
Микроша | mikrosha | 0.003 | Mikrosha | mikrosha computer
Apple IIGS | apple iigs, iigs | 0.006 | Apple IIGS | iigs
Commodore VIC-20 | vic-20, vic 20, вик 20, vic20 | 0.015 | Commodore VIC-20 | vic-20, vic 20
Commodore 128 | c128, комодор 128 | 0.008 | Commodore 128 | c128
Tandy 1000 | tandy | 0.004 | Tandy 1000 | tandy
Compaq Portable | compaq, компак | 0.006 | Compaq Portable | compaq
IBM PC AT | ibm at, ibm 5170, pc at | 0.008 | IBM PC AT | ibm at
IBM PC XT | ibm xt, pc xt | 0.01 | IBM PC XT | ibm xt, pc xt
IBM 704 | ibm 701, ibm 700 | 0.004 | IBM 704 | ibm 701
Компьютер Атанасова-Берри | abc, atanasoff-berry, atanasoff berry computer | 0.006 | Atanasoff-Berry Computer | abc, atanasoff berry
МЭСМ | mesm, мэсм | 0.012 | MESM | mesm
Урал-1 | ural-1, урал | 0.004 | Ural-1 | ural
Минск-2 | minsk-2, минск | 0.004 | Minsk-2 | minsk
Стрела | strela | 0.003 | Strela | strela computer
М-20 | m-20, м20 | 0.003 | M-20 | m-20
Whirlwind | whirlwind i, вирлвинд | 0.004 | Whirlwind | whirlwind i
Manchester Baby | baby, manchester mark 1, ssem, манчестерский малыш | 0.004 | Manchester Baby | baby, ssem
LEO I | leo, leo 1 | 0.002 | LEO I | leo
Apollo Guidance Computer | agc, компьютер аполлона | 0.004 | Apollo Guidance Computer | agc
ILLIAC | иллиак, illiac i | 0.002 | ILLIAC | illiac i
CDC 6600 | cdc, cdc 6600 | 0.006 | CDC 6600 | cdc
Xerox Alto | alto, альто | 0.006 | Xerox Alto | alto
NeXT Computer | next, некст, next cube | 0.006 | NeXT Computer | next, nextcube
Symbolics 3600 | symbolics | 0.001 | Symbolics 3600 | symbolics
Ferranti Mark 1 | ferranti | 0.001 | Ferranti Mark 1 | ferranti
BINAC | | 0.001 | BINAC |
Zuse Z1 | z1, цузе z1 | 0.003 | Zuse Z1 | z1
Сетунь | setun, сетунь-1, setun-1, троичный компьютер, троичная эвм | 0.002 | Setun | setun-1, ternary computer
"""

# ---------------- i4r5 voice assistant ----------------
# Golden: en.wikipedia.org/wiki/Mycroft_(software) (read 2026-12-30): free and open-source voice assistant;
# named after the fictional computer in Heinlein's 1966 novel "The Moon Is a Harsh Mistress".
R5 = """
Siri | сири | 0.3 | Siri |
Alexa | алекса, амазон алекса, amazon alexa | 0.2 | Alexa | amazon alexa
Google Assistant | гугл ассистент, ok google, окей гугл, гугл помощник, google now, assistant, ассистент | 0.15 | Google Assistant | ok google, hey google, google now, assistant
Алиса | alisa, яндекс алиса, yandex alice, алиса яндекса | 0.08 | Alice | yandex alice, alisa
Cortana | кортана | 0.05 | Cortana |
Маруся | marusya, маруся vk, маруся mail.ru | 0.03 | Marusya | marusia, vk marusya
Салют | salute, sber salute, салют сбер, сбер салют | 0.02 | Salute (Sber) | sber salute
Bixby | биксби | 0.025 | Bixby |
Copilot | копилот, microsoft copilot | 0.008 | Copilot | microsoft copilot
Gemini | джемини, google gemini | 0.01 | Gemini | google gemini
S Voice | s-voice | 0.004 | S Voice | s-voice
Clova | | 0.003 | Clova |
AliGenie | алиджини, tmall genie | 0.003 | AliGenie | tmall genie
Xiao AI | xiaoai, сяо ай | 0.004 | Xiao AI | xiaoai
Xiaodu | | 0.002 | Xiaodu |
Xiaowei | | 0.0012 | Xiaowei |
Celia | | 0.002 | Celia (Huawei) | celia
Джой | joy, сбер джой | 0.003 | Joy (Sber) | joy
Афина | afina | 0.002 | Afina (Sber) | afina
Home Assistant Assist | assist, home assistant | 0.004 | Home Assistant Assist | assist, home assistant
Voice Mate | | 0.0015 | Voice Mate (LG) | voice mate
Hey Mercedes | mbux, мерседес mbux | 0.003 | Hey Mercedes (MBUX) | mbux
Nina | | 0.0008 | Nina (Nuance) | nina
Evi | | 0.001 | Evi |
Hound | | 0.0008 | Hound | soundhound
Viv | | 0.0008 | Viv |
Vlingo | | 0.0005 | Vlingo |
Sherpa | | 0.0004 | Sherpa |
Speaktoit | | 0.0006 | Speaktoit |
Braina | | 0.0004 | Braina |
Mycroft | майкрофт, mycroft ai | 0.0015 | Mycroft | mycroft ai
Rhasspy | | 0.0008 | Rhasspy |
Jasper | | 0.0008 | Jasper |
Almond | | 0.0005 | Almond |
Leon | | 0.0004 | Leon |
Kalliope | | 0.0004 | Kalliope |
Dragon Drive | | 0.0004 | Dragon Drive |
"""

# ---------------- i4r6 IT acronym ----------------
# Golden: en.wikipedia.org/wiki/YAML (read 2026-12-30): "originally ... 'Yet Another Markup Language'"; repurposed
# between December 2001 and April 2002 as the recursive acronym "YAML Ain't Markup Language".
R6 = """
API | апи, ап и | 0.45 | API | application programming interface
HTML | хтмл, эйч ти эм эль | 0.1 | HTML |
CPU | цпу, процессор | 0.1 | CPU | central processing unit
HTTP | хттп, эйч ти ти пи | 0.08 | HTTP |
SQL | эскьюэль, сиквел, эс кью эль | 0.08 | SQL | sequel
GPU | гпу, видеокарта | 0.07 | GPU | graphics processing unit
RAM | озу, оперативная память, рам | 0.07 | RAM | random access memory
USB | юсб, ю эс би | 0.07 | USB |
URL | урл, ю ар эл | 0.05 | URL |
CSS | цсс, си эс эс | 0.05 | CSS |
AI | ии, ай эй, искусственный интеллект | 0.05 | AI | artificial intelligence
JSON | джейсон, джсон | 0.05 | JSON |
IDE | иде, айди-и | 0.04 | IDE |
SSD | ссд | 0.04 | SSD |
HDD | хдд | 0.03 | HDD |
DNS | днс | 0.04 | DNS |
VPN | впн | 0.04 | VPN |
OS | ос, операционная система | 0.03 | OS | operating system
TCP | тсп, ти си пи | 0.03 | TCP |
IP | ай пи | 0.03 | IP |
LAN | лан | 0.02 | LAN |
WAN | ван | 0.015 | WAN |
SaaS | саас, сас | 0.015 | SaaS |
SSH | ссш, эс эс эйч | 0.02 | SSH |
SDK | сдк | 0.02 | SDK |
CLI | клай | 0.02 | CLI |
GUI | гуи | 0.02 | GUI |
UI | юай, ю ай | 0.02 | UI |
UX | юикс, ю экс | 0.02 | UX |
XML | хмл, икс эм эль | 0.03 | XML |
PDF | пдф | 0.02 | PDF |
ASCII | аски | 0.02 | ASCII |
BIOS | биос | 0.02 | BIOS |
CRUD | крад | 0.012 | CRUD |
REST | рест | 0.015 | REST |
SOAP | соап | 0.008 | SOAP |
FTP | фтп | 0.015 | FTP |
SMTP | смтп | 0.01 | SMTP |
SSL | ссл | 0.01 | SSL |
TLS | тлс | 0.01 | TLS |
HTTPS | хттпс | 0.012 | HTTPS |
CDN | цдн | 0.01 | CDN |
CI/CD | ci cd, ci-cd, ci | 0.015 | CI/CD | ci cd, ci
ORM | орм | 0.008 | ORM |
MVC | мвс | 0.008 | MVC |
OOP | ооп | 0.01 | OOP |
DOM | дом | 0.01 | DOM |
NLP | нлп | 0.01 | NLP |
ML | мл, машинное обучение | 0.015 | ML | machine learning
LLM | ллм | 0.012 | LLM |
GAN | ган | 0.005 | GAN |
CNN | цнн | 0.005 | CNN |
RNN | рнн | 0.004 | RNN |
LSTM | лстм | 0.003 | LSTM |
GPT | гпт, джипити | 0.012 | GPT |
VM | вм, виртуальная машина | 0.008 | VM | virtual machine
VPS | впс | 0.008 | VPS |
AWS | авс | 0.01 | AWS |
IoT | иот | 0.008 | IoT |
RAID | рейд | 0.01 | RAID |
NAS | нас | 0.006 | NAS |
IMAP | имап | 0.004 | IMAP |
DHCP | дхцп | 0.006 | DHCP |
NAT | нат | 0.006 | NAT |
ARP | арп | 0.003 | ARP |
BGP | | 0.002 | BGP |
OSPF | | 0.0015 | OSPF |
VLAN | влан | 0.004 | VLAN |
ACID | | 0.004 | ACID |
SOLID | солид | 0.005 | SOLID |
DRY | драй | 0.003 | DRY |
KISS | кисс | 0.003 | KISS |
YAGNI | ягни | 0.002 | YAGNI |
LGTM | | 0.002 | LGTM |
WYSIWYG | вюсивюг, визивиг | 0.003 | WYSIWYG |
GNU | гну | 0.004 | GNU |
LAMP | | 0.002 | LAMP |
JWT | | 0.003 | JWT |
OAuth | оаут | 0.003 | OAuth |
SAML | | 0.0015 | SAML |
LDAP | лдап | 0.002 | LDAP |
PEBKAC | | 0.0008 | PEBKAC |
RTFM | | 0.0012 | RTFM |
SIMD | | 0.0005 | SIMD |
POSIX | позикс | 0.0015 | POSIX |
PNG | | 0.006 | PNG |
JPEG | джейпег | 0.006 | JPEG |
GIF | гиф, джиф | 0.006 | GIF |
YAML | ямл, ямль | 0.002 | YAML |
TOML | томл | 0.0015 | TOML |
WINE | вайн | 0.0006 | WINE |
GNOME | гном | 0.0008 | GNOME |
PHP | пхп | 0.004 | PHP |
"""

# ---------------- i4r7 game that came with Windows ----------------
# Source: en.wikipedia.org/wiki/List_of_games_included_with_Microsoft_Windows (read 2026-12-30): Reversi in Windows
# 1.0 and 2.x; Solitaire from 3.0; FreeCell, Minesweeper, 3D Pinball, Internet games (XP), Mahjong Titans and Chess
# Titans (Vista), InkBall (Vista Tablet), Tinker and Hold 'Em (Vista Ultimate), Solitaire Collection (10). The per-version
# table was partly garbled when read, so Reversi as golden is weakly verified.
R7 = """
Косынка | solitaire, пасьянс, klondike, windows solitaire, пасьянс косынка, пасьянс солитер | 0.4 | Solitaire | klondike, windows solitaire
Сапёр | сапер, minesweeper, mine sweeper | 0.3 | Minesweeper | mine sweeper
Пинбол | pinball, space cadet, 3d pinball, космический кадет, пинбол космический кадет | 0.15 | 3D Pinball: Space Cadet | pinball, space cadet, 3d pinball
Червы | hearts | 0.1 | Hearts |
Паук | spider, spider solitaire, пасьянс паук | 0.12 | Spider Solitaire | spider
Свободная ячейка | freecell, фрикелл, free cell | 0.1 | FreeCell | free cell
Chess Titans | шахматы, титаны, chess | 0.04 | Chess Titans | chess
Mahjong Titans | маджонг, mahjong | 0.04 | Mahjong Titans | mahjong
Purble Place | пурбл плейс, purble | 0.03 | Purble Place | purble
Интернет-нарды | internet backgammon, нарды, backgammon | 0.02 | Internet Backgammon | backgammon
Интернет-шашки | internet checkers, шашки, checkers | 0.02 | Internet Checkers | checkers
Интернет-пики | internet spades, spades, пики | 0.015 | Internet Spades | spades
Candy Crush | кэнди краш, candy crush saga, candy crush soda saga | 0.008 | Candy Crush Saga | candy crush
Microsoft Solitaire Collection | solitaire collection, коллекция пасьянсов | 0.012 | Microsoft Solitaire Collection | solitaire collection
InkBall | инкбол, ink ball | 0.006 | InkBall | ink ball
Hold 'Em | texas hold em, холдем, холдэм | 0.004 | Hold 'Em | texas hold'em
Tinker | тинкер | 0.003 | Tinker |
Реверси | reversi, интернет-реверси, internet reversi | 0.002 | Reversi | internet reversi
Disney Magic Kingdoms | magic kingdoms | 0.002 | Disney Magic Kingdoms | magic kingdoms
FarmVille 2 | фермвилль, farmville 2 country escape, farmville | 0.003 | FarmVille 2: Country Escape | farmville
Bubble Witch 3 Saga | bubble witch | 0.003 | Bubble Witch 3 Saga | bubble witch
March of Empires | | 0.0015 | March of Empires |
Microsoft Mahjong | | 0.004 | Microsoft Mahjong |
Microsoft Jigsaw | jigsaw, пазл, пазлы | 0.002 | Microsoft Jigsaw | jigsaw
Microsoft Sudoku | sudoku, судоку | 0.003 | Microsoft Sudoku | sudoku
Rebound | | 0.0008 | Rebound (Microsoft Touch Pack) | rebound
Royal Revolt 2 | | 0.0008 | Royal Revolt 2 |
Asphalt 8 | асфальт 8 | 0.002 | Asphalt 8 | asphalt
Age of Empires: Castle Siege | castle siege | 0.0006 | Age of Empires: Castle Siege | castle siege
"""

H = "Названия по-русски и по-английски засчитываются одинаково."
EH = "Russian and English names count the same."


def both(ru, en):
    return ru, en


MSG_WHY = {"gmail": "это электронная почта", "почта": "это электронная почта", "email": "это электронная почта",
           "e-mail": "это электронная почта", "outlook": "это электронная почта", "sms": "это не приложение-мессенджер",
           "смс": "это не приложение-мессенджер"}
EN_MSG_WHY = {"gmail": "email, not a messenger", "email": "email, not a messenger", "e-mail": "email, not a messenger",
              "outlook": "email, not a messenger", "sms": "not a messenger app"}
STAT_WHY = {"p-value": "это не критерий, а число", "p value": "это не критерий, а число", "среднее": "это не критерий",
            "дисперсия": "это не критерий", "regression": "это модель, а не критерий", "регрессия": "это модель, а не критерий",
            "корреляция": "это мера связи, а не критерий"}
EN_STAT_WHY = {"p-value": "a number, not a test", "mean": "not a test", "variance": "not a test",
               "regression": "a model, not a test", "correlation": "a measure, not a test"}
LINUX_WHY = {"windows": "это не Linux", "macos": "это не Linux", "mac os": "это не Linux", "linux": "нужен конкретный дистрибутив",
             "gnu": "это проект, а не дистрибутив", "ядро": "нужен конкретный дистрибутив", "kernel": "нужен конкретный дистрибутив",
             "unix": "это не Linux", "freebsd": "это не Linux", "ios": "это не Linux"}
EN_LINUX_WHY = {"windows": "not Linux", "macos": "not Linux", "mac os": "not Linux", "linux": "a specific distribution is needed",
                "gnu": "a project, not a distribution", "kernel": "a specific distribution is needed", "unix": "not Linux",
                "freebsd": "not Linux", "ios": "not Linux"}
OLD_WHY = {"iphone": "вышел позже 1990 года", "macbook": "вышел позже 1990 года", "raspberry pi": "вышел позже 1990 года",
           "playstation": "это приставка, вышла позже 1990 года", "dendy": "это приставка", "nes": "это приставка",
           "atari 2600": "это приставка", "game boy": "это приставка"}
EN_OLD_WHY = {"iphone": "came out after 1990", "macbook": "came out after 1990", "raspberry pi": "came out after 1990",
              "playstation": "a console, after 1990", "dendy": "a console", "nes": "a console", "atari 2600": "a console",
              "game boy": "a console"}
VOICE_WHY = {"chatgpt": "это чат-бот, а не голосовой помощник", "чатгпт": "это чат-бот, а не голосовой помощник",
             "jarvis": "вымышленный помощник", "джарвис": "вымышленный помощник", "hal 9000": "вымышленный помощник",
             "echo": "это колонка, а не помощник", "homepod": "это колонка, а не помощник", "google home": "это колонка, а не помощник",
             "яндекс станция": "это колонка, а не помощник", "станция": "это колонка, а не помощник"}
EN_VOICE_WHY = {"chatgpt": "a chatbot, not a voice assistant", "jarvis": "a fictional assistant", "hal 9000": "a fictional assistant",
                "echo": "a speaker, not an assistant", "homepod": "a speaker, not an assistant", "google home": "a speaker, not an assistant",
                "yandex station": "a speaker, not an assistant"}
ACR_WHY = {"что угодно": "нужен настоящий термин", "lol": "это сетевой сленг, а не IT-термин", "лол": "это сетевой сленг, а не IT-термин",
           "asap": "это не IT-термин", "faq": "это не IT-термин"}
EN_ACR_WHY = {"lol": "slang, not an IT term", "asap": "not an IT term", "faq": "not an IT term"}
WIN_WHY = {"tetris": "с Windows не поставлялся", "тетрис": "с Windows не поставлялся", "doom": "с Windows не поставлялся",
           "дум": "с Windows не поставлялся", "skifree": "с Windows не поставлялся", "pong": "с Windows не поставлялся",
           "snake": "с Windows не поставлялся", "змейка": "с Windows не поставлялся", "dave": "с Windows не поставлялся",
           "prince of persia": "с Windows не поставлялся", "counter-strike": "с Windows не поставлялся",
           "minecraft": "с Windows не поставлялся", "dota": "с Windows не поставлялся"}
EN_WIN_WHY = {k: "never came with Windows" for k in ("tetris", "doom", "skifree", "pong", "snake", "dave", "prince of persia",
                                                    "counter-strike", "minecraft", "dota")}

rare = [
    prompt("i4r1", "Назовите мессенджер", "Любой эпохи; электронная почта не считается",
           ["мессенджер", "messenger", "приложение", "app"], R1, 0.0005, list(MSG_WHY),
           {"c": "Briar", "why": "у него нет центральных серверов: сообщения идут напрямую между устройствами по Bluetooth, Wi-Fi или Tor, а иногда и на флешке"},
           hint="Засчитывать мессенджеры и чат-приложения любой эпохи, в том числе устаревшие (ICQ, MSN) и корпоративные (Slack, Teams). Электронную почту и SMS не засчитывать. " + H,
           why=MSG_WHY,
           en={"text": "Name a messenger app", "note": "Any era; email does not count",
               "hint": "Count messenger and chat apps of any era, including dead ones (ICQ, MSN) and workplace ones (Slack, Teams). Email and SMS do not count. " + EH,
               "strip": "messenger, app", "reject": ", ".join(EN_MSG_WHY), "why": EN_MSG_WHY,
               "golden": "it has no central servers: messages go straight between devices over Bluetooth, Wi-Fi or Tor, and can even travel on a USB stick"}),
    prompt("i4r2", "Назовите статистический критерий", "Как t-критерий Стьюдента",
           ["критерий", "тест", "test", "statistical test", "статистический"], R2, 0.0005, list(STAT_WHY),
           {"c": "Точный критерий Фишера", "why": "Рональд Фишер придумал его, когда Мюриэл Бристоль заявила, что по вкусу отличит чай, в который налили молоко сначала, от чая, в который молоко добавили потом"},
           hint="Засчитывать статистические критерии и тесты гипотез (параметрические и непараметрические), в том числе тесты нормальности, стационарности и поправки на множественные сравнения. Меры (среднее), модели (регрессия) и p-value не засчитывать. " + H,
           why=STAT_WHY,
           en={"text": "Name a statistical test", "note": "Like the t-test",
               "hint": "Count statistical tests and hypothesis tests (parametric and non-parametric), including normality and stationarity tests and multiple-comparison corrections. Measures (the mean), models (regression) and p-values do not count. " + EH,
               "strip": "test, statistical test, criterion", "reject": ", ".join(EN_STAT_WHY), "why": EN_STAT_WHY,
               "golden": "Ronald Fisher devised it after Muriel Bristol claimed she could taste whether the milk or the tea went into the cup first"}),
    prompt("i4r3", "Назовите дистрибутив Linux", "Для компьютера, сервера или телефона",
           ["дистрибутив", "distribution", "distro", "linux", "линукс", "os", "ос"], R3, 0.0005, list(LINUX_WHY),
           {"c": "Slackware", "why": "самый старый дистрибутив, который до сих пор выпускается: Патрик Фолькердинг выпустил первую версию 17 июля 1993 года"},
           hint="Засчитывать дистрибутивы на ядре Linux: настольные, серверные, мобильные и специализированные, в том числе производные (Lubuntu, Rocky) и российские (Astra, ALT). Windows, macOS, FreeBSD и сам Linux как слово не засчитывать. " + H,
           why=LINUX_WHY,
           en={"text": "Name a Linux distribution", "note": "Desktop, server or phone",
               "hint": "Count distributions built on the Linux kernel: desktop, server, mobile and specialised, including derivatives (Lubuntu, Rocky) and Russian ones (Astra, ALT). Windows, macOS, FreeBSD and the word Linux alone do not count. " + EH,
               "strip": "distribution, distro, linux, os", "reject": ", ".join(EN_LINUX_WHY), "why": EN_LINUX_WHY,
               "golden": "the oldest distribution still maintained: Patrick Volkerding released the first version on 17 July 1993"}),
    prompt("i4r4", "Назовите компьютер, выпущенный до 1990 года", "Модель или машину, любой страны",
           ["компьютер", "computer", "эвм", "пк", "pc"], R4, 0.0005, list(OLD_WHY),
           {"c": "Сетунь", "why": "троичный компьютер, который в 1958 году построили в МГУ под руководством Николая Брусенцова; выпустили всего около 50 штук"},
           hint="Засчитывать конкретные модели компьютеров и ЭВМ, выпущенные до 1990 года, в любой стране, от ламповых машин до домашних (ZX Spectrum, БК-0010). Игровые приставки и модели после 1990 года не засчитывать. " + H,
           why=OLD_WHY,
           en={"text": "Name a computer released before 1990", "note": "A model or machine, any country",
               "hint": "Count specific computer models released before 1990 in any country, from tube machines to home computers (ZX Spectrum, BK-0010). Game consoles and models after 1990 do not count. " + EH,
               "strip": "computer, pc, the", "reject": ", ".join(EN_OLD_WHY), "why": EN_OLD_WHY,
               "golden": "a ternary computer built in 1958 at Moscow State University under Nikolay Brusentsov; only about 50 were made"}),
    prompt("i4r5", "Назовите голосового помощника", "В телефоне, колонке, машине или компьютере",
           ["помощник", "голосовой помощник", "assistant", "voice assistant", "ассистент"], R5, 0.0005, list(VOICE_WHY),
           {"c": "Mycroft", "why": "открытый голосовой помощник; назван по имени вымышленного компьютера из романа Хайнлайна «Луна - суровая хозяйка» 1966 года"},
           hint="Засчитывать голосовых и виртуальных помощников, в том числе открытых и устаревших. Колонки и устройства (Echo, HomePod), чат-ботов и вымышленных помощников не засчитывать. " + H,
           why=VOICE_WHY,
           en={"text": "Name a voice assistant", "note": "On a phone, speaker, car or computer",
               "hint": "Count voice and virtual assistants, including open-source and retired ones. Speakers and devices (Echo, HomePod), chatbots and fictional assistants do not count. " + EH,
               "strip": "assistant, voice assistant, the", "reject": ", ".join(EN_VOICE_WHY), "why": EN_VOICE_WHY,
               "golden": "an open-source voice assistant named after the fictional computer in Heinlein's 1966 novel The Moon Is a Harsh Mistress"}),
    prompt("i4r6", "Назовите IT-аббревиатуру", "Сами буквы, как API; настоящий термин, которым пользуются",
           ["аббревиатура", "acronym", "abbreviation", "сокращение"], R6, 0.0005, list(ACR_WHY),
           {"c": "YAML", "why": "сначала расшифровывалось как «Yet Another Markup Language», а в 2001-2002 годах стало рекурсивным «YAML Ain't Markup Language»"},
           hint="Засчитывать настоящие IT-аббревиатуры (протоколы, форматы, принципы, сети, железо), можно называть сами буквы или расшифровку. Сетевой сленг (LOL) и не-IT сокращения не засчитывать. " + H,
           why=ACR_WHY,
           en={"text": "Name an IT acronym", "note": "The letters, like API; a real term people use",
               "hint": "Count real IT acronyms (protocols, formats, principles, networking, hardware); the letters or the expansion are both fine. Internet slang (LOL) and non-IT abbreviations do not count. " + EH,
               "strip": "acronym, abbreviation", "reject": ", ".join(EN_ACR_WHY), "why": EN_ACR_WHY,
               "golden": "it first stood for Yet Another Markup Language, and in 2001-2002 became the recursive YAML Ain't Markup Language"}),
    prompt("i4r7", "Назовите игру, которая шла в комплекте с Windows", "Любой версии Windows",
           ["игра", "game", "windows", "виндовс"], R7, 0.0005, list(WIN_WHY),
           {"c": "Реверси", "why": "одна из самых первых: она шла уже с Windows 1.0 в 1985 году, задолго до Косынки"},
           hint="Засчитывать игры, которые поставлялись вместе с Windows любой версии, от Windows 1.0 до Windows 11, в том числе предустановленные игры Windows 10 (Candy Crush). Игры, которые Windows не включала (Тетрис, Doom, Змейка), не засчитывать. " + H,
           why=WIN_WHY,
           en={"text": "Name a game that came with Windows", "note": "Any version of Windows",
               "hint": "Count games that shipped with any version of Windows, from Windows 1.0 to Windows 11, including the preinstalled Windows 10 games (Candy Crush). Games Windows never included (Tetris, Doom, Snake) do not count. " + EH,
               "strip": "game, windows", "reject": ", ".join(EN_WIN_WHY), "why": EN_WIN_WHY,
               "golden": "one of the very first: it shipped with Windows 1.0 in 1985, long before Solitaire"}),
]

write_day(4, rare, OUT, EN_OUT)
