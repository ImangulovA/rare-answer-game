# Why Kilauea paid £500,000 and Chimborazo a million: how Krillioner priced rarity, and what we changed

*29 December 2026. Sections 1-7: how it worked until 28 December; sections 8-12: what changed on 29 December.*

On 25 December, in the prompt "Name a mountain or a peak", you could type "Kilauea" and get £500,000, or you could type "Chimborazo" and get a million. Kilauea is an active volcano in Hawaii, and its article in the Russian Wikipedia gets about as many views over a year as the article on Chimborazo (median 891 views a month against 1,246.5)[^pv]. Under Kilauea the game wrote "~0.1%", under Chimborazo "under 0.1%". The price differs by a factor of two, and the difference in rarity is invisible to the eye.

Players sent in several stories like this, and all of them are fair: the scale really did behave strangely. Below I go through exactly how it was built, with all the formulas, and show where it rested on a measurement and where on my guess. In the second part (sections 8-12) I describe what we changed.

## In short

1. Every answer in the game has a score $s$: the share of players who would write it. The step and the money depend only on $s$ (and on whether the answer is golden).
2. For answers on the list, $s$ was set in advance: on most days as an "eyeball" estimate by a language model, on one day (21 Dec) as a blend of Wikipedia page views and 240 "recall lists" from three models.
3. For an answer outside the list, $s$ was set by a robot judge choosing one of three rarity labels: 0.2%, 0.13% or 0.05%. That gave £250,000, £500,000 or £1,000,000.
4. The two scales, the list and the judge, knew nothing about each other. All the paradoxes come from that.

## 1. The ladder: share of players, step, pounds

The amounts come from the Russian version of "Who Wants to Be a Millionaire?" of 1999-2005: £100, £200, £300, £500, £1,000, £2,000, £4,000, £8,000, £16,000, £32,000, £64,000, £125,000, £250,000, £500,000, £1,000,000[^wiki-khsm]. The Russian site shows the same numbers in roubles. The British version has the same numbers in pounds[^wiki-uk].

The idea of the ladder: each next step is about $10^{0.2} \approx 1.585$ times rarer than the previous one[^design32]. If an answer is written by a share $s$ of players, its step is

$$k(s) = \operatorname{clamp}\left(\left\lfloor -5 \log_{10} s \right\rfloor,\ 1,\ 15\right).$$

For example, for Angara with $s = 0.0076$: $-5 \log_{10} 0.0076 = -5 \times (-2.119) = 10.6$, step 10, £32,000[^rarity4a].

In the code the formula is written as a table of rounded lower bounds (`RARE_FLOORS`), and the two disagree exactly at the boundaries: a share of exactly $0.001$ gives step 15 by the formula ($-5 \log_{10} 0.001 = 15$) and step 14 by the table. The game uses the table[^front-floors].

| Step $k$ | Pounds | Share by the game's table | Roughly "1 in N" (at the lower bound) | Lower bound by the formula, $10^{-(k+1)/5}$ |
|---|---|---|---|---|
| 1 | £100 | from 40% | 1 in 2.5 | 39.8% |
| 2 | £200 | 25%..40% | 1 in 4 | 25.1% |
| 3 | £300 | 16%..25% | 1 in 6 | 15.8% |
| 4 | £500 | 10%..16% | 1 in 10 | 10.0% |
| 5 | £1,000 | 6.3%..10% | 1 in 16 | 6.31% |
| 6 | £2,000 | 4%..6.3% | 1 in 25 | 3.98% |
| 7 | £4,000 | 2.5%..4% | 1 in 40 | 2.51% |
| 8 | £8,000 | 1.6%..2.5% | 1 in 63 | 1.58% |
| 9 | £16,000 | 1%..1.6% | 1 in 100 | 1.00% |
| 10 | £32,000 | 0.63%..1% | 1 in 159 | 0.631% |
| 11 | £64,000 | 0.4%..0.63% | 1 in 250 | 0.398% |
| 12 | £125,000 | 0.25%..0.4% | 1 in 400 | 0.251% |
| 13 | £250,000 | 0.16%..0.25% | 1 in 625 | 0.158% |
| 14 | £500,000 | 0.1%..0.16% | 1 in 1,000 | 0.100% |
| 15 | £1,000,000 | under 0.1% | rarer than 1 in 1,000 | 0 |

The "1 in N" column is computed as $N = 1 / (\text{lower bound})$, for example for step 14: $1 / 0.001 = 1000$.

**How sensitive the money is to an error in the share.** From step 5 on, the money doubles at every step (the only exception: $125\,000 / 64\,000 = 1.95$), while the share is divided by $1.585$. So in this region

