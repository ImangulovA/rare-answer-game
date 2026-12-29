# Judge eval 2026-12-22: prompt framing and models

Trigger: d2r7 «велосипед» refused by qwen3.8-flash («У велосипеда нет крыльев»), fixed by list + hint the same day.

## Data
- Items: every RU verdict in D1 `judge_cache` with judge_v=9 (121 rows, live 2026-12-20..22) + 19 extra items (bicycle, lacrosse, curling, Sacramento...; those already in a list skipped).
- Gold labels: Claude's judgment, not Amal's. Disputed items not scored (film titles with the word, Илья Муромец as superhero, etymology of тайфун/панцу...). Scored: 67 should-accept, 36 should-reject.
- Label fixes found on the way: «бегущий по лезвию» was accepted live as «Бегущий по лезвию 2049» (not a $1B film) -> should be rejected.
- Scripts: `~/.cache/krillioner-judge/eval/models_eval.ts`, `eval/prompt_eval.ts` (run with vite-node, dev key); raw output in the session scratchpad (prompt_out_*.json, eval_out_*.json), not kept.

## Prompts
- A: live `buildSystemPrompt` (judge_v 9): JSON starts with `valid`, reason written after the verdict.
- B: steps written into the JSON before the verdict: `meaning` (what it is, or «не знаю»), `claim` (prompt turned into a sentence about the answer: «У велосипеда есть крылья»), `can_say` (true in at least one common sense: literal, figurative, technical, everyday; facts with numbers strict; unknown but plausible -> yes), then `valid`. Code: `buildB` in `eval/prompt_eval.ts`.

## Results (wrong rejects / wrong accepts, of 67 / 36)
| model | A | B | median ms A / B |
|---|---|---|---|
| qwen/qwen3.8-flash (live primary) | 7 / 3 | 5 / 6 | 1838 / 2430 |
| qwen/qwen3.7-flash | 15 / 3 | 11 / 5 | 1039 / 1452 |
| deepseek/deepseek-v4.1-flash | 9 / 2 | 8 / 3 | 538 / 726 |
| anthropic/claude-haiku-5.5 | 11 / 5 | 9 / 1 | 689 / 934 |

Second opinion on a refusal (prompt B, accept if either model accepts):
| chain | wrong rejects / wrong accepts |
|---|---|
| qwen3.8-flash -> claude-haiku-5.5 | 3 / 6 |
| deepseek-v4.1-flash -> claude-haiku-5.5 | 5 / 3 |
| qwen3.8-flash -> deepseek-v4.1-flash | 4 / 6 |
| 2 of 3 vote (qwen3.8, haiku, deepseek) | 8 / 3 |

Small sample: a difference of 2-3 items is within noise. qwen3.8-flash A re-run vs its own cached verdicts agreed 108/121 at temperature 0.

## What the remaining errors are
1. Knowledge: model writes «не знаю», then refuses (чукбол, футбол на машинах, форма Коллингвуда, абырвалг). The B rule «unknown but plausible -> yes» is mostly ignored. A prompt cannot add knowledge.
2. Policy borders (Amal's call): film/club titles containing the word (Полосатый рейс, Крылья Советов, Зелёный слоник), folklore hero as superhero (Илья Муромец), antihero (Роршах).
3. Flash-model nonsense in the reason: «Микола начинается на Н», «в слове слёзы нет ё», «танка — японский танк».
B side effect: «бывает X» prompts get a yes-bias on qwen (огурец полосатый, слоник зелёный, диван с крыльями).

## Not tested
- google/gemini-3.8-flash, anthropic/claude-sonnet-5.6: endpoint refuses `reasoning: none` («Reasoning is mandatory»).
- openai/gpt-5.4-mini: new-account limit 20 requests/min.
- Web search for «не знаю» cases (OpenRouter web_search $0.01-0.014 per request, from /api/v1/models pricing).
- Russian models: none on OpenRouter (searched the model list for yandex/gigachat/sber/vikhr/t-pro). GigaChat 2 Max: free 25M tokens for 12 months for individuals (developers.sber.ru individual tariffs); YandexGPT 5.1 Pro about 0.80 ₽ per 1000 tokens (3dnews.ru/1128362). Separate account and API; access from the UK unverified.

## Round 2 (same day): escalation on refusal
Amal 2026-12-22: titles containing the word count (Полосатый рейс, Крылья Советов, Зелёный слоник); Илья Муромец is not a superhero. Both added to prompt B (titles: general rule; Муромец: d1r3 hint in the eval only). Gold updated; also «абырвалг» for d0r5 should be refused (Собачье сердце is a film, not a cartoon), the live judge accepted it.

Escalation models ran only on the 73 items any base model refused, 1 request per 3.3 s (new-account limit: 20 requests/min per model; the first attempt lost 114/134 Gemini and 111/134 Sonnet calls to it, and the very first run failed on «Reasoning is mandatory»).

| chain (prompt B) | wrong rejects / wrong accepts (of 70 / 35) |
|---|---|
| qwen3.8-flash alone | 5 / 3 |
| qwen3.8-flash -> claude-sonnet-5.6 (reasoning low) | 1 / 7 |
| deepseek-v4.1-flash alone | 8 / 4 |
| deepseek-v4.1-flash -> claude-sonnet-5.6 | 2 / 7 |
| qwen3.8-flash -> claude-haiku-5.5 + web | 3 / 3 |
| gemini-3.8-flash (low, with or without web) | unreliable: 28-32 of 73 calls failed (rate limit; «Web search was blocked by the search provider's content policy») |

Sonnet's "wrong accepts" read as defensible on inspection: Алла Пугачёва as composer («сочиняла музыку к песням»), «слоник» green (weevil, film), «человек сталин» -> «Человек стали» (Superman), «рейс» -> Полосатый рейс (a stretch), «дрочат» as a reason to be late (joke). It accepted чукбол, автобол, форма Коллингвуда, велосипед with correct reasons and refused Шрек 2 (~$930M) and Севастополь (Ukraine under international law).

Cost per call, measured on 6 calls (OpenRouter usage.cost): qwen3.8-flash $0.00023, deepseek-v4.1-flash $0.00018, claude-sonnet-5.6 low $0.0049 (1678 prompt + 155 completion tokens). Latency: Sonnet median 1946 ms, p90 3255 ms (on top of the base call).
