# IT Edition: how to build a day file (spec for generators)

Game: «Who Wants to Be a Krillioner? IT Edition» on imangulov.uk (route /krillioner-it). Same rules as the main
Krillioner (DESIGN.md § 2-3): the player names an answer to a prompt; the RARER a valid answer, the more money.
IT Edition has ONLY the rare mode, 7 prompts a day. Day 0 = 2026-12-31, day N = 2026-12-31 + N days.
Questions are written in English; the Russian site shows the Russian translation. Answers in Russian AND English count
on both sites.

## Inputs
- Questions: `content/it/candidates_days0-6.json` (later: other `content/it/candidates_*.json`). Fields: day, id
  (`i<day>r<n>`; an id ending in `x` = spare, SKIP it), text (EN), text_ru, note (EN), note_ru, cat.
- Model to copy: `scripts/gen_day12.py` (main game generator: answer block format, `prompt()`, `en_block()`, share
  rescale, golden). Read it fully first.
- `scripts/add_en.py` merges the English layer; `scripts/verify_day.py` validates the main game's files.

## Outputs, per day N
1. `scripts/it/gen_it_day<N>.py` -> writes `content/it/days/day<N>.json` and `content/it/en/day<N>_en.txt`.
2. Run `python scripts/add_en.py content/it/days/day<N>.json content/it/en/day<N>_en.txt`.
3. Run `python scripts/it/verify_it_day.py content/it/days/day<N>.json` -> must print `0 error(s)`.
   If `scripts/it/verify_it_day.py` does not exist yet, create it as a copy of `scripts/verify_day.py` with ONLY these
   changes: id pattern `i<day>r<n>` (not `d...`), the `common` list must be EMPTY (rare: exactly 7), `day >= 0`
   allowed. Another worker may create it at the same time: if it exists, use it, do not rewrite it.
Run everything from the project folder `G:/My Drive/personal_projects/rare-answer-game` (quote the path: it has a space).
Do not touch any other file. Never delete files.

## Day file shape (same as main days, `common` empty)
`{"day": N, "rare": [7 prompts], "common": []}`; prompt keys exactly as gen_day12.py makes them:
id, text, note, strip, answers, reject, golden, judgeHint, rejectWhy (+ `en` after add_en.py).
- `text` = text_ru, `note` = note_ru (Russian is the base layer, like the main game); the EN layer (`text:` / `note:`
  in the _en.txt) = the English text and note from the candidates file, word for word.
- Keep the 7 prompts in the candidates' order, ids i<N>r1..i<N>r7.

## Answer lists
- 60-120 answers per prompt, covering what IT people would really type, with a long realistic tail of rare but valid
  answers (the rare tail is the fun of the game).
- Canonical `c` (Russian display): the form a Russian IT person would write. For names that are the same in both
  languages, keep the original Latin spelling (Python, pandas, PostgreSQL, ReLU, MNIST). For things with an
  established Russian name, use it (Сортировка пузырьком; en: Bubble sort; «Космическая одиссея» HAL 9000 stays HAL 9000).
- English display `En` column: the English form. Aliases: lower case, both languages, common misspellings and
  Cyrillic transliterations (питон, пандас, постгрес), short forms (postgres, k8s, js), with/without spaces/dots/hyphens.
  People: surname alone must match (alias), full name as canonical («Алан Кей» | кей, alan kay ...).
- Shares `s`: estimated share of players giving that answer. Players: IT-literate, mixed Russian and English speakers
  (programmers, data people, students, tech-curious friends). Leader about 0.15-0.3. Rare tail down to 0.0003.
  verify needs at least one answer in each step band (step = clamp(floor(-5*log10(s)),1,15)): 1-3 (s > 0.158),
  4-8, 9-12, 13-15 (s <= 0.0025). Sum <= 0.93 (the script rescales).
- Golden: one rare answer per prompt (step 13-15) with a short surprising TRUE fact, `why` in Russian (golden.why) and
  English (en golden). Check the fact on Wikipedia (WebFetch/WebSearch) and put the URL + the quoted sentence in a
  comment above the block, like gen_day12.py does. No fact you could not check.
- judgeHint (RU) and `hint` (EN): what counts and what does not, borderline cases decided, and always the sentence
  «Названия по-русски и по-английски засчитываются одинаково.» / "Russian and English names count the same."
- reject + rejectWhy (RU) and EN reject + why: obvious wrong guesses players will type (e.g. for "Python library":
  "python", "pip", "anaconda"? decide and explain). Short reasons, no other answer named in a reason.
- strip: service words to cut ("язык", "language", "библиотека", "library", "the", ...).

## Text rules (owner's)
- No em-dashes (—) in any player-facing text: use a colon, a comma or `--` style rewrites.
- "в Украине", never "на Украине" (any text).
- Facts must be real; no invented products, people or benchmarks in answer lists. When unsure an answer exists, leave it out.
- Company worth > $1 trillion: only companies with a reliable source; note in a comment the source and the date.

## Report back (short)
Per day: prompt id, answers count, leader + share, golden + step, verify result. Anything you could not verify.

## Lessons from days 7-13 (2026-12-31)
- Never put "a" (or any word that is itself a list answer) into `strip`: day 9 had "a" in strip, which made the HTML tag `a` unreachable.
- One-letter list answers (C, R, U, a, p) work since imangulov-games bdd60c2: the exact list match runs before the length check. Still give each one a longer alias (e.g. "язык C", "си").
- Base each day on an existing generator (`scripts/it/gen_it_day10.py` is a clean model); keep your own helper files under `scripts/it/`, no scratch files anywhere else.