$$\text{pounds} \propto s^{-\alpha},\qquad \alpha = \frac{\log_{10} 2}{0.2} = \frac{0.30103}{0.2} = 1.505.$$

An answer 10 times rarer is worth $2^{5} = 32$ times more (10 times in share = 5 steps). The flip side: an error of a factor of 3 in the estimated share moves an answer by $5 \log_{10} 3 = 2.4$ steps, which changes the payout by about $2^{2.4} \approx 5$ times. With a ladder like this, accuracy on the upper steps decides everything, and that is exactly where it is hardest to measure (section 6.7).

## 2. Where the shares of listed answers came from

Each Rarest-mode prompt stores a list of several dozen answers, each with a share $s$. The assembly rules[^buildspec]: the sum of shares in a prompt is at most 0.95 (the remainder is left for answers that are not on the list), and every prompt must have at least one answer in each band of steps 1-3, 4-8, 9-12, 13-15[^verify]. For days 0-12, Rarest mode has 91 prompts and 5,929 answers; the sum of shares per prompt runs from 0.575 to 0.931, median 0.91[^front-days].

**Days 0 and 2-12: an "eyeball" estimate.** The shares were set by a language model (Claude) that assembled each day following the plan `PLAN_DAYS_3_12.md`; the day generators say so directly: "Shares are eyeball estimates (unverified)"[^gen]. The start screen puts it this way: "There are not many real people in the game yet, so the distribution of guesses is estimated by robot judges. We hope this changes soon!"[^robots]

**Day 1 (21 Dec): a blend of two signals.** For this day I did a separate study[^rarity]. We measured what psychology calls category norms: how often people name an example when given a category ("river", "country")[^rarity1]. The quantity we need is the share of players who will *write* an answer within 30 seconds. Fame only bounds it from above: many people have heard of the Angara, and few think of it first.

Two signals:

- $V$: the median monthly page views of the article on ru.wikipedia over 12 months (the behaviour of live people);
- $\overline{pos}$: the mean position of the answer in 240 "free lists" (3 models × 2 prompt variants × 40 calls, 15 answers each in recall order; if the answer is absent, position 16).

They are normalised and averaged:

$$w = \frac{\log_{10} V - \log_{10} V_{\min}}{\log_{10} V_{\max} - \log_{10} V_{\min}},\qquad l = \frac{16 - \overline{pos}}{15},\qquad F = \frac{w + l}{2},$$

$$\log_{10} s_{\text{raw}} = \log_{10} S_{\text{MIN}} + F\,\bigl(\log_{10} S_{\text{TOP}} - \log_{10} S_{\text{MIN}}\bigr),\qquad S_{\text{MIN}} = 0.0005,$$

and if the sum of $s_{\text{raw}}$ over a prompt exceeds 0.95, all shares are multiplied by $0.95 / \sum s_{\text{raw}}$[^rarity4a].

An example from the pilot, the Angara in the prompt "Name a river of Russia": $w = (3.826 - 2.910) / (4.415 - 2.910) = 0.61$; $l = (16 - 12.28)/15 = 0.25$; $F = (0.61 + 0.25)/2 = 0.43$; $\log_{10} s_{\text{raw}} = -3.301 + 0.43 \times 3.093 = -1.977$, $s_{\text{raw}} = 1.06\%$; multiplier $0.95 / 1.319 = 0.720$; $s = 1.06\% \times 0.720 = 0.76\%$, step 10[^rarity4a].

The same study records the main risk: both signals are indirect, they give the order of answers more reliably than absolute numbers, and language models are noticeably narrower than people in the spread of their answers (Santurkar et al., 2023[^santurkar]). Similar games live with the same problem: in Krillion the rarity of some prompts is computed from a "familiarity database", and for the rest it is "a combination of LLM assistance and a manual pass"[^krillion]; in Wonderhop "each question comes with a list of answers and an estimate of the share of people who give each one"[^wonderhop].

**Live data never got connected.** The design had smoothing of the shares with real answers, $\hat s = (n + k\,p)/(N + k)$ with $k = 200$[^design56], but in the first version this step was ruled out of scope ("`GET /freq` is out of scope")[^buildspec-freq], and until 28 Dec the shares were never updated from player answers.

## 3. An answer outside the list: the judge

If the answer is not on the list (allowing for synonyms and typos), it is rated by the judge: a language model behind a Cloudflare Worker. The fast Qwen model is asked first; if it rejects the answer in Russian, Claude Sonnet looks at it again[^llm]. The judge decides two things: whether the answer fits the prompt, and how rare it is. The verdict is saved in a cache keyed by the pair "prompt, normalised answer"[^cache], so the first rating becomes the price for everyone who later writes the same answer.

