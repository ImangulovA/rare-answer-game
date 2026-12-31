"""Generate content/it/days/day11.json and content/it/en/day11_en.txt (IT Edition day 11 = 2027-01-11).

Usage (from the project folder):
    python scripts/it/gen_it_day11.py content/it/days/day11.json content/it/en/day11_en.txt
    python scripts/add_en.py content/it/days/day11.json content/it/en/day11_en.txt
    python scripts/it/verify_it_day.py content/it/days/day11.json

Prompts: content/it/candidates_days7-30.json, ids i11r1..i11r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i11r1 keyboard shortcut ----------------
# Golden: en.wikipedia.org/wiki/Magic_SysRq_key (read 2026-12-31): the REISUB mnemonic is used "to perform a safe
# reboot of a locked-up Linux computer": R keyboard to XLATE, E SIGTERM, I SIGKILL, S sync, U remount read-only,
# B reboot. (The article notes it is no longer needed to prevent filesystem corruption on modern filesystems.)
# The client normaliser strips "+", so "Ctrl+C" becomes "ctrlc"; spaced forms are added as aliases below.
CYR = {"C": "с", "V": "м", "Z": "я", "X": "ч", "A": "ф", "S": "ы", "F": "а", "P": "з", "Y": "н",
       "N": "т", "O": "щ", "W": "ц", "T": "е", "B": "и", "R": "к", "D": "в", "L": "д"}
PREFIX = {"Ctrl": "control", "Cmd": "command", "Win": "windows"}


def sc(canon, share, ru_extra="", en_extra=""):
    low = canon.lower()
    sp = low.replace("+", " ")
    forms = [sp]
    first = canon.split("+")[0]
    if first in PREFIX:
        forms.append(sp.replace(first.lower(), PREFIX[first], 1))
    ru_forms = list(forms)
    m = re.match(r"^(Ctrl|Cmd|Win|Alt)\+([A-Z])$", canon)
    if m and m.group(2) in CYR:
        ru_forms.append(f"{m.group(1).lower()} {CYR[m.group(2)]}")
        ru_forms.append(f"{m.group(1).lower()}{CYR[m.group(2)]}")
    ru_forms = [f for f in dict.fromkeys(ru_forms) if f != low]
    en_forms = [f for f in dict.fromkeys(forms) if f != low]
    ru = ", ".join(ru_forms + ([ru_extra] if ru_extra else []))
    en = ", ".join(en_forms + ([en_extra] if en_extra else []))
    return f"{canon} | {ru} | {share} | {canon} | {en}"


_SHORTCUTS = [
    ("Ctrl+C", 0.20, "копировать, копирование, скопировать", "copy"),
    ("Ctrl+V", 0.15, "вставить, вставка, paste", "paste"),
    ("Ctrl+Z", 0.09, "отменить, отмена, undo", "undo"),
    ("Ctrl+X", 0.04, "вырезать, cut", "cut"),
    ("Ctrl+A", 0.04, "выделить всё, выделить все, select all", "select all"),
    ("Ctrl+S", 0.04, "сохранить, save", "save"),
    ("Ctrl+Alt+Delete", 0.055, "ctrl alt del, три пальца, диспетчер задач вызов", "ctrl alt del, cad"),
    ("Alt+F4", 0.035, "закрыть окно, альт ф4", "close window"),
    ("Alt+Tab", 0.035, "переключить окно, альт таб", "switch window"),
    ("Ctrl+F", 0.02, "поиск, найти, find", "find"),
    ("Ctrl+P", 0.01, "печать, print", "print"),
    ("Ctrl+Y", 0.01, "повторить, redo", "redo"),
    ("Ctrl+Shift+Esc", 0.01, "диспетчер задач", "task manager"),
    ("Win+L", 0.012, "блокировка экрана, блокировка", "lock screen"),
    ("Win+D", 0.01, "свернуть всё, показать рабочий стол", "show desktop"),
    ("Win+E", 0.006, "проводник", "explorer"),
    ("Win+R", 0.008, "выполнить, win run", "run"),
    ("Win+Tab", 0.003, "", ""),
    ("Win+Shift+S", 0.006, "скриншот области, ножницы", "snipping tool"),
    ("Win+V", 0.002, "буфер обмена", "clipboard history"),
    ("Win+I", 0.003, "параметры windows", "settings"),
    ("Print Screen", 0.008, "prtsc, принт скрин, prtscn, скриншот, prt sc", "prtsc, prtscn, prt sc, screenshot"),
    ("Ctrl+N", 0.004, "новое окно, новый документ", "new window"),
    ("Ctrl+O", 0.004, "открыть", "open"),
    ("Ctrl+W", 0.006, "закрыть вкладку", "close tab"),
    ("Ctrl+T", 0.006, "новая вкладка", "new tab"),
    ("Ctrl+Shift+T", 0.006, "восстановить вкладку, вернуть вкладку", "reopen tab"),
    ("Ctrl+Tab", 0.002, "", ""),
    ("Ctrl+B", 0.004, "жирный", "bold"),
    ("Ctrl+I", 0.003, "курсив", "italic"),
    ("Ctrl+U", 0.002, "подчёркнутый", "underline"),
    ("Ctrl+R", 0.004, "", ""),
    ("F5", 0.008, "обновить, обновить страницу, ф5", "refresh, reload"),
    ("F12", 0.004, "ф12, инструменты разработчика", "devtools, developer tools"),
    ("F11", 0.003, "ф11, полный экран", "fullscreen"),
    ("F2", 0.003, "ф2, переименовать", "rename"),
    ("F1", 0.003, "ф1, справка", "help"),
    ("Ctrl+Shift+N", 0.002, "режим инкогнито", "incognito window"),
    ("Ctrl+Shift+I", 0.002, "", ""),
    ("Ctrl+L", 0.002, "очистить терминал, адресная строка", "clear terminal"),
    ("Ctrl+D", 0.006, "закладка, добавить в закладки, конец ввода", "bookmark, eof"),
    ("Ctrl+H", 0.002, "история", "history"),
    ("Ctrl+K", 0.002, "", ""),
    ("Ctrl+E", 0.002, "", ""),
    ("Ctrl+Shift+P", 0.004, "палитра команд, command palette", "command palette"),
    ("Ctrl+Shift+V", 0.003, "вставить без форматирования", "paste without formatting, paste plain text"),
    ("Ctrl+Shift+C", 0.003, "", ""),
    ("Ctrl+Home", 0.0015, "", ""),
    ("Ctrl+End", 0.0015, "", ""),
    ("Ctrl+Backspace", 0.0015, "", ""),
    ("Ctrl+Enter", 0.001, "", ""),
    ("Ctrl+Insert", 0.002, "", ""),
    ("Shift+Insert", 0.002, "", ""),
    ("Shift+Delete", 0.002, "", ""),
    ("Alt+Enter", 0.002, "", ""),
    ("Alt+Shift", 0.004, "смена раскладки, переключение раскладки", "switch layout"),
    ("Alt+Left", 0.002, "назад", "back"),
    ("Ctrl+Alt+T", 0.008, "терминал linux, открыть терминал", "open terminal"),
    ("Ctrl+Alt+L", 0.0015, "", ""),
    ("Ctrl+Shift+Delete", 0.002, "очистить историю", "clear browsing data"),
    ("Cmd+C", 0.02, "cmd+c, копировать на маке", "mac copy"),
    ("Cmd+V", 0.008, "cmd+v", ""),
    ("Cmd+Q", 0.006, "выйти из программы", "quit app"),
    ("Cmd+Space", 0.008, "spotlight, спотлайт", "spotlight"),
    ("Cmd+Tab", 0.008, "", ""),
    ("Cmd+Z", 0.004, "", ""),
    ("Cmd+W", 0.003, "", ""),
    ("Cmd+S", 0.003, "", ""),
    ("Cmd+Shift+4", 0.004, "скриншот на маке", "mac screenshot"),
    ("Cmd+Shift+3", 0.002, "", ""),
    ("Cmd+Option+Esc", 0.0015, "принудительное завершение, force quit", "force quit"),
    ("Win+Ctrl+Shift+B", 0.0008, "перезапуск видеодрайвера", "restart graphics driver"),
]
R1 = "\n".join(sc(*s) for s in _SHORTCUTS) + """
Alt+SysRq+REISUB | alt sysrq reisub, reisub, reisub mnemonic, alt sysrq r e i s u b, magic sysrq, sysrq, райсуб, рейсуб | 0.0008 | Alt+SysRq+REISUB | alt sysrq reisub, reisub, magic sysrq, sysrq
"""
ROWS1 = [
    (":wq", "это команда редактора, а не сочетание клавиш", "an editor command, not a keyboard shortcut"),
    ("ctrl", "нужно сочетание с буквой или клавишей, одной клавиши мало", "a combination is needed, one key is not enough"),
    ("сочетание клавиш", "нужно назвать конкретное сочетание", "keyboard shortcut", "name a specific shortcut"),
    ("горячие клавиши", "нужно назвать конкретное сочетание", "hotkey", "name a specific shortcut"),
    ("konami code", "это комбинация для игр, а не сочетание ОС или программы", "a game cheat code, not an OS or program shortcut"),
]

# ---------------- i11r2 supercomputer ----------------
# Golden: en.wikipedia.org/wiki/Roadrunner_(supercomputer) (read 2026-12-31): "It achieved 1.026 petaflops on
# May 25, 2008, to become the world's first TOP500 LINPACK sustained 1.0 petaflops system." Built from 12,960 IBM
# PowerXCell 8i and 6,480 AMD Opteron dual-core processors.
R2 = """
Deep Blue | дип блю, дипблю, глубокая синева, deep blue ibm | 0.19 | Deep Blue | ibm deep blue
Watson | ватсон, ibm watson, уотсон | 0.09 | Watson | ibm watson
Fugaku | фугаку | 0.06 | Fugaku |
Frontier | фронтир, olcf 4, olcf-5 | 0.06 | Frontier | oak ridge frontier
Summit | саммит, ibm summit | 0.05 | Summit | ibm summit
Cray-1 | cray 1, крей 1, крэй 1, cray1, крей-1 | 0.04 | Cray-1 | cray 1, cray1
Sunway TaihuLight | taihulight, санвей тайхулайт, тайху лайт, taihu light | 0.03 | Sunway TaihuLight | taihulight, taihu light
Tianhe-2 | тяньхэ 2, тяньхэ-2, milkyway 2, milky way 2, tianhe 2, тяньхэ | 0.03 | Tianhe-2 | tianhe 2, milkyway 2, milky way 2
Blue Gene | blue gene l, blue gene p, blue gene q, блю джин, блю джин эл, bluegene | 0.03 | Blue Gene | blue gene l, blue gene p, blue gene q, bluegene
El Capitan | эль капитан, эл капитан | 0.025 | El Capitan |
Titan | титан, cray titan | 0.02 | Titan | cray titan
Earth Simulator | землесим, симулятор земли, earth simulator 2 | 0.02 | Earth Simulator | earth simulator 2
Lomonosov | ломоносов, mgu lomonosov, мгу ломоносов | 0.02 | Lomonosov | lomonosov supercomputer
Lomonosov-2 | ломоносов 2, ломоносов-2, lomonosov 2 | 0.008 | Lomonosov-2 | lomonosov 2
Aurora | аврора, aurora argonne | 0.015 | Aurora | argonne aurora
Colossus | колосс, xai colossus, colossus xai | 0.008 | Colossus | xai colossus
Jaguar | ягуар, cray jaguar | 0.01 | Jaguar | cray jaguar
Tianhe-1A | tianhe 1a, tianhe-1, tianhe 1, тяньхэ 1а, тяньхэ-1а | 0.01 | Tianhe-1A | tianhe 1a, tianhe 1
K computer | к компьютер, kei, кей, k supercomputer | 0.01 | K computer | kei, k supercomputer
Sierra | сьерра, ibm sierra | 0.01 | Sierra | ibm sierra
LUMI | луми, lumi finland | 0.01 | LUMI |
ASCI Red | аси ред, asci red intel | 0.008 | ASCI Red | asci red intel
Cray-2 | cray 2, крей 2, крэй 2 | 0.008 | Cray-2 | cray 2
Sequoia | секвойя, ibm sequoia | 0.008 | Sequoia | ibm sequoia
CDC 6600 | cdc6600, сдс 6600, control data 6600 | 0.008 | CDC 6600 | cdc6600, control data 6600
БЭСМ-6 | бэсм 6, besm-6, besm 6, besm6, бэсм6 | 0.008 | BESM-6 | besm 6, besm6
Piz Daint | пиц дайнт, пиз дайнт | 0.008 | Piz Daint |
Mira | мира, ibm mira | 0.004 | Mira | ibm mira

