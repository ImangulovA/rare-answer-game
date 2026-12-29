# Build spec: purgatory test of «Кто хочет стать криллионером?»

Date: 2026-12-20. Decisions: `docs/PURGATORY_PLAN.md` § 4. Game rules: `docs/DESIGN.md` (sections cited below). This file fixes the interfaces between three parallel workstreams: content (C), judge Worker (J), front end (F). Any workstream that needs to change an interface writes the change here and says so in its report.

Scope of the test: ONE day (day 1), Russian only, two modes ("rare" 7 prompts, "common" 7 prompts), no accounts, no results table, no live frequencies (`GET /freq` is out of scope; shares come from the list and the judge only). All attempts are logged.

Game id: `krillioner` (never changes after launch: it namespaces localStorage and D1 rows).

## 1. Day file (C writes, F and J read)

Path in the site repo: `public/games/krillioner/day1.json` (source of truth in Drive: `rare-answer-game/content/days/day1.json`; F copies it into the site repo).

```json
{
  "day": 1,
  "rare":   [ Prompt x 7 ],
  "common": [ Prompt x 7 ]
}
```

Prompt:
```json
{
  "id": "d1r1",                       // d<day><r|c><n>, unique forever
  "text": "Назовите страну без выхода к морю",
  "note": "Каспий считаем озером",     // optional, small line under the prompt, "" if none
  "strip": ["страна"],                 // service words removed during normalisation (DESIGN § 5.1 step 1)
  "answers": [
    { "c": "Казахстан", "a": ["казахстана", "рк"], "s": 0.12 }
  ],
  "reject": ["каспий"],                // frequent wrong answers, never sent to the judge
  "golden": { "c": "Лесото", "why": "со всех сторон окружена одной страной, ЮАР" },   // rare mode only; null in common
  "judgeHint": "",                     // optional extra line for the judge prompt (e.g. both meanings of «заточить»)
  "rejectWhy": { "косово": "спорная территория" }   // optional text shown under «Не засчитано» for some reject entries; {} if none
}
```
Rules: `c` = canonical display form; `a` = aliases (lower case, may be empty); `s` = estimated share of players giving this answer, 0..1, sum per prompt <= 0.95; every rare prompt has at least one answer in each step band 1-3, 4-8, 9-12, 13-15 (DESIGN § 6 step 3); common prompts: leader share <= 0.40 is a target, not a gate (DESIGN § 3.6, C5 stays per Amal). The golden answer must also be in `answers`. Aliases of two different answers of one prompt never coincide.

## 2. Scoring (F implements as pure functions with tests)

- Rare mode: step from share by DESIGN § 3.2 table (lower bounds inclusive), money ladder 100..1 000 000. Answer accepted by the judge but not in the list: share capped at 0.025 (step >= 7).
- Common mode: DESIGN § 3.6: start 7 000 000; step from `r = share / leader share`; loss = ladder[15 - step]; leader loses 0; judge-accepted answer not in list = step 1 (loss 500 000); wrong/timeout = loss 1 000 000.
- Judge failure = provisional step 1 (100 ₽ in rare; in common treat as step 1 too, loss 500 000; mark source "fallback").
- Titles: DESIGN § 3.4 (rare) and § 3.6 (common).

## 3. Client-side matching (F)