**Until the evening of 20 December** the judge named the share itself, but no more than 2.5% (steps 7..15). In the design I wrote down what came of it: "the model put ~1% on everything (Antimoniya and Shaltibarshchay got £4,000..£16,000)"[^design32].

**From 20 December** the judge picks only a rarity label[^commit-54ff]. The text in its instructions:

> rarity for a valid answer outside the list: 3 most people have not heard of it; 2 many know it, but few will name it; 1 widely known. Unsure between 2 and 3: put 3. (Russian original: «rarity для верного ответа вне списка: 3 большинство о нём не слышали; 2 знают многие, но назовут немногие; 1 широко известный. Сомневаешься между 2 и 3: ставь 3.»)[^judge-prompt]

The label is turned into a share by a fixed table[^judge-map]:

| Label | Share $s$ | Step | Pounds | What the player saw |
|---|---|---|---|---|
| 1 "widely known" | 0.002 | 13 ($0.0016 \le 0.002 < 0.0025$) | £250,000 | "~0.2%" |
| 2 "many know it, few will name it" | 0.0013 | 14 ($0.001 \le 0.0013 < 0.0016$) | £500,000 | "~0.1%" |
| 3 "most have not heard of it" | 0.0005 | 15 ($0.0005 < 0.001$) | £1,000,000 | "under 0.1%" |

The caption under the share is built by the function `formatShare`: if the percentage is below 0.1, it writes "under 0.1%", otherwise "~" and one digit after the decimal point[^format]. For label 2 that is $0.0013 \times 100 = 0.13$, which after rounding gives "~0.1%".

The logic was this: the list already holds all the popular answers, so a valid answer outside the list is almost always rare, and it deserves the top three steps[^judge-map]. Two details that matter later:

- the judge sees the names of the listed answers but not their shares[^judge-prompt], so it cannot compare its label with the price of neighbouring answers;
- the player sees the judge's explanation only on a rejection or on "A stretch"[^reason]; why an answer got £500,000 rather than a million, the game did not explain.

If the judge did not answer within the allotted time, the answer was accepted at step 1, £100[^fallback].

**How much this mattered.** From 20 to 28 December the log holds 4,270 accepted Rarest-mode answers, of which 1,314 are outside the list: $1314 / 4270 = 30.8\%$[^log]. The judge set almost a third of the prices. By step: 13 (£250,000) 116 times, 14 (£500,000) 632 times, 15 (a million) 562 times, plus 4 more answers of day 0 under the old rule. Label 2, the "middle" one, came up most often: $632 / 1310 = 48.2\%$ of the answers outside the list.

## 4. The golden answer

Every Rarest-mode prompt has a golden answer: rare but real, with an interesting fact. In the 21 Dec method, a candidate had to be absent from all 240 model lists (by the rule of three its share among the models is then below $3/240 = 1.25\%$ with 95% confidence[^rule3]), have few page views, and land on steps 13..15[^rarity4b].

Until 23 December, the money for a golden answer was computed from its share, like for any other answer. Meanwhile the results screen said "The million went to answer X". Of the 91 golden answers of days 0-12, 41 sat below step 15 ($41/91 = 45\%$), for example Kiribati ($s = 0.006$, step 11, £64,000), Congo (0.004, step 11), Hercule Poirot (0.00346, step 12, £125,000), Chrysler Building (0.002, step 13, £250,000)[^front-days]. The promise and the payout disagreed.

Players noticed, and on the evening of 22 December we fixed it: the golden answer in Rarest mode always wins the million, whatever its share[^commit-613]. The devlog for 23 Dec has a thank-you: "Thanks to Daryana D. and co. for helping us catch some silly mistakes in today's Krillioner! The golden answer now always wins the million."[^devlog]

The fix had a side effect: golden answers with shares up to 0.6% began to pay a million, while out-of-list answers with label 2 stayed at £500,000. That gives two of the four paradoxes below.

## 5. Four paradoxes in numbers

All four pairs were sent by players in private messages on 23-28 December[^feedback]. Dates: day 5 = 25 Dec, day 6 = 26 Dec, day 7 = 27 Dec.

| Prompt | Answer A | How rated | Pounds A, caption | Answer B | How rated | Pounds B, caption |
|---|---|---|---|---|---|---|
| Mountain or peak (25 Dec) | Kilauea | outside the list, label 2, $s = 0.0013$ | £500,000, "~0.1%" | Chimborazo | on the list, $s = 0.0008$, golden | £1,000,000, "under 0.1%" |
| Literary hero (25 Dec) | Ossian | outside the list, label 2, $s = 0.0013$ | £500,000, "~0.1%" | Hercule Poirot | on the list, $s = 0.00346$, golden | £1,000,000, "~0.3%" |
| River of the world, except Russia (26 Dec) | Murray | outside the list, label 2, $s = 0.0013$ | £500,000, "~0.1%" | Congo | on the list, $s = 0.004$, golden | £1,000,000, "~0.4%" |
| Chess player (27 Dec) | Shvedova | outside the list, label 2, $s = 0.0013$ | £500,000, "~0.1%" | the player's own name | outside the list, label 3, $s = 0.0005$ | £1,000,000, "under 0.1%" |