Червоненкис | chervonenkis, yandex chervonenkis, яндекс червоненкис | 0.006 | Chervonenkis | yandex chervonenkis
Ляпунов | lyapunov, yandex lyapunov, яндекс ляпунов | 0.004 | Lyapunov | yandex lyapunov
Галушкин | galushkin, yandex galushkin, яндекс галушкин | 0.004 | Galushkin | yandex galushkin
Кристофари | christofari, sber christofari, сбер кристофари | 0.004 | Christofari | sber christofari
Christofari Neo | кристофари нео, christofari neo | 0.0015 | Christofari Neo | christofari neo
МТС GROM | mts grom, гром мтс, мтс гром | 0.0015 | MTS GROM | grom
Эльбрус-2 | эльбрус 2, elbrus-2, elbrus 2 | 0.003 | Elbrus-2 | elbrus 2
Blue Waters | блю вотерс | 0.006 | Blue Waters |
Stampede | стампид | 0.004 | Stampede |
Pleiades | плеяды, nasa pleiades | 0.004 | Pleiades | nasa pleiades
Columbia | columbia nasa, nasa columbia | 0.0015 | Columbia | nasa columbia
Leonardo | леонардо, cineca leonardo | 0.004 | Leonardo | cineca leonardo
Eagle | игл, microsoft eagle, azure eagle | 0.003 | Eagle | microsoft eagle, azure eagle
Perlmutter | перлмуттер | 0.003 | Perlmutter |
Selene | селена, nvidia selene | 0.004 | Selene | nvidia selene
Eos | эос, nvidia eos | 0.002 | Eos | nvidia eos
Dojo | додзё, tesla dojo | 0.004 | Dojo | tesla dojo
Research SuperCluster | meta rsc, rsc, meta research supercluster | 0.002 | Research SuperCluster | meta rsc, rsc
Condor Galaxy | кондор гэлакси | 0.0008 | Condor Galaxy |
Gyoukou | гёкоу, gyoukou zettascaler | 0.0008 | Gyoukou | zettascaler gyoukou
MareNostrum | маре нострум, маренострум, mare nostrum | 0.006 | MareNostrum | mare nostrum
SuperMUC | супермюнхен, super muc | 0.003 | SuperMUC | super muc
JUWELS | юэльс | 0.002 | JUWELS |
Jean Zay | жан зей | 0.0015 | Jean Zay |
Hawk | hlrs hawk | 0.001 | Hawk | hlrs hawk
Red Storm | рэд сторм | 0.0015 | Red Storm |
Sunway OceanLight | oceanlight, оушенлайт | 0.002 | Sunway OceanLight | oceanlight
ILLIAC IV | иллиак 4, иллиак iv, illiac 4 | 0.006 | ILLIAC IV | illiac 4
Connection Machine | cm-5, cm5, cm 5, connection machine cm-5, thinking machines cm-5 | 0.004 | Connection Machine | cm-5, cm 5, cm5
Intel Paragon | paragon, парагон | 0.002 | Intel Paragon | paragon
ASCI White | аси уайт, asci white ibm | 0.004 | ASCI White | asci white ibm
Cray X-MP | cray xmp, x-mp, крей x-mp | 0.003 | Cray X-MP | cray xmp, x mp
Cray Y-MP | cray ymp, y-mp | 0.002 | Cray Y-MP | cray ymp, y mp
Anton | антон, anton d e shaw, d e shaw anton | 0.0015 | Anton | d e shaw anton
Cheyenne | шайенн | 0.001 | Cheyenne |
Roadrunner | роадраннер, roadrunner ibm, los alamos roadrunner, дорожный бегун, чапараль | 0.0024 | Roadrunner | roadrunner ibm, los alamos roadrunner
"""
ROWS2 = [
    ("eniac", "ENIAC (1945) считается первым компьютером общего назначения, а не суперкомпьютером", "ENIAC (1945) is an early general-purpose computer, not a supercomputer"),
    ("cray", "Cray это компания, нужно назвать конкретную машину", "a company, name a specific machine"),
    ("ibm", "IBM это компания, нужно назвать конкретную машину", "a company, name a specific machine"),
    ("суперкомпьютер", "нужно назвать конкретную машину", "supercomputer", "name a specific machine"),
    ("skynet", "это вымышленная ИИ-система, а не реальная машина", "a fictional AI system, not a real machine"),
    ("folding home", "это проект распределённых вычислений, а не одна машина", "a distributed computing project, not a single machine"),
    ("кластер", "нужно назвать конкретную машину", "cluster", "name a specific machine"),
    ("colossus 1944", "ранний ламповый компьютер для расшифровки, не суперкомпьютер", "an early codebreaking machine, not a supercomputer"),
]

# ---------------- i11r3 ML metric ----------------
# Golden: en.wikipedia.org/wiki/Brier_score (read 2026-12-31): "It was proposed by Glenn W. Brier in 1950." in the
# paper "Verification of Forecasts Expressed in Terms of Probability". The article does not state the purpose in one
# sentence, so the golden explanation is limited to inventor, year and paper title.
R3 = """
Accuracy | аккуратность, точность классификации, доля правильных ответов, акураси, accuracy score, аккураси | 0.25 | Accuracy | accuracy score
Precision | точность, прецизион, precision score, positive predictive value, ppv | 0.11 | Precision | precision score, positive predictive value, ppv
Recall | полнота, реколл, sensitivity, чувствительность, true positive rate, tpr | 0.10 | Recall | sensitivity, true positive rate, tpr
F1 score | f1, f1-score, f1 мера, f мера, f1 мера, f-мера, f1 score, f-score | 0.11 | F1 score | f1, f1-score, f measure, f score, f1 measure
ROC AUC | auc, roc-auc, auc roc, площадь под кривой, roc auc score, auc-roc, rocauc | 0.08 | ROC AUC | auc, roc-auc, auc roc, auc-roc
MSE | mean squared error, среднеквадратичная ошибка, среднеквадратическая ошибка, мсе | 0.05 | MSE | mean squared error
RMSE | root mean squared error, корень из mse, ркмсе, корень из среднеквадратичной ошибки | 0.035 | RMSE | root mean squared error
MAE | mean absolute error, средняя абсолютная ошибка, мае | 0.035 | MAE | mean absolute error
R-squared | r2, r 2, r squared, коэффициент детерминации, r2 score, r2-score, r квадрат, rsquared | 0.03 | R-squared | r2, r squared, r2 score, coefficient of determination
Log loss | logloss, лог лосс, кросс-энтропия, cross entropy, кросс энтропия, binary cross entropy, log-loss | 0.012 | Log loss | logloss, cross entropy, binary cross entropy, log-loss
MAPE | mean absolute percentage error, средняя абсолютная процентная ошибка, мапе | 0.01 | MAPE | mean absolute percentage error
BLEU | блю, bleu score | 0.012 | BLEU | bleu score
Perplexity | перплексия, перплексити, ppl | 0.012 | Perplexity | ppl
mAP | mean average precision, map, средняя средняя точность | 0.01 | mAP | mean average precision, map
ROUGE | руж, rouge score, rouge-l, rouge l, rouge-1 | 0.008 | ROUGE | rouge score, rouge-l, rouge l
Specificity | специфичность, true negative rate, tnr | 0.005 | Specificity | true negative rate, tnr
Balanced accuracy | сбалансированная точность, balanced accuracy score | 0.004 | Balanced accuracy | balanced accuracy score
Cohen's kappa | cohen kappa, каппа коэна, kappa, каппа, cohens kappa | 0.004 | Cohen's kappa | cohen kappa, kappa
Matthews correlation coefficient | mcc, коэффициент корреляции мэтьюса, коэффициент мэтьюса, matthews correlation | 0.004 | Matthews correlation coefficient | mcc, matthews correlation
IoU | intersection over union, jaccard, jaccard index, коэффициент жаккара, индекс жаккара, miou, mean iou, иу | 0.008 | IoU | intersection over union, jaccard index, miou, mean iou
Dice coefficient | dice score, dice, коэффициент дайса, dice loss, sørensen dice, sorensen dice | 0.004 | Dice coefficient | dice score, dice, sorensen dice
Gini coefficient | gini, коэффициент джини, джини, gini index, normalized gini | 0.006 | Gini coefficient | gini, gini index, normalized gini
KS statistic | ks, kolmogorov smirnov, колмогоров смирнов, статистика колмогорова смирнова, ks test | 0.004 | KS statistic | ks, kolmogorov smirnov
Silhouette score | silhouette, силуэт, коэффициент силуэта, silhouette coefficient | 0.006 | Silhouette score | silhouette, silhouette coefficient
Davies-Bouldin index | davies bouldin, индекс дэвиса болдина, davies bouldin index | 0.001 | Davies-Bouldin index | davies bouldin
Calinski-Harabasz index | calinski harabasz, индекс калински харабаса | 0.001 | Calinski-Harabasz index | calinski harabasz
Adjusted Rand index | ari, adjusted rand score, скорректированный индекс рэнда | 0.002 | Adjusted Rand index | ari, adjusted rand score
Normalized mutual information | nmi, нормализованная взаимная информация | 0.002 | Normalized mutual information | nmi
NDCG | ndcg score, dcg, normalized discounted cumulative gain, ндсг | 0.006 | NDCG | dcg, ndcg score, normalized discounted cumulative gain
MRR | mean reciprocal rank, mrr score | 0.003 | MRR | mean reciprocal rank
Precision at k | precision@k, p@k, precision k | 0.003 | Precision at k | precision@k, p@k
Recall at k | recall@k, r@k, recall k | 0.002 | Recall at k | recall@k, r@k
Top-k accuracy | top 5 accuracy, top-5 accuracy, top-1 accuracy, top 1 accuracy, top k accuracy, топ 5 точность | 0.006 | Top-k accuracy | top 5 accuracy, top 1 accuracy
Average precision | ap, average precision score, pr auc, auc pr, precision recall auc, pr-auc | 0.006 | Average precision | ap, pr auc, auc pr, pr-auc
Macro F1 | macro f1, macro-f1, f1 macro, макро f1 | 0.002 | Macro F1 | macro f1, macro-f1, f1 macro
Micro F1 | micro f1, micro-f1, f1 micro, микро f1 | 0.0015 | Micro F1 | micro f1, micro-f1, f1 micro
F-beta score | fbeta, f beta, f2 score, f2, f0.5, f-beta | 0.003 | F-beta score | fbeta, f beta, f2 score
Explained variance | объяснённая дисперсия, explained variance score, объясненная дисперсия | 0.002 | Explained variance | explained variance score
SMAPE | symmetric mape, smape score | 0.003 | SMAPE | symmetric mape
MSLE | mean squared logarithmic error, rmsle, root mean squared log error | 0.0015 | MSLE | mean squared logarithmic error, rmsle
Median absolute error | medae, медианная абсолютная ошибка | 0.0015 | Median absolute error | medae
Word error rate | wer, частота ошибок слов, вер | 0.004 | Word error rate | wer
Character error rate | cer | 0.002 | Character error rate | cer
FID | fréchet inception distance, frechet inception distance, fid score | 0.004 | FID | frechet inception distance, fid score
Inception score | is score, inception score is | 0.002 | Inception score | is score
PSNR | peak signal to noise ratio, пиковое отношение сигнал шум | 0.003 | PSNR | peak signal to noise ratio
SSIM | structural similarity, индекс структурного сходства, ssim index | 0.003 | SSIM | structural similarity, ssim index
BERTScore | bert score, берт скор | 0.002 | BERTScore | bert score
METEOR | метеор, meteor score | 0.003 | METEOR | meteor score
Exact match | em, точное совпадение, exact match score | 0.002 | Exact match | em
Hamming loss | потеря хэмминга, hamming distance | 0.0012 | Hamming loss | hamming distance
Pearson correlation | pearson, корреляция пирсона, коэффициент корреляции пирсона, pearson r | 0.004 | Pearson correlation | pearson, pearson r
Spearman correlation | spearman, корреляция спирмена, коэффициент спирмена, spearman rho | 0.003 | Spearman correlation | spearman, spearman rho
Concordance index | c-index, c index, cindex, индекс конкордации | 0.001 | Concordance index | c-index, c index
Expected calibration error | ece, ожидаемая ошибка калибровки | 0.002 | Expected calibration error | ece
Lift | лифт, lift chart, lift score | 0.002 | Lift | lift chart
Youden's index | youden, youden j, индекс юдена, youdens index | 0.0008 | Youden's index | youden, youden j
Fowlkes-Mallows index | fowlkes mallows, индекс фолкса мэллоуса | 0.0006 | Fowlkes-Mallows index | fowlkes mallows
Hit rate | hr, hit rate at k, hitrate | 0.002 | Hit rate | hr, hit rate at k
CLIP score | clipscore, clip-score | 0.0012 | CLIP score | clipscore
Log-likelihood | log likelihood, логарифм правдоподобия, лог правдоподобие, loglikelihood | 0.002 | Log-likelihood | log likelihood, loglikelihood
Brier score | brier, брайер, оценка брайера, шкала брайера, brier score loss | 0.0024 | Brier score | brier, brier score loss
"""
ROWS3 = [
    ("confusion matrix", "это таблица, а не числовая метрика", "матрица ошибок", "a table, not a numeric metric"),
    ("матрица ошибок", "это таблица, а не числовая метрика", "error matrix", "a table, not a numeric metric"),
    ("loss", "общее слово, нужна конкретная метрика", "loss function", "a general word, a specific metric is needed"),
    ("функция потерь", "общее слово, нужна конкретная метрика", "cost function", "a general word, a specific metric is needed"),
    ("метрика", "нужно назвать конкретную метрику", "metric", "name a specific metric"),
    ("roc curve", "это кривая, а не число; число называется ROC AUC", "a curve, not a number; the number is ROC AUC"),
]

# ---------------- i11r4 R package ----------------
# Golden: en.wikipedia.org/wiki/Knitr (read 2026-12-31): "a software engine for dynamic report generation with R";
# author Yihui Xie; first released 17 January 2012; "knitr was inspired by Sweave and written with a different
# design for better modularization." Share 0.0024 is a mild underestimate for a very well-known package (unverified).
R4 = """
ggplot2 | ggplot, гг плот, джиджиплот, ggplot 2 | 0.20 | ggplot2 | ggplot, ggplot 2
dplyr | диплаер, дплаир, дэплайр | 0.15 | dplyr |
tidyverse | тайдиверс, тидиверс, tidy verse | 0.10 | tidyverse | tidy verse
data.table | datatable, дата тейбл, дататейбл, data table | 0.05 | data.table | datatable, data table
shiny | шайни, шини | 0.04 | shiny |
tidyr | тайдир, тидир | 0.03 | tidyr |
caret | карет, каре | 0.025 | caret |
stringr | стрингр, стрингер | 0.025 | stringr |
lubridate | любридейт, лубридейт | 0.02 | lubridate |
rmarkdown | r markdown, рмаркдаун, r маркдаун | 0.02 | rmarkdown | r markdown
purrr | пурр, перр | 0.015 | purrr |
readr | ридер, рид ар | 0.015 | readr |
tibble | тиббл, тибл | 0.012 | tibble |
lme4 | лме4, lme 4 | 0.012 | lme4 |
devtools | девтулс, dev tools | 0.012 | devtools | dev tools
randomForest | random forest, рандом форест, randomforest | 0.012 | randomForest | random forest
plotly | плотли | 0.012 | plotly |
MASS | масс | 0.01 | MASS |
magrittr | магриттр | 0.01 | magrittr |
xgboost | иксджибуст, xg boost | 0.01 | xgboost | xg boost
forcats | форкатс | 0.008 | forcats |
Rcpp | рцпп, r cpp, ар си плюс плюс | 0.008 | Rcpp | r cpp
plyr | плайр | 0.008 | plyr |
reshape2 | reshape, решейп, решейп2 | 0.008 | reshape2 | reshape
glmnet | глмнет | 0.008 | glmnet |
e1071 | е1071 | 0.006 | e1071 |
survival | сурвайвал | 0.006 | survival |
igraph | игра, айграф, igraph | 0.006 | igraph |
leaflet | лифлет | 0.006 | leaflet |
jsonlite | json lite, джейсон лайт | 0.006 | jsonlite | json lite
rvest | рвест, rvest | 0.006 | rvest |
sf | simple features, сф | 0.006 | sf | simple features
forecast | прогноз, forecast package | 0.006 | forecast |
broom | брум | 0.006 | broom |
testthat | тест зэт, test that | 0.006 | testthat | test that
tidymodels | тайдимоделс, tidy models | 0.006 | tidymodels | tidy models
readxl | read xl, ридэксель | 0.005 | readxl | read xl
rpart | рпарт, r part | 0.005 | rpart | r part
reticulate | ретикулейт | 0.005 | reticulate |
foreach | форич, фореч | 0.005 | foreach |
ranger | рейнджер | 0.005 | ranger |
DT | dt, дт | 0.004 | DT | dt
httr | хттр | 0.004 | httr |
zoo | зу | 0.004 | zoo |
mgcv | мгкв | 0.004 | mgcv |
nlme | нлме | 0.004 | nlme |
car | кар | 0.004 | car |
scales | скейлс | 0.004 | scales |
patchwork | патчворк | 0.004 | patchwork |
lattice | латтис | 0.004 | lattice |
roxygen2 | роксиген, roxygen | 0.004 | roxygen2 | roxygen
renv | ренв | 0.004 | renv |
janitor | джанитор | 0.004 | janitor |
glue | глю | 0.004 | glue |
bookdown | букдаун | 0.004 | bookdown |
openxlsx | open xlsx, опенэксельэсикс | 0.004 | openxlsx | open xlsx
haven | хейвен | 0.004 | haven |
DBI | dbi, дби | 0.004 | DBI | dbi
mice | майс | 0.004 | mice |
brms | брмс | 0.004 | brms |
Seurat | сёра, серат | 0.004 | Seurat |
DESeq2 | deseq, дисек2 | 0.004 | DESeq2 | deseq
quantmod | квантмод | 0.003 | quantmod |
xts | иксцтс | 0.003 | xts |
raster | растр | 0.003 | raster |
Hmisc | хмиск | 0.003 | Hmisc |
psych | сайк | 0.003 | psych |
cowplot | каувплот | 0.003 | cowplot |
gridExtra | grid extra, грид экстра | 0.003 | gridExtra | grid extra
RColorBrewer | rcolorbrewer, color brewer, колор брюэр | 0.003 | RColorBrewer | color brewer
viridis | виридис | 0.003 | viridis |
Matrix | матрикс | 0.003 | Matrix |
usethis | юзфис, use this | 0.003 | usethis | use this
here | хир | 0.003 | here |
limma | лимма | 0.003 | limma |
boot | бут | 0.003 | boot |
tm | text mining, тм | 0.003 | tm | text mining
tidytext | тайдитекст | 0.003 | tidytext |
mlr3 | млр3 | 0.003 | mlr3 |
keras | керас | 0.003 | keras |
torch | торч | 0.003 | torch |
h2o | аш ту о | 0.003 | h2o |
rstan | рстан | 0.003 | rstan |
doParallel | do parallel, допараллел | 0.003 | doParallel | do parallel
plumber | пламбер | 0.003 | plumber |
dbplyr | дбплаер | 0.003 | dbplyr |
RSQLite | rsqlite | 0.003 | RSQLite | rsqlite
BiocManager | bioc manager, биокменеджер | 0.002 | BiocManager | bioc manager
skimr | скимр | 0.002 | skimr |
sp | сп | 0.002 | sp |
terra | терра | 0.002 | terra |
foreign | форин | 0.002 | foreign |
tensorflow | тензорфлоу | 0.002 | tensorflow |
writexl | write xl | 0.002 | writexl | write xl
flexdashboard | флекс дашборд | 0.002 | flexdashboard |
blogdown | блогдаун | 0.002 | blogdown |
xaringan | шаринган | 0.002 | xaringan |
pkgdown | pkg down | 0.002 | pkgdown | pkg down
rlang | рланг | 0.002 | rlang |
future | фьючер | 0.002 | future |
lightgbm | light gbm, лайтгбм | 0.002 | lightgbm | light gbm
XML | хмл | 0.002 | XML |
clusterProfiler | cluster profiler | 0.0015 | clusterProfiler | cluster profiler
edgeR | edger | 0.0015 | edgeR | edger
tseries | тсериес | 0.0015 | tseries |
parsnip | парснип | 0.0015 | parsnip |
recipes | рецепты, recipes package | 0.0015 | recipes |
RPostgres | r postgres | 0.0012 | RPostgres | r postgres
Biostrings | биострингс | 0.0012 | Biostrings |
GenomicRanges | genomic ranges | 0.0012 | GenomicRanges | genomic ranges
text2vec | text 2 vec | 0.0012 | text2vec | text 2 vec
MCMCpack | mcmc pack | 0.0012 | MCMCpack | mcmc pack
vctrs | вектрс | 0.001 | vctrs |
ComplexHeatmap | complex heatmap | 0.001 | ComplexHeatmap | complex heatmap
yardstick | ярдстик | 0.001 | yardstick |
bench | бенч | 0.001 | bench |
microbenchmark | микробенчмарк | 0.001 | microbenchmark |
profvis | профвис | 0.001 | profvis |
covr | ковр | 0.001 | covr |
knitr | нитр, книтр, книттер | 0.0024 | knitr | knit r
"""
ROWS4 = [
    ("python", "это другой язык, нужен пакет для R", "another language, an R package is needed"),
    ("pandas", "это библиотека Python, а не пакет R", "a Python library, not an R package"),
    ("numpy", "это библиотека Python, а не пакет R", "a Python library, not an R package"),
    ("rstudio", "это среда разработки, а не пакет", "an IDE, not a package"),
    ("base", "это ядро языка, а не отдельный пакет из CRAN", "the core of the language, not a separate CRAN package"),
    ("пакет", "нужно назвать конкретный пакет", "package", "name a specific package"),
]

# ---------------- i11r5 Python built-in function ----------------
# Golden: docs.python.org/3/library/functions.html (read 2026-12-31), callable(): "Added in version 3.2: This
# function was first removed in Python 3.0 and then brought back in Python 3.2."
R5 = """
print | принт, print(), пинт | 0.22 | print | print()
len | лен, len(), length | 0.20 | len | len()
range | рэндж, ренж, range() | 0.06 | range | range()
input | инпут, input() | 0.05 | input | input()
int | инт, int() | 0.04 | int | int()
str | стр, str() | 0.04 | str | str()
list | лист, list() | 0.03 | list | list()
dict | дикт, dict() | 0.03 | dict | dict()
type | тайп, type() | 0.03 | type | type()
open | опен, open() | 0.03 | open | open()
sum | сам, sum() | 0.02 | sum | sum()
max | макс, max() | 0.02 | max | max()
min | мин, min() | 0.02 | min | min()
sorted | сортед, sorted() | 0.02 | sorted | sorted()
enumerate | энумерейт, enumerate() | 0.02 | enumerate | enumerate()
zip | зип, zip() | 0.02 | zip | zip()
map | мап, map() | 0.015 | map | map()
filter | фильтр, filter() | 0.015 | filter | filter()
float | флоат, float() | 0.015 | float | float()
set | сет, set() | 0.012 | set | set()
isinstance | исинстанс, isinstance() | 0.012 | isinstance | isinstance()
tuple | тупл, tuple() | 0.01 | tuple | tuple()
bool | бул, bool() | 0.01 | bool | bool()
abs | абс, abs() | 0.01 | abs | abs()
round | раунд, round() | 0.01 | round | round()
eval | эвал, eval() | 0.008 | eval | eval()
any | эни, any() | 0.006 | any | any()
all | олл, all() | 0.006 | all | all()
id | айди, id() | 0.006 | id | id()
help | хелп, help() | 0.006 | help | help()
dir | дир, dir() | 0.005 | dir | dir()
exec | экзек, exec() | 0.005 | exec | exec()
chr | чр, chr() | 0.005 | chr | chr()
ord | орд, ord() | 0.005 | ord | ord()
reversed | реверсед, reversed() | 0.005 | reversed | reversed()
super | супер, super() | 0.004 | super | super()
repr | репр, repr() | 0.004 | repr | repr()
hex | хекс, hex() | 0.003 | hex | hex()
bin | бин, bin() | 0.003 | bin | bin()
format | формат, format() | 0.003 | format | format()
hash | хеш, hash() | 0.003 | hash | hash()
iter | итер, iter() | 0.003 | iter | iter()
next | некст, next() | 0.003 | next | next()
property | проперти, property() | 0.003 | property | property()
getattr | гетатр, getattr() | 0.003 | getattr | getattr()
divmod | дивмод, divmod() | 0.003 | divmod | divmod()
pow | пау, pow() | 0.003 | pow | pow()
bytes | байтс, bytes() | 0.003 | bytes | bytes()
frozenset | фрозенсет, frozenset() | 0.003 | frozenset | frozenset()
object | обджект, object() | 0.003 | object | object()
oct | окт, oct() | 0.002 | oct | oct()
staticmethod | статикметод, staticmethod() | 0.002 | staticmethod | staticmethod()
classmethod | класметод, classmethod() | 0.002 | classmethod | classmethod()
setattr | сетатр, setattr() | 0.002 | setattr | setattr()
hasattr | хасатр, hasattr() | 0.002 | hasattr | hasattr()
bytearray | байтарей, bytearray() | 0.002 | bytearray | bytearray()
complex | комплекс, complex() | 0.002 | complex | complex()
globals | глобалс, globals() | 0.002 | globals | globals()
locals | локалс, locals() | 0.002 | locals | locals()
delattr | делатр, delattr() | 0.0012 | delattr | delattr()
slice | слайс, slice() | 0.0015 | slice | slice()
vars | варс, vars() | 0.0015 | vars | vars()
compile | компайл, compile() | 0.0012 | compile | compile()
breakpoint | брейкпоинт, breakpoint() | 0.0012 | breakpoint | breakpoint()
issubclass | иссабкласс, issubclass() | 0.0012 | issubclass | issubclass()
ascii | аски, ascii() | 0.0012 | ascii | ascii()
memoryview | меморивью, memoryview() | 0.0008 | memoryview | memoryview()
aiter | айтер, aiter() | 0.0006 | aiter | aiter()
anext | анекст, anext() | 0.0006 | anext | anext()
callable | коллебл, callable() | 0.0024 | callable | callable()
"""
ROWS5 = [
    ("import", "это оператор, а не функция", "a statement, not a function"),
    ("def", "это ключевое слово, а не функция", "a keyword, not a function"),
    ("lambda", "это ключевое слово, а не встроенная функция", "a keyword, not a built-in function"),
    ("append", "это метод списка, а не встроенная функция", "a list method, not a built-in function"),
    ("numpy", "это сторонняя библиотека, а не встроенная функция", "a third-party library, not a built-in"),
    ("функция", "нужно назвать конкретную функцию", "function", "name a specific function"),
]

# ---------------- i11r6 Yandex product or service ----------------
# Golden: ru.wikipedia.org/wiki/Яндекс (read 2026-12-31): "в июле 2017 года была выложена в открытый доступ
# библиотека CatBoost" (used in Yandex search, Zen and weather).
def ya(ru, en, share, ru_extra="", en_extra=""):
    low = ru.lower()
    rest = low.split(" ", 1)[1] if low.startswith("яндекс ") else ""
    ru_forms = []
    if rest:
        ru_forms.append("яндекс." + rest)
        ru_forms.append(rest)
    if ru_extra:
        ru_forms.append(ru_extra)
    en_forms = []
    if en.lower().startswith("yandex "):
        r = en.lower().split(" ", 1)[1]
        en_forms.append("yandex." + r)
        en_forms.append("ya " + r)
    if en_extra:
        en_forms.append(en_extra)
    return f"{ru} | {', '.join(ru_forms)} | {share} | {en} | {', '.join(en_forms)}"


_YA = [
    ("Яндекс Карты", "Yandex Maps", 0.24, "яндекс карта, ямапс", "yandex maps app"),
    ("Яндекс Поиск", "Yandex Search", 0.11, "яндекс, yandex, поисковик яндекса, поиск яндекса, ya.ru, я ру", "yandex, yandex search engine, ya.ru"),
    ("Яндекс Музыка", "Yandex Music", 0.08, "яндекс музыка, ямузыка, я музыка", "yandex music"),
    ("Яндекс Такси", "Yandex Taxi", 0.08, "яндекс go, яндекс го, yandex go, ямаркет такси", "yandex go"),
    ("Алиса", "Alice", 0.07, "яндекс алиса, голосовой помощник яндекса, yandex alice, alice yandex", "yandex alice, alice assistant"),
    ("Яндекс Диск", "Yandex Disk", 0.05, "ядиск", "yandex disk"),
    ("Яндекс Браузер", "Yandex Browser", 0.05, "яндекс браузер, ябраузер, я браузер", "yandex browser, yabrowser"),
    ("Яндекс Почта", "Yandex Mail", 0.045, "яндекс почта, ямейл, yandex.mail", "yandex mail, yamail"),
    ("Яндекс Маркет", "Yandex Market", 0.045, "ямаркет, яндекс маркет", "yandex market"),
    ("Яндекс Еда", "Yandex Eats", 0.045, "яндекс еда, yandex eda", "yandex food, yandex eda"),
    ("Кинопоиск", "Kinopoisk", 0.045, "яндекс кинопоиск, kinopoisk, кинопоиск hd", "kinopoisk hd, yandex kinopoisk"),
    ("Яндекс Дзен", "Yandex Zen", 0.03, "дзен, zen, yandex zen", "zen, yandex zen"),
    ("Яндекс Плюс", "Yandex Plus", 0.02, "яндекс плюс, плюс, подписка плюс", "yandex plus, plus"),
    ("Яндекс Переводчик", "Yandex Translate", 0.02, "яндекс переводчик, перевод яндекса, yandex translator", "yandex translator, yandex translate"),
    ("Яндекс Навигатор", "Yandex Navigator", 0.02, "яндекс навигатор, навигатор яндекса, яндекс навигация", "yandex navigator, yandex navi, yandex navigation"),
    ("Яндекс Станция", "Yandex Station", 0.02, "станция, умная колонка яндекса, колонка с алисой, яндекс станция мини, яндекс станция лайт", "yandex station, yandex smart speaker"),
    ("Яндекс Погода", "Yandex Weather", 0.015, "яндекс погода", "yandex weather"),
    ("Яндекс Лавка", "Yandex Lavka", 0.015, "лавка, яндекс лавка", "lavka, yandex lavka"),
    ("Яндекс Метрика", "Yandex Metrica", 0.015, "метрика, яндекс метрика, яндекс метрика аналитика", "yandex metrica, yandex metrika, metrika"),
    ("Яндекс Директ", "Yandex Direct", 0.012, "директ, яндекс директ", "yandex direct, direct"),
    ("Яндекс Облако", "Yandex Cloud", 0.012, "yandex cloud, яндекс клауд, облако яндекса, яндекс.облако", "yandex cloud"),
    ("Яндекс Деньги", "Yandex Money", 0.012, "яндекс деньги, юmoney, юмани, юmoney", "yandex money, yoomoney, yoomoney"),
    ("Яндекс Картинки", "Yandex Images", 0.01, "яндекс картинки, поиск по картинкам яндекс", "yandex images, yandex pictures"),
    ("Яндекс Новости", "Yandex News", 0.008, "яндекс новости, новости яндекса", "yandex news"),
    ("Яндекс Практикум", "Yandex Practicum", 0.008, "практикум, яндекс практикум", "yandex practicum, practicum"),
    ("Яндекс Драйв", "Yandex Drive", 0.008, "яндекс драйв, драйв, каршеринг яндекса", "yandex drive, drive"),
    ("YandexGPT", "YandexGPT", 0.008, "яндекс gpt, яндекс гпт, yandex gpt, yagpt, яндексgpt, яндекс гпт", "yandex gpt, yagpt"),
    ("Яндекс Игры", "Yandex Games", 0.006, "яндекс игры", "yandex games"),
    ("Яндекс Авто.ру", "Yandex Auto.ru", 0.005, "авто ру, auto.ru, autoru, автору, яндекс авто", "auto ru, autoru, yandex auto"),
    ("Яндекс Толока", "Yandex Toloka", 0.005, "толока, toloka, яндекс.толока", "toloka, yandex toloka"),
    ("Яндекс Услуги", "Yandex Services", 0.004, "яндекс услуги, яндекс.услуги", "yandex uslugi, yandex services"),
    ("Яндекс Телемост", "Yandex Telemost", 0.004, "телемост, яндекс телемост", "telemost, yandex telemost"),
    ("Яндекс Расписания", "Yandex Schedules", 0.004, "расписания, яндекс расписания", "yandex rasp, yandex schedules"),
    ("Яндекс Недвижимость", "Yandex Realty", 0.004, "недвижимость яндекса, яндекс недвижимость", "yandex realty, yandex real estate"),
    ("Яндекс Путешествия", "Yandex Travel", 0.004, "путешествия, яндекс путешествия", "yandex travel"),
    ("Яндекс Вордстат", "Yandex Wordstat", 0.004, "вордстат, wordstat, яндекс.вордстат", "wordstat, yandex wordstat"),
    ("Яндекс Видео", "Yandex Video", 0.004, "яндекс видео", "yandex video"),
    ("Яндекс Афиша", "Yandex Afisha", 0.004, "афиша, яндекс афиша", "afisha, yandex afisha"),
    ("Яндекс Фотки", "Yandex Fotki", 0.004, "фотки, яндекс фотки, яндекс.фотки", "fotki, yandex fotki"),
    ("Яндекс Радио", "Yandex Radio", 0.004, "яндекс радио", "yandex radio"),
    ("Яндекс Книги", "Yandex Books", 0.004, "яндекс книги", "yandex books"),
    ("Яндекс Вебмастер", "Yandex Webmaster", 0.004, "вебмастер, яндекс вебмастер", "webmaster, yandex webmaster"),
    ("Яндекс 360", "Yandex 360", 0.004, "яндекс 360", "yandex 360"),
    ("ClickHouse", "ClickHouse", 0.004, "кликхаус, click house", "click house"),
    ("Яндекс Учебник", "Yandex Uchebnik", 0.003, "учебник, яндекс учебник", "yandex uchebnik, uchebnik"),
    ("Яндекс Доставка", "Yandex Delivery", 0.003, "яндекс доставка, яндекс деливери, яндекс go доставка", "yandex delivery"),
    ("Яндекс Пробки", "Yandex Traffic", 0.003, "пробки, яндекс пробки", "yandex traffic, yandex probki"),
    ("Яндекс Кью", "Yandex Q", 0.003, "кью, яндекс кью, яндекс.кью, yandex q", "yandex q"),
    ("Яндекс Эфир", "Yandex Efir", 0.003, "эфир, яндекс эфир", "efir, yandex efir"),
    ("Яндекс Касса", "Yandex Kassa", 0.003, "касса, яндекс касса", "yandex kassa, kassa"),
    ("Шедеврум", "Shedevrum", 0.003, "шедеврум яндекса, нейросеть шедеврум", "yandex shedevrum"),
    ("Яндекс Лицей", "Yandex Lyceum", 0.002, "лицей, яндекс лицей", "yandex lyceum, lyceum"),
    ("Яндекс Телефон", "Yandex Phone", 0.002, "яндекс телефон", "yandex phone"),
    ("Яндекс Модуль", "Yandex Module", 0.002, "яндекс модуль", "yandex module"),
    ("Яндекс Дом", "Yandex Home", 0.002, "яндекс дом, умный дом яндекса, яндекс умный дом", "yandex home, yandex smart home"),
    ("Яндекс Диалоги", "Yandex Dialogs", 0.002, "диалоги, яндекс диалоги", "yandex dialogs"),
    ("Яндекс Сплит", "Yandex Split", 0.002, "сплит, яндекс сплит", "yandex split"),
    ("Яндекс Календарь", "Yandex Calendar", 0.002, "яндекс календарь", "yandex calendar"),
    ("Яндекс Трекер", "Yandex Tracker", 0.002, "трекер, яндекс трекер", "yandex tracker"),
    ("Нейро", "Neuro", 0.002, "яндекс нейро, нейро яндекса", "yandex neuro"),
    ("Яндекс Народ", "Yandex Narod", 0.002, "народ ру, narod.ru, народ, яндекс.народ", "narod, narod ru"),
    ("Элементы Яндекса", "Yandex Elements", 0.002, "яндекс элементы, яндекс.элементы, элементы", "yandex elements"),
    ("Яндекс Блоги", "Yandex Blogs", 0.0015, "блоги яндекса, яндекс блоги", "yandex blogs"),
    ("Яндекс Автобусы", "Yandex Buses", 0.0015, "яндекс автобусы", "yandex buses"),
    ("YaLM", "YaLM", 0.0015, "ялм, yalm 100b", "yalm 100b"),
    ("Яндекс Бар", "Yandex Bar", 0.0012, "яндекс.бар, яндекс бар", "yandex bar"),
    ("YDB", "YDB", 0.0012, "яндекс ydb, yandex database, ydb яндекса", "yandex database"),
    ("MatrixNet", "MatrixNet", 0.0012, "матрикснет, matrix net", "matrix net"),
    ("CatBoost", "CatBoost", 0.002, "кэтбуст, катбуст, кэтбуст, cat boost, catboost яндекса, кет буст", "cat boost"),
]
R6 = "\n".join(ya(*y) for y in _YA)
ROWS6 = [
    ("google", "это не сервис Яндекса", "not a Yandex service"),
    ("mail.ru", "это не сервис Яндекса", "not a Yandex service"),
    ("вк", "это не сервис Яндекса", "vk", "not a Yandex service"),
    ("сервис", "нужно назвать конкретный сервис", "service", "name a specific service"),
    ("поисковик", "нужно назвать конкретный сервис", "search engine", "name a specific service"),
]

# ---------------- i11r7 IT term that is also a food or drink ----------------
# Golden: en.wikipedia.org/wiki/Cucumber_(software) (read 2026-12-31): "Gherkin is the language that Cucumber uses
# to define test cases." and it is "designed to be non-technical and human readable". The article does not explain
# the name origin; the golden explanation does not claim one.
R7 = """
Cookie | куки, печенье, cookies, кукис, http cookie | 0.20 | Cookie | cookies, http cookie
Java | джава, ява, кофе java, кофе ява | 0.18 | Java |
Raspberry Pi | малина, raspberry, распберри пай, распберри, raspberry pi, малинка | 0.05 | Raspberry Pi | raspberry, raspberry pi
Apple | эппл, яблоко, эпл | 0.04 | Apple |
BlackBerry | блэкберри, ежевика, black berry, blackberry phone | 0.03 | BlackBerry | black berry
Spam | спам | 0.02 | Spam |
Wine | вайн, вино | 0.02 | Wine |
Spaghetti code | спагетти код, спагетти-код, спагетти, spaghetti | 0.015 | Spaghetti code | spaghetti, spaghetti-code
Pickle | пикл, пикль, маринад | 0.015 | Pickle |
Homebrew | хомбрю, brew, брю | 0.01 | Homebrew | brew
Hamburger menu | гамбургер меню, гамбургер, бургер меню, hamburger | 0.01 | Hamburger menu | hamburger
Kebab case | кебаб кейс, kebab-case, kebab, кебаб | 0.008 | Kebab case | kebab-case, kebab
Date | дата, дэйт | 0.01 | Date |
Port | порт, портвейн | 0.008 | Port |
Mocha | мокка, моча, mocha js | 0.008 | Mocha | mocha js, mochajs
Cocoa | какао | 0.006 | Cocoa |
Android Pie | pie, пай, android 9 | 0.005 | Android Pie | pie, android 9
Pie chart | пирог, круговая диаграмма, пай чарт, pie graph | 0.008 | Pie chart | pie graph
Donut | пончик, донат, donut chart, пончиковая диаграмма, android donut | 0.008 | Donut | donut chart, android donut, doughnut
Breadcrumbs | хлебные крошки, breadcrumb, хлебная крошка | 0.01 | Breadcrumbs | breadcrumb
KitKat | киткат, кит кат, kit kat, android kitkat | 0.01 | KitKat | kit kat, android kitkat
Oreo | орео, android oreo | 0.008 | Oreo | android oreo
Cupcake | капкейк, android cupcake | 0.008 | Cupcake | android cupcake
Eclair | эклер, android eclair, éclair | 0.005 | Eclair | android eclair
Froyo | фройо, frozen yogurt, android froyo | 0.005 | Froyo | frozen yogurt, android froyo
Gingerbread | пряник, имбирный пряник, android gingerbread | 0.006 | Gingerbread | android gingerbread
Honeycomb | соты, android honeycomb | 0.004 | Honeycomb | android honeycomb
Ice Cream Sandwich | айс крим сэндвич, мороженое сэндвич, android ice cream sandwich, ics | 0.008 | Ice Cream Sandwich | android ice cream sandwich, ics
Jelly Bean | желейный боб, джелли бин, android jelly bean | 0.008 | Jelly Bean | android jelly bean
Lollipop | леденец, лоллипоп, android lollipop | 0.008 | Lollipop | android lollipop
Marshmallow | зефир, маршмеллоу, android marshmallow | 0.008 | Marshmallow | android marshmallow
Nougat | нуга, android nougat | 0.005 | Nougat | android nougat
Tiramisu | тирамису, android tiramisu | 0.004 | Tiramisu | android tiramisu
Snow Cone | сноу кон, android snow cone | 0.0015 | Snow Cone | android snow cone
Upside Down Cake | upside down cake android | 0.0012 | Upside Down Cake | android upside down cake
Vanilla Ice Cream | ванильное мороженое, android vanilla ice cream | 0.0012 | Vanilla Ice Cream | android vanilla ice cream
Red Velvet Cake | красный бархат, android red velvet cake | 0.0012 | Red Velvet Cake | android red velvet cake
Mint | минт, мята, linux mint, мята linux | 0.008 | Mint | linux mint
Cinnamon | синамон, корица | 0.004 | Cinnamon |
MATE | мате, mate desktop | 0.003 | MATE | mate desktop
Beautiful Soup | суп, красивый суп, bs4, beautifulsoup, бьютифул суп | 0.006 | Beautiful Soup | bs4, beautifulsoup
Cucumber | огурец, кьюкамбер, каркумбер | 0.006 | Cucumber |
Honeypot | ханипот, медовый горшок, приманка | 0.006 | Honeypot | honey pot
Squid | сквид, кальмар | 0.004 | Squid | squid proxy
Chai | чай, chai js, chaijs | 0.003 | Chai | chai js, chaijs
Jasmine | жасмин, jasmine js | 0.004 | Jasmine | jasmine js
Espresso | эспрессо, android espresso | 0.003 | Espresso | android espresso
Latte | латте | 0.0015 | Latte |
Cappuccino | капучино | 0.0012 | Cappuccino |
Sage | шалфей, сейдж, sagemath | 0.003 | Sage | sagemath
Ginger | имбирь, джинджер | 0.002 | Ginger |
Sprite | спрайт | 0.006 | Sprite |
Gin | джин, gin framework | 0.006 | Gin | gin framework
Rum | ром, real user monitoring | 0.001 | Rum | real user monitoring
Salt | соль, saltstack, солт | 0.004 | Salt | saltstack
Toast | тост, toast notification | 0.006 | Toast | toast notification
Chocolatey | шоколадный, чоколатей, choco | 0.004 | Chocolatey | choco
CakePHP | cake php, кейкпхп, торт | 0.004 | CakePHP | cake php, cake
Banana Pi | банан пай, banana pi | 0.004 | Banana Pi |
Orange Pi | оранж пай, orange pi | 0.004 | Orange Pi |
Orange | апельсин, оранж | 0.004 | Orange |
Cherry | вишня, черри | 0.003 | Cherry |
Fig | инжир, фиг | 0.002 | Fig |
Raspbian | распбиан, распбиан os | 0.003 | Raspbian |
Tab | таб, tab drink | 0.0015 | Tab |
Pizza box | пицца бокс, форм-фактор пицца бокс, pizza box case | 0.0015 | Pizza box | pizza box case
Gherkin | гэркин, гуркин, огурчик, gherkin language | 0.0008 | Gherkin | gherkin language
"""
ROWS7 = [
    ("python", "питон это змея, а не еда или напиток", "a snake, not a food or drink"),
    ("rust", "ржавчина не еда и не напиток", "rust is not a food or a drink"),
    ("кофе", "нужен IT-термин, который совпадает с едой или напитком", "coffee", "an IT term that matches a food or drink is needed"),
    ("еда", "нужен конкретный IT-термин", "food", "a specific IT term is needed"),
]

rare = [
    P("i11r1", "Назовите сочетание клавиш", "В любой ОС или программе, как Ctrl+C",
      "Name a keyboard shortcut", "Any OS or program, like Ctrl+C",
      ["сочетание", "сочетание клавиш", "горячие клавиши", "хоткей", "комбинация клавиш"], ["shortcut", "keyboard shortcut", "hotkey", "key combination", "the", "a"], R1, ROWS1,
      "Засчитывать сочетания клавиш любой ОС или программы (Windows, macOS, Linux, браузер, терминал, редактор). Порядок и регистр не важны: Ctrl+C, Control+C и «ctrl c» один ответ; на русской раскладке «ctrl с» тоже. Сочетания с разными ОС-клавишами (Ctrl+C и Cmd+C) считаются разными. Одиночную клавишу с названием действия засчитывать только если это функциональная клавиша или Print Screen. Команды (:wq), коды (Konami) и одну клавишу вроде Ctrl не засчитывать.",
      "Count keyboard shortcuts of any OS or program (Windows, macOS, Linux, browser, terminal, editor). Order and case do not matter: Ctrl+C, Control+C and \"ctrl c\" are one answer; on a Russian layout \"ctrl с\" counts too. Shortcuts with different OS keys (Ctrl+C and Cmd+C) are different. A single key counts only if it is a function key or Print Screen. Commands (:wq), codes (Konami) and a lone key like Ctrl do not count.",
      ("Alt+SysRq+REISUB", "в Linux это способ аккуратно перезагрузить зависший компьютер: буквы R E I S U B включают по очереди режим клавиатуры, SIGTERM, SIGKILL, синхронизацию дисков, перемонтирование только для чтения и перезагрузку",
       "on Linux this is a way to safely reboot a frozen computer: the letters R E I S U B in turn restore the keyboard, send SIGTERM and SIGKILL, sync the disks, remount them read-only and reboot")),
    P("i11r2", "Назовите суперкомпьютер", "Конкретная машина, любой эпохи, как Deep Blue",
      "Name a supercomputer", "A specific machine, any era, like Deep Blue",
      ["суперкомпьютер", "компьютер", "машина"], ["supercomputer", "computer", "machine", "the", "a"], R2, ROWS2,
      "Засчитывать конкретные суперкомпьютеры и специализированные машины любой эпохи и страны: из рейтинга TOP500 (Fugaku, Frontier, Summit), исторические (Cray-1, CDC 6600, БЭСМ-6), российские (Ломоносов, Червоненкис, Кристофари), а также Deep Blue и Watson как известные машины IBM. Название машины с производителем (IBM Summit) считается тем же ответом. Компании (Cray, IBM), проекты распределённых вычислений, ранние не-суперкомпьютеры вроде ENIAC и вымышленные машины не засчитывать.",
      "Count specific supercomputers and purpose-built machines of any era and country: from the TOP500 list (Fugaku, Frontier, Summit), historic ones (Cray-1, CDC 6600, BESM-6), Russian ones (Lomonosov, Chervonenkis, Christofari), plus Deep Blue and Watson as famous IBM machines. A machine name with its maker (IBM Summit) is the same answer. Companies (Cray, IBM), distributed computing projects, early non-supercomputers like ENIAC and fictional machines do not count.",
      ("Roadrunner", "машина Los Alamos и IBM первой в мире преодолела рубеж в один петафлопс: 25 мая 2008 года она показала 1,026 петафлопса в тесте LINPACK, работая на 12 960 процессорах PowerXCell 8i и 6 480 двухъядерных AMD Opteron",
       "this Los Alamos and IBM machine was the first in the world to pass one petaflop: on 25 May 2008 it reached 1.026 petaflops in LINPACK, running on 12,960 PowerXCell 8i processors and 6,480 dual-core AMD Opteron processors")),
    P("i11r3", "Назовите метрику качества моделей машинного обучения", "Как accuracy (доля правильных ответов)",
      "Name a metric for evaluating machine learning models", "Like accuracy",
      ["метрика", "метрика качества", "оценка"], ["metric", "evaluation metric", "score", "the", "a"], R3, ROWS3,
      "Засчитывать числовые метрики оценки моделей машинного обучения: классификации (accuracy, precision, recall, F1, ROC AUC), регрессии (MSE, MAE, R-squared), ранжирования (NDCG, MRR), кластеризации (silhouette), текста (BLEU, ROUGE, perplexity) и изображений (IoU, FID). Одна метрика под несколькими названиями (recall и sensitivity, F1 и F-мера) считается одним ответом. Функции потерь как общее понятие, матрицу ошибок и кривые (ROC curve) не засчитывать.",
      "Count numeric metrics for evaluating machine learning models: classification (accuracy, precision, recall, F1, ROC AUC), regression (MSE, MAE, R-squared), ranking (NDCG, MRR), clustering (silhouette), text (BLEU, ROUGE, perplexity) and images (IoU, FID). One metric under several names (recall and sensitivity, F1 and F-measure) is one answer. Loss functions as a general idea, the confusion matrix and curves (ROC curve) do not count.",
      ("Brier score", "метрику предложил Гленн Брайер в 1950 году в статье «Verification of Forecasts Expressed in Terms of Probability»",
       "the metric was proposed by Glenn W. Brier in 1950 in the paper \"Verification of Forecasts Expressed in Terms of Probability\"")),
    P("i11r4", "Назовите пакет для R", "Всё, что есть в CRAN или Bioconductor, как ggplot2",
      "Name an R package", "Anything on CRAN or Bioconductor, like ggplot2",
      ["пакет", "пакет для r", "библиотека"], ["package", "r package", "library", "the", "a"], R4, ROWS4,
      "Засчитывать настоящие пакеты для R из CRAN или Bioconductor (ggplot2, dplyr, data.table, shiny, DESeq2). Пакет без пробелов и точек в названии и с ними (data.table и datatable) считается одним ответом. Библиотеки Python, среду RStudio, базовое ядро R и общие слова («пакет») не засчитывать. Выдуманные названия не засчитывать.",
      "Count real R packages from CRAN or Bioconductor (ggplot2, dplyr, data.table, shiny, DESeq2). A package name with or without dots and spaces (data.table and datatable) is one answer. Python libraries, the RStudio IDE, base R and general words (package) do not count. Invented names do not count.",
      ("knitr", "пакет для генерации динамических отчётов в R: его автор Yihui Xie, первый выпуск вышел 17 января 2012 года, а идея выросла из Sweave",
       "an R package for dynamic report generation: written by Yihui Xie, first released on 17 January 2012, and inspired by Sweave")),
    P("i11r5", "Назовите встроенную функцию Python", "Работает без import, как len()",
      "Name a built-in Python function", "Works without import, like len()",
      ["функция", "встроенная функция", "builtin"], ["function", "built-in function", "builtin", "the", "a"], R5, ROWS5,
      "Засчитывать встроенные функции и типы-конструкторы Python 3, которые работают без import (print, len, range, int, str, list, dict, open, sorted, enumerate, zip). Запись со скобками и без скобок (len() и len) считается одним ответом. Ключевые слова (import, def, lambda), методы объектов (append) и функции из модулей (math.sqrt, os.path) не засчитывать.",
      "Count built-in Python 3 functions and constructor types that work without import (print, len, range, int, str, list, dict, open, sorted, enumerate, zip). With or without brackets (len() and len) is one answer. Keywords (import, def, lambda), object methods (append) and module functions (math.sqrt, os.path) do not count.",
      ("callable", "функция проверяет, можно ли вызвать объект; в Python 3.0 её убрали, а в Python 3.2 вернули",
       "the function checks whether an object can be called; it was removed in Python 3.0 and brought back in Python 3.2")),
    P("i11r6", "Назовите продукт или сервис Яндекса", "Нынешний или закрытый, как Яндекс Карты",
      "Name a Yandex product or service", "Current or closed, like Yandex Maps",
      ["сервис", "продукт", "яндекс"], ["service", "product", "yandex", "the", "a"], R6, ROWS6,
      "Засчитывать продукты, сервисы и технологии Яндекса, нынешние и закрытые: Яндекс Карты, Такси, Музыка, Алиса, Кинопоиск, Дзен, а также открытые разработки (CatBoost, ClickHouse). Запись с точкой и без (Яндекс.Карты и Яндекс Карты) и с пропущенным словом «Яндекс» (Карты) считается одним ответом. Просто «Яндекс» засчитывается как поиск. Чужие сервисы и общие слова не засчитывать.",
      "Count Yandex products, services and technologies, current and closed: Yandex Maps, Taxi, Music, Alice, Kinopoisk, Zen, plus open-source work (CatBoost, ClickHouse). With or without a dot (Yandex.Maps and Yandex Maps) and with the word Yandex dropped (Maps) is one answer. Plain Yandex counts as search. Other companies' services and general words do not count.",
      ("CatBoost", "библиотеку градиентного бустинга Яндекс выложил в открытый доступ в июле 2017 года; её используют в поиске, Дзене и прогнозе погоды",
       "Yandex open-sourced this gradient boosting library in July 2017; it is used in search, Zen and weather forecasts")),
    P("i11r7", "Назовите IT-термин, который ещё и еда или напиток", "Как cookie или Java; названия продуктов тоже",
      "Name an IT term that is also a food or drink", "Like cookie or Java; product names count",
      ["термин", "it термин", "еда", "напиток"], ["term", "it term", "food", "drink", "the", "a"], R7, ROWS7,
      "Засчитывать IT-термины, названия языков, ОС, библиотек, продуктов и версий, которые совпадают с названием еды или напитка (cookie, Java, Pickle, Spam, Wine, Raspberry Pi, десертные названия Android). Название должно быть IT-термином, а еда или напиток обозначается тем же словом или буквально содержится в названии. Python, Rust и другие слова, которые не еда и не напиток, не засчитывать.",
      "Count IT terms, names of languages, OSes, libraries, products and releases that match the name of a food or drink (cookie, Java, Pickle, Spam, Wine, Raspberry Pi, Android dessert names). The name must be an IT term, and the food or drink is the same word or literally part of the name. Python, Rust and other words that are not a food or drink do not count.",
      ("Gherkin", "так называется язык описания тестовых сценариев, который использует Cucumber: он задуман нетехническим и понятным человеку",
       "this is the language Cucumber uses to define test cases, designed to be non-technical and human readable")),
]

write_day(11, rare, OUT, EN_OUT, "gen_it_day11.py")