DESIGN § 5.1 steps 1-3 and 5 as written (normalisation, exact/alias, exact `reject`, one-ending stem cut). Step 4 (fuzzy) CHANGED 2026-12-20 by Amal: autocorrect, the Wonderhop way (no question to the player):
1. Candidates = canonicals and aliases of the prompt's answers, plus `reject` entries. Tolerance by typed length after normalisation: up to 4 letters 0, 5..8 letters 1, from 9 letters 2.
2. Nearest candidate within tolerance is a `reject` entry, or ties with one: «Не засчитано» (+ `rejectWhy` text if present).
3. Exactly one list answer within tolerance: accepted silently as that answer, source `fuzzy`.
4. Two or more list answers within tolerance, or none: goes to the judge.
5. Wherever an answer is accepted (alias, fuzzy, stem, judge), the answer row and the reveal show the canonical form (`c` of the list answer, or the judge's `canonical`), never the raw text. Raw text goes only to the /answer log. A muted «Вы ввели: ...» line under the reveal is allowed.
The judge sees the list (DESIGN § 5.3) and returns a list answer's `c` verbatim for synonyms («игрушки для ёлки» -> «Игрушки»); the Worker then takes that answer's share.

## 4. Judge Worker API (J implements, F calls)

Worker name `krillioner-judge`, D1 database `krillioner`. Base URL: `https://krillioner-judge.ru-catfishing.workers.dev` (constant `JUDGE_API` in F). CORS: allow `https://imangulov.uk`, `https://imangulov-games.ru-catfishing.workers.dev`, `http://localhost:*`.

The Worker knows the prompts: it bundles a copy of `content/days/day1.json` (import at build time). It never accepts prompt text from the client.

`POST /judge` body `{ "promptId": "d1r1", "answer": "<normalised>", "clientId": "<uuid>" }`
-> `{ "valid": bool, "canonical": string, "share": number, "source": "cache" | "llm" | "fallback" }`
- Order: validate input (DESIGN § 5.7 length/charset) -> D1 `judge_cache` -> primary `qwen/qwen3.7-flash`, 4 s -> fallback `qwen/qwen3.8-flash`, 4 s -> `{valid:true, canonical: answer, share: 0.5, source:"fallback"}` (client maps fallback to step 1).
- Call details: DESIGN § 5.2 (reasoning effort none, temperature 0, max_tokens 120, json_object), prompt § 5.3 (+ `judgeHint` line if non-empty), schema check § 5.4. If the canonical matches a list answer of that prompt (after the same normalisation), return that answer's `c` and `s` with source "cache"/"llm" as it came.
- Quotas: § 5.7 (60/day per clientId, 120/day per hashed IP, 5 000 LLM calls/day global); over quota = fallback.
- Cache positive and negative verdicts.

`POST /answer` body `{ clientId, promptId, mode, raw, norm, verdict, source, canonical, step, ms }`, sent as `text/plain` beacon -> 204. Writes `answer_log` (DESIGN § 5.6). `verdict` in `accepted | wrong | reject | length | timeout`.

`GET /health` -> `{ ok: true }`.

Secrets: `OPENROUTER_KEY` (prod key; the main session sets it, J never reads key files). Model ids are constants in code.

## 5. Front end (F)

Repo `ImangulovA/imangulov-games`, work in a fresh clone, branch `krillioner`, local commits only, no push, no deploy.
- Route `/purgatory/krillioner` (noindex like `/purgatory`), add a card to the purgatory hub (`src/lib/hub/purgatory.ts` currently only knows static pages: extend it with an optional route path).
- Pure rules in `src/lib/games/krillioner.ts` + tests in `src/test/`; component under `src/components/games/krillioner/`; follow AGENTS.md (lint rules, tokens only, no talking copy, accessibility, container-query scaling).
- Screens: DESIGN § 2 (start, prompt with 30 s timer paused during judging, unlimited attempts, reveal 2.5 s with golden answer line «А миллион давал ответ ...» in rare mode, finish table). Mode picker on the start screen: «Самый редкий» / «Самый частый»; each mode is played once per browser, state in localStorage `krillioner_day1_<mode>` incl. absolute `deadlineAt` (DESIGN § 5.8 item 3).
- Scene: DESIGN § 4, simplified for the test: stage colour band (blue studio -> ever brighter) and a chair shape drawn in SVG/CSS that moves by prompt number; no external pictures.
- Hint (rare mode only, once per day): show the 3 most common answers of the current prompt (DESIGN § 9 item 7).
- Share: text per `docs/PURGATORY_PLAN.md` § 2.1 and picture per § 2.2 through `src/lib/share-image/` (new hero kind). Both modes' text in one message if both played.
- Logging: `POST /answer` on every attempt.