Sources: the judge's verdicts from the cache table (`judge_cache`, judge version 10)[^cache-data]; the list shares from the day files[^front-days].

**Kilauea and Chimborazo.** The judge wrote about Kilauea "This is a well-known active volcano" and gave it a 2. Chimborazo is rated on the list at $0.0008 < 0.001$, which is step 15, and it does not even need its golden status. By Wikipedia views they are close: $1246.5 / 891 = 1.40$ times in favour of Chimborazo[^pv].

**Ossian and Poirot.** Poirot is rated on the list as a *more* frequent answer than Ossian by the judge: $0.00346 / 0.0013 = 2.66$ times. By share, Poirot would cost £125,000 ($0.0025 \le 0.00346 < 0.004$, step 12), but as a golden answer since 23 Dec he cost a million. The caption "~0.3%" under a million and "~0.1%" under £500,000 read as a direct contradiction. Page views: $9163 / 935 = 9.8$ times in favour of Poirot[^pv].

**Murray and Congo.** The same picture: $0.004 / 0.0013 = 3.08$; by share Congo would cost £64,000 (step 11), as a golden answer it cost a million. Page views: $4492 / 905 = 4.96$ times in favour of Congo[^pv].

**Shvedova and the player's own name.** Both answers were judged by the same model, Qwen 3.8 Flash. The explanations are almost identical ("Accepted: a well-known Russian grandmaster" for Shvedova; for the player's name the same thing after the name itself, worded "a well-known Russian chess player"), and the labels differ: 2 and 3[^cache-data]. In my view, accepting an extra answer does little harm. The real problem is that the explanation says nothing about the price, and the player never saw it (section 3).

In fairness, the other side: on the same prompts the list put many answers on step 15 that far from everyone knows (among rivers of the world 19 of 73, for example Western Bug and Tisza with $s = 0.0008$; among mountains 12 of 63; among chess players 14 of 66)[^front-days]. So an answer from the list "at Murray's level" could cost a million simply because it made it onto the list, while Murray, left off it, cost £500,000.

## 6. Why it turned out this way

**6.1. Two scales that cannot see each other.** The list shares were set in advance and went as low as 0.03%; step 15 holds $1320 / 5929 = 22.3\%$ of all answers on the list[^front-days]. The judge chose from three fixed numbers and did not see the list shares[^judge-prompt]. So an answer outside the list was compared with listed answers only through the money, and the comparison was often not in its favour.

**6.2. The judge measured fame, and the game needs the probability of writing.** The wording of the labels ("have not heard of it", "many know it, but few will name it", "widely known") describes how well a person knows the object. The game needs the share of people who will *write* this answer within 30 seconds[^rarity1]. Kilauea is "a well-known active volcano", and the judge honestly gave a 2, but how often people will write it in a prompt about mountains does not follow from that label.

**6.3. The most common label was the middle one.** Despite "if unsure, put 3", across all 1,238 valid out-of-list answers in the cache: label 1 on 106 ($106/1238 = 8.6\%$), label 2 on 578 ($578/1238 = 46.7\%$), label 3 on 554 ($554/1238 = 44.7\%$)[^cache-data]. The gap between 2 and 3 cost the player £500,000.

The labels also depended on which model judged. For the fast Qwen 3.8 Flash, label 2 stands on 500 of 922 answers ($500/922 = 54.2\%$); for Claude Sonnet, label 3 on 223 of 308 ($223/308 = 72.4\%$)[^cache-data]. A head-on comparison is unfair: Sonnet sees only the answers that Qwen rejected first, and those tend to be rare[^llm]. Still, it is hard to call the difference chance.

**6.4. Nobody checked the rarity labels.** The judge evaluation of 22 Dec checked only "accepted or not": the check files have the fields `valid` and `canonical`, and no fields for rarity[^eval]. How many times the judge put a 2 where an honest answer would be a 3, we do not know.

**6.5. The golden-answer fix moved the reference point.** After 23 Dec a million began to go to golden answers with shares up to 0.6% (Kiribati), while an out-of-list answer with a share of 0.13% stayed at £500,000 (section 4).

**6.6. The captions exposed the contradiction.** The player saw "~0.1%" under £500,000 and "~0.4%" under a million on one screen[^format]. Before the golden-answer fix it was the other way round: "The million went to answer X", and X paid £64,000.

