"""Replace rare prompt 4 of day 1 («Назовите то, что можно заточить», d1r4) with «Назовите музыкальный инструмент» (same id d1r4).

Amal 2026-12-20: did not like the «заточить» prompt; chose the musical instrument as its replacement.
The day file has manual edits made after scripts/gen_day1.py, so this script patches content/days/day1.json in place
instead of regenerating it. The id stays d1r4 (verify_day.py wants ids 1..7); the judge cache is versioned (JUDGE_V 4),
and answer_log rows of the old prompt are older than 2026-12-20 21:30 UK time.
The English layer is content/en/day1_en.txt section ## d1r4; run scripts/add_en.py afterwards.

Usage (from the project folder):
    python scripts/swap_d1r4_instruments.py content/days/day1.json
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

# Canonical | aliases | share. Shares are estimates (unverified), same method as gen_day1.py: leader <= 0.40,
# every step band filled, sum scaled to <= 0.93 below.
BLOCK = """
Гитара | гитары, акустическая гитара, классическая гитара, шестиструнная гитара, семиструнная гитара | 0.22
Пианино | фортепиано, фортепьяно, фоно, пианина | 0.13
Скрипка | скрипочка | 0.11
Барабан | барабаны, ударные, ударная установка | 0.07
Балалайка | | 0.05
Флейта | | 0.04
Баян | | 0.035
Труба | | 0.03
Саксофон | сакс | 0.03
Арфа | | 0.025
Рояль | | 0.02
Аккордеон | | 0.02
Виолончель | | 0.018
Синтезатор | клавишные, клавиши | 0.015
Гармонь | гармошка, гармонь хромка | 0.015
Бубен | | 0.012
Контрабас | | 0.01
Электрогитара | электрогитары | 0.01
Укулеле | гавайская гитара | 0.01
Губная гармошка | губная гармоника | 0.008
Треугольник | | 0.008
Ксилофон | | 0.008
Орган | | 0.006
Дудка | дудочка | 0.006
Тромбон | | 0.006
Кларнет | | 0.006
Бас-гитара | бас, басгитара | 0.005
Гусли | | 0.005
Ложки | деревянные ложки | 0.004
Литавры | | 0.003
Маракасы | маракас, маракасы | 0.003
Варган | | 0.003
Валторна | | 0.003
Альт | | 0.003
Туба | | 0.003
Гобой | | 0.003
Домра | | 0.003
Фагот | | 0.0025
Тарелки | | 0.0025
Металлофон | | 0.002
Мандолина | | 0.002
Банджо | | 0.002
Кастаньеты | | 0.002
Волынка | | 0.002
Ситар | | 0.0015
Джембе | | 0.0015
Свирель | | 0.0015
Колокольчик | колокольчики | 0.0015
Блокфлейта | | 0.0012
Клавесин | | 0.0012
Флейта Пана | пан флейта, пан-флейта | 0.001
Окарина | | 0.001
Колокол | колокола | 0.001
Терменвокс | термен, терменвокс термена | 0.0008
Гонг | | 0.0008
Диджериду | | 0.0008
Калимба | | 0.0008
Домбра | | 0.0008
Дудук | | 0.0008
Трещотка | трещотки | 0.0008
Ханг | ханг драм, хэнг | 0.0006
Казу | | 0.0005
Мелодика | | 0.0005
Цитра | | 0.0005
Тамбурин | | 0.0005
Жалейка | | 0.0005
Рожок | | 0.0005
Цимбалы | | 0.0005
Вувузела | | 0.0005
Челеста | | 0.0005
Вибрафон | | 0.0004
Маримба | | 0.0004
Корнет | | 0.0004
Кото | | 0.0003
Сямисэн | сямисен | 0.0003
Глюкофон | | 0.0003
Морин хуур | моринхуур | 0.0003
Фисгармония | | 0.0003
Курай | | 0.0003
Комуз | | 0.0003
Зурна | | 0.0003
Саз | | 0.0003
Кобыз | | 0.0002
Флюгельгорн | | 0.0002
"""

PROMPT = {
    "id": "d1r4",
    "text": "Назовите музыкальный инструмент",
    "note": "",
    "strip": [],
    "reject": ["нота", "ноты", "микрофон", "колонка", "усилитель", "метроном", "камертон", "смычок", "медиатор",
               "голос", "пюпитр", "плеер", "магнитофон", "патефон", "граммофон"],
    "golden": {"c": "Терменвокс",
               "why": "один из первых электронных инструментов: Лев Термен придумал его в 1920 году, "
                      "играют на нём, не касаясь руками"},
    "judgeHint": "Засчитывать любой музыкальный инструмент: народный, электронный, ударный, шумовой. "
                 "Не засчитывать голос, ноты, принадлежности (смычок, медиатор, метроном, камертон) "
                 "и звукотехнику (микрофон, колонка, усилитель, плеер, граммофон).",
    "rejectWhy": {
        "микрофон": "это звукотехника, а не инструмент",
        "колонка": "это звукотехника, а не инструмент",
        "усилитель": "это звукотехника, а не инструмент",
        "метроном": "это принадлежность музыканта, а не инструмент",
        "камертон": "это принадлежность музыканта, а не инструмент",
        "смычок": "это принадлежность музыканта, а не инструмент",
        "медиатор": "это принадлежность музыканта, а не инструмент",
        "голос": "голос не считаем инструментом",
    },
}


def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-‐‑–—]", " ", s)
    s = re.sub(r"[«»\"'`.,()\[\]!?:;/]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def answers():
    seen, out = set(), []
    for line in BLOCK.strip().splitlines():
        c, al, s = [p.strip() for p in line.split("|")]
        nc = norm(c)
        if nc in seen:
            raise SystemExit(f"duplicate canonical {c}")
        seen.add(nc)
        mine, keep = {nc}, []
        for a in (x.strip().lower() for x in al.split(",") if x.strip()):
            if norm(a) not in mine:
                mine.add(norm(a))
                keep.append(a)
        out.append({"c": c, "a": keep, "s": float(s)})
    total = sum(a["s"] for a in out)
    if total > 0.93:
        for a in out:
            a["s"] = float(f"{a['s'] * 0.93 / total:.3g}")
    return out


def main(path):
    day = json.load(open(path, encoding="utf-8"))
    index = next(i for i, p in enumerate(day["rare"]) if p["id"] in ("d1r4", "d1r8"))
    keys = ["id", "text", "note", "strip", "answers", "reject", "golden", "judgeHint", "rejectWhy"]
    full = {**PROMPT, "answers": answers()}
    day["rare"][index] = {k: full[k] for k in keys}
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(day, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("replaced rare prompt", index + 1, "with the instruments:", len(day["rare"][index]["answers"]), "answers")


if __name__ == "__main__":
    main(sys.argv[1])