**6.7. There is too little live data to correct the top of the ladder.** The log holds 226 browsers over 9 days; one Rarest-mode prompt was seen by a median of 54 different browsers (maximum 138)[^log]. An answer with a share of 0.1% among 54 players will appear on average $54 \times 0.001 = 0.054$ times. If an answer never appeared, then by the rule of three its share is below $3/54 = 5.6\%$ with 95% confidence[^rule3], which is step 7 at most. To tell step 14 from step 15 by live answers you need thousands of players on a prompt.

**6.8. "Outside the list" means two different things.** An answer could be outside the list because it really is rare, or because the list missed it. The 21 Dec pilot found an example of the second: Ghana is in 237 of 240 model lists of African countries, and it was not on our list; the judge would have given £250,000..£1,000,000 for it[^rarity4a]. The judge did not know which of the two cases it faced.

## 7. What was a guess

An honest list of which numbers and decisions did not rest on measurements:

1. The shares of listed answers on all days except 21 Dec: the model's "eyeball" estimate[^gen].
2. The three numbers for the judge's labels (0.002, 0.0013, 0.0005): chosen to land inside steps 13, 14, 15[^judge-map]; there is no data behind them.
3. The wording of the labels and the rule "if unsure, put 3"[^judge-prompt]; they were not tested on labelled examples[^eval].
4. In the 21 Dec method: $S_{\text{MIN}} = 0.0005$ and $S_{\text{TOP}}$ from an "eyeball" estimate, as well as the 0.95 cap on the sum[^rarity4a].
5. The assumption "the list holds all the popular answers": the Ghana pilot showed it is not always so[^rarity4a].
6. The ladder itself (the step of $10^{0.2}$ and the amounts from the TV game): a game design decision[^design32]. It makes the money very sensitive to an error in the share (section 1).

Unverified: the log holds my own test games and games by agents that checked the game; I did not count what share of the 4,270 answers they make up.

## What it looks like now (from 29 December)

The principle we sat down to fix this with: it is better to give a million for a not very rare answer than to withhold a million for a rare one. The judge checks whether an answer is valid as generously as before: accepting an extra answer is cheaper than disappointing a player who remembered something truly rare.

## 8. A new scale for answers outside the list

Instead of three labels the judge now sets one flag, "widely known" (`famous`). The text in its instructions[^judge-v11]:

> If the answer is correct and not among the known answers, say whether it is famous: true only if it is better known than at least half of the known answers below. The list already holds all popular answers, so an answer outside it is almost always rare. Unsure: false.

"Below" here means the prompt's list of answers, which the judge sees in the same instructions. The price of a valid answer outside the list from day 9 (29 Dec)[^kind-step]:

$$\text{pounds} = \begin{cases} 500\,000, & \text{if the judge found the answer widely known},\\ 1\,000\,000 & \text{in all other cases}. \end{cases}$$

Step 13 (£250,000) no longer exists for a new answer. In the code this is a threshold: the judge sends a share of 0.002 for a widely known answer and 0.0005 for the rest[^judge-v11], and the game compares it with 0.0015: $0.002 > 0.0015$ gives step 14, $0.0005 \le 0.0015$ gives step 15[^kind-step].

**What this changes on average.** Take the 1,238 old verdicts from section 6.3 and imagine that label 1 became "widely known" and labels 2 and 3 did not. The average payout for a valid answer outside the list was

$$\frac{106 \times 250\,000 + 578 \times 500\,000 + 554 \times 1\,000\,000}{1238} = \frac{869\,500\,000}{1238} \approx 702\,000,$$

and it would become

$$\frac{106 \times 500\,000 + 1132 \times 1\,000\,000}{1238} = \frac{1\,185\,000\,000}{1238} \approx 957\,000.$$

This is a rough estimate: the mapping "label 1 = widely known" is my assumption, and the judge did not re-rate those answers.

**The first live numbers.** As of 15:36 London time on 29 December the new judge had rated 92 distinct valid out-of-list answers in Rarest on day 9 and found none widely known: $0/92$, all 92 pay a million[^cache-d9]. Over the same hours, Rarest on day 9 recorded 429 answers from 54 browsers[^log-d9]. The judge may have become too generous. By our principle that is an acceptable error, but we will keep watching.

**The paradoxes from section 5.** After the rollout the judge rated Kilauea again and did not find it widely known (share 0.0005)[^live-check]; on a new day such an answer would pay a million, like Chimborazo. We are not recalculating the results of 25-27 December (section 11).

**Why from day 9.** We turned on the new scale at the start of a new game day, so that different players do not play under different rules on the same day. On days 0-8 the game still converts the judge's share into a step using the table from section 1[^kind-step]. The judge there is already the new one, so an ordinary new answer (0.0005) costs a million in the archive too, and a widely known one (0.002) costs £250,000, step 13.

## 9. The judge's explanations no longer give hints

Players sent several cases where the judge's explanation named the right answer: for "Jabotinsky" in a prompt about pseudonyms the judge wrote his pseudonym, and for "Guinea" in a prompt about countries of the Americas it named a fitting country[^feedback2]. On the next attempt the hint could simply be typed in.

What we changed:

1. **Rules in the judge's instructions.** The explanation is at most 12 words; it explains only whether the answer fits the prompt; it names no other answer, neither a real name nor a pseudonym; it says nothing about rarity or fame; on a stretch it starts with "A stretch:" and names only the reason[^judge-v11].
2. **A filter after the judge.** If the explanation still contains an answer from the prompt's list or words about rarity (the Russian stems "редк", "известн", "популярн", "мало кто", meaning "rare", "known", "popular", "few people"), the player sees "Does not fit the prompt" or "A stretch: accepted" instead. List answers are searched as follows: forms of 4 letters or more as a whole word, single-word forms of 6 letters or more by the stem without the last two letters. The player's own answer is left alone by the filter[^safe-reason].
3. **The prepared rejection explanations in days 9-12 were rewritten**, for example "this is the name of a cartoon; name the character" instead of the character's name, and "a country in Asia" instead of the name of the country[^commit-0d34]. Days 0-8 have not been checked as thoroughly yet.

Check after the rollout: for "guinea" the player now sees "Does not fit the prompt" (the filter fired); for "jabotinsky" the judge writes "This is the writer's real surname, and not a pseudonym", without the pseudonym itself[^live-check].

## 10. You can see where the sum comes from

- **The answer card** in Rarest explains the sum[^card]. For a golden answer: "This is the golden answer: it always wins the million". For a listed answer cheaper than a million: "The million goes to answers under 0.1% of players give, and to the golden one". For a new answer: "This answer is not on our list; the judge accepted it. New valid answers win the million" or "This answer is not on our list, but the judge found it widely known: half a million".
- **The table after the game.** For answers outside the list the share column now says "new" instead of "~0.1%": the number from the judge was a label, and showing it as a measured share was wrong[^finish].
- **"What the answers on our list paid".** After the game this block unfolds: for each prompt, all the amounts from top to bottom, three answers per amount (the golden one and the most frequent first), and a line about any other answer[^paid]. This lets you see what another answer would have paid; Denis P. asked for it.
- **Where to write about the judge.** The same place has the Telegram links: @abimangulov and @ai_mangulov[^finish].

## 11. What we did not change

- **Generosity of the validity check.** An answer the judge cannot verify (for example, a little-known person) is still more likely to be accepted.
- **Past results.** We are not recalculating them. Sorry to those who got £500,000 for an answer that was worth a million[^news].
- **Shares of listed answers.** They remain an "eyeball" estimate (section 2); live answers are not yet blended in (section 6.7).
- **Player ideas in the queue:** check fame against external statistics (Wikipedia page views, Google Trends), add a model that knows Russian realities better, teach the list generators to name hard answers[^feedback].

## 12. What is still a guess

1. The rule "better known than half the answers on the list" and the 0.0015 threshold have not been tested on labelled examples.
2. Zero widely known answers out of 92 may mean the flag almost never fires. Then £500,000 for a new answer would effectively disappear. By the principle "better to overpay" we are ready to live with that, but we will check on a larger number of answers.

## Thanks

Thanks to Motya G., Denis P., Vadim M., Askar Z., Stanislav U. and everyone who wrote to us about the judge: many of the examples in this article came from you. And thanks to Daryana D. and co. for the golden-answer story (section 4).

## Sources

[^pv]: ru.wikipedia page views, agent `user`, monthly from December 2025 to November 2026, Wikimedia REST API, request of the form `https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/ru.wikipedia/all-access/user/<article>/monthly/20251201/20261130`, exported 2026-12-28. Median over 12 months (ru.wikipedia article titles for the answers named here): Kilauea 891, Chimborazo 1,246.5, Ossian 935, Hercule Poirot 9,163, Murray (river) 905, Congo (river) 4,492. Page views measure interest in the article; they speak to the probability of writing the answer only indirectly.
[^wiki-khsm]: "Who Wants to Be a Millionaire?" (Russian version), ru.wikipedia, section "Rules of the game", table "Prize amount for a correct answer from 1 October 1999 to 13 August 2005", https://ru.wikipedia.org/wiki/Кто_хочет_стать_миллионером%3F (in Russian; read 2026-12-28).
[^wiki-uk]: "Who Wants to Be a Millionaire? (British game show)", en.wikipedia, https://en.wikipedia.org/wiki/Who_Wants_to_Be_a_Millionaire%3F_(British_game_show) (per `docs/DESIGN.md` § 3.1).
[^design32]: `rare-answer-game/docs/DESIGN.md` § 3.2 (the ladder, the table of steps, the decision of 2026-12-20 about out-of-list answers).
[^rarity4a]: `rare-answer-game/research/rarity_methods_2026-12-21.md` § 4а (the procedure, the Angara example, the correction about Ghana).
[^front-floors]: [`imangulov-games/src/lib/games/krillioner.ts:95-97`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/krillioner.ts#L95-L97), the constant `RARE_FLOORS`.
[^buildspec]: `rare-answer-game/docs/BUILD_SPEC.md`, the day file schema.
[^verify]: `rare-answer-game/scripts/verify_day.py:9-12, 30-31` (the step bands and `SUM_CAP = 0.95`).
[^front-days]: Day files 0-12, [`imangulov-games/public/games/krillioner/day0.json`..`day12.json`](https://github.com/ImangulovA/imangulov-games/tree/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/public/games/krillioner); steps counted with the `RARE_FLOORS` table.
[^gen]: Docstrings of `rare-answer-game/scripts/gen_day2.py`..`gen_day12.py` ("Shares are eyeball estimates (unverified), as on days 0-2") and `gen_day01.py`; the plan `rare-answer-game/docs/PLAN_DAYS_3_12.md`.
[^robots]: [`imangulov-games/src/components/games/krillioner/Krillioner.tsx:88`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/components/games/krillioner/Krillioner.tsx#L88).
[^rarity]: `rare-answer-game/research/rarity_methods_2026-12-21.md`; application to day 1: commit [`73ebe2b`](https://github.com/ImangulovA/imangulov-games/commit/73ebe2b) (2026-12-21), "Shares re-set from 240 free lists per prompt (3 models) blended with ru.wikipedia pageviews".
[^rarity1]: Same document, § 1; category norms: Battig & Montague (1969), Van Overschelde, Rawson & Dunlosky (2004), Journal of Memory and Language 50(3): 289-335.
[^santurkar]: S. Santurkar, E. Durmus, F. Ladhak, C. Lee, P. Liang, T. Hashimoto. Whose Opinions Do Language Models Reflect? 2023. https://arxiv.org/abs/2303.17548
[^krillion]: Krillion FAQ, https://krillion.io/faq (read 2026-12-28).
[^wonderhop]: Wonderhop, How to play, https://wonderhop.io/how-to-play/en (read 2026-12-28).
[^design56]: `rare-answer-game/docs/DESIGN.md` § 5.6.
[^buildspec-freq]: `rare-answer-game/docs/BUILD_SPEC.md`, the section on scope; the Worker code `krillioner-judge/src/index.ts` has no `/freq` route.
[^llm]: `krillioner-judge/src/llm.ts` (main model `qwen/qwen3.8-flash`, fallback `qwen/qwen3.7-flash`, escalation `anthropic/claude-sonnet-5.6`) and `krillioner-judge/src/index.ts` (escalation of rejections in Russian).
[^cache]: `krillioner-judge/src/index.ts:91-99` (lookup in `judge_cache` by prompt, answer key and `JUDGE_V`), `:135` (write).
[^commit-54ff]: Commit [`54ff90f`](https://github.com/ImangulovA/imangulov-games/commit/54ff90f) (2026-12-20 21:20 UTC): out-of-list answers at £250,000..£1,000,000 "instead of guessing a share capped at 2.5%".
[^judge-prompt]: `krillioner-judge/src/judge.ts:41-42` (the Russian judge instructions, version 10 of 2026-12-22); the instructions are passed the names of the listed answers without shares.
[^judge-map]: `krillioner-judge/src/judge.ts:4-9` of version 10 (`RARITY_SHARE = {1: 0.002, 2: 0.0013, 3: 0.0005}` and the comment of 2026-12-20); [`imangulov-games/src/lib/games/krillioner.ts:53`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/krillioner.ts#L53), `NEW_ANSWER_CAP = 0.002`.
[^format]: [`imangulov-games/src/lib/games/krillioner.ts:999`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/krillioner.ts#L999), the functions `formatShare` and `shortShare`.
[^reason]: `krillioner-judge/src/index.ts:40`, the function `playerReason`.
[^fallback]: `krillioner-judge/src/index.ts:104` (`share: 0.5, source: "fallback"`) and [`scoreAccepted` in `imangulov-games/src/lib/games/krillioner.ts`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/krillioner.ts#L757) (fallback = step 1).
[^log]: Table `answer_log` of the D1 database `krillioner`, Rarest mode, accepted answers, 2026-12-20 13:12..2026-12-28 22:50 UTC (queried 2026-12-28, read-only). `client_id` counts browsers: one person on two devices is counted twice.
[^cache-data]: Table `judge_cache` of the D1 database `krillioner`, `judge_v = 10`, Russian Rarest-mode prompts (queried 2026-12-28, read-only): 1,988 rows, 1,238 valid out-of-list answers.
[^eval]: `rare-answer-game/research/judge_prompt_eval_2026-12-22.md` and the files `judge_eval*.json` (fields `pid`, `ans`, `exp`, `valid`, `canonical`, `reason`).
[^rule3]: Rule of three (statistics), en.wikipedia: "the interval from 0 to 3/n is a 95% confidence interval for the rate of occurrences in the population", https://en.wikipedia.org/wiki/Rule_of_three_(statistics) (read 2026-12-28).
[^rarity4b]: `rare-answer-game/research/rarity_methods_2026-12-21.md` § 4б.
[^commit-613]: Commit [`613f58b`](https://github.com/ImangulovA/imangulov-games/commit/613f58b) (2026-12-22 23:39 UTC): "The reveal promised "А миллион давал ответ X", but money came from the share alone, so e.g. Chrysler Building (s=0.002) paid 250 000"; the function `scoreAccepted` ("The golden answer always wins the million in the rare mode, whatever its share").
[^devlog]: [`imangulov-games/src/lib/games/news.ts:57`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/news.ts#L57), the entry `krillioner-golden-million-thanks` of 2026-12-23; page [imangulov.uk/devlog](https://imangulov.uk/devlog).
[^feedback]: Players' private Telegram messages of 23-28 December, summary `rare-answer-game/research/feedback_tg_dms_2026-12-23_28.md` § 1 (internal file).

[^judge-v11]: `krillioner-judge/src/judge.ts:9-12` (`FAMOUS_SHARE = 0.002`, `PLAIN_SHARE = 0.0005`) and `:44-54` (the Russian instructions, version 11 of 2026-12-28).
[^kind-step]: [`imangulov-games/src/lib/games/krillioner.ts:53-90`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/krillioner.ts#L53-L90): `NEW_ANSWER_CAP`, `KIND_SCALE_DAY = 9`, `FAMOUS_SHARE = 0.0015`, the function `newAnswerStep`; commit [`e5eb627`](https://github.com/ImangulovA/imangulov-games/commit/e5eb627).
[^safe-reason]: `krillioner-judge/src/judge.ts:158-189`, `RARITY_WORDS` and the function `safeReason`.
[^cache-d9]: Table `judge_cache` of the D1 database `krillioner`, `judge_v = 11`, prompts `d9r*`, valid answers that are not in the day 9 file's list (queried 2026-12-29 15:36 London time, read-only): 92 rows, all with share 0.0005.
[^log-d9]: Table `answer_log` of the D1 database `krillioner`, prompts `d9r*` (same query): 429 rows, 54 distinct `client_id`.
[^live-check]: Queries to judge version 11 right after the rollout, 2026-12-28: prompt d5r6 "kilauea" (share 0.0005), d4r4 "jabotinsky", d7r2 "guinea".
[^feedback2]: Same file, § 2 (summary `feedback_tg_dms_2026-12-23_28.md`, internal file).
[^commit-0d34]: Commit [`0d342c1`](https://github.com/ImangulovA/imangulov-games/commit/0d342c1) (2026-12-28): "stop reject reasons in days 9-12 from naming valid answers".
[^card]: [`imangulov-games/src/components/games/krillioner/Play.tsx:62-66`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/components/games/krillioner/Play.tsx#L62-L66) (the texts) and [`:216-232`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/components/games/krillioner/Play.tsx#L216-L232) (choice of the line).
[^finish]: [`imangulov-games/src/components/games/krillioner/Finish.tsx:240`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/components/games/krillioner/Finish.tsx#L240) ("new") and [`:102`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/components/games/krillioner/Finish.tsx#L102) (Telegram links).
[^paid]: [`paidTiers` in `imangulov-games/src/lib/games/krillioner.ts:662`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/krillioner.ts#L662) and [`Finish.tsx:291`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/components/games/krillioner/Finish.tsx#L291) (the after-game block).
[^news]: [`imangulov-games/src/lib/games/news.ts:36`](https://github.com/ImangulovA/imangulov-games/blob/3aef01c4f1a5d8ac123982a66fc797cfb74bf1b5/src/lib/games/news.ts#L36), the entry `krillioner-kind-judge` of 2026-12-29; page [imangulov.uk/devlog](https://imangulov.uk/devlog).
