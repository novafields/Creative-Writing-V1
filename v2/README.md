# Version 2: reader ranking

A second ranking of the same stories, with a different prompt and a different method. Each judge reads all 31 stories at once and ranks them from 1 to 31. The version 1 leaderboard is in the [main README](../README.md).

## Results

- **Judges:** five: Qwen 4 Max, Opus 5.5, Gemini Hydrogen, GLM 5.3 and Grok 4.7. Each ranks the 31 stories minus its own, if it wrote one. Meta Muse Spark 1.3 and Luna 6 Thinking have not sent version 2 rankings, so they are not included.
- **Agreement:** the judges agree closely. The average pairwise Spearman correlation is 0.90, so the order is stable across judges.
- **Top tier:** D4DR, QGGU, CSOR and V2QP. D4DR is Qwen 4 Max's own story, so it is ranked by the other four judges only.
- **Bottom:** Hemmingway 1.5 is last, on its own. Ranks 26 to 30 are Qwen 3.8 27B, Mistral Large 4, GPT-4o, Mistral Small 4 and Qwen 3.8 27B Trained.
- **Newly included:** GPT-4o (G4O1) ranks 28th and Grok 4.2 (GR42) 21st. Neither was in version 1, so there is no earlier rank to compare them with.
- **Brief check:** it is pass/fail and does not move the ranking. Some high-ranked stories still fail it in some judges' views. Mistral Small 4 and Hemmingway 1.5 fail it in all five.

## Leaderboard

Ranked by median rank across judges. Each judge's own story is left out and its ranks are recounted. Ties on the median go to the mean rank. Tiers group stories whose rank range overlaps the range of their tier's top story. The v1 rank column shows the current version 1 leaderboard, which has 29 stories.

| Tier | Rank | Model | Story | Median rank | Range | Judges | Brief PASS | Reader avg (/10) | v1 rank |
|--:|--:|---|---|--:|--:|--:|--:|--:|--:|
| 1 | 1 | Qwen 4 Max | D4DR | 1 | 1–4 | 4 | 4/4 | 8.8 | 6 of 29 |
| 1 | 2 | Astra 6.2 | QGGU | 2 | 1–3 | 5 | 5/5 | 8.5 | 1 of 29 |
| 1 | 3 | 6.2 Sol | CSOR | 3 | 1–6 | 5 | 5/5 | 8.4 | 2 of 29 |
| 1 | 4 | GLM 5.3 | V2QP | 5.5 | 2–6 | 4 | 4/4 | 8.2 | 3 of 29 |
| 2 | 5 | Opus 5.5 | 3PS6 | 6.5 | 5–12 | 4 | 4/4 | 7.8 | 5 of 29 |
| 2 | 6 | Fable 5.2 | 7GRG | 7 | 2–11 | 5 | 5/5 | 8.1 | 4 of 29 |
| 2 | 7 | Sonnet 5.5 | AFUH | 7 | 5–15 | 5 | 5/5 | 7.8 | 9 of 29 |
| 2 | 8 | Opus 5 | LD9O | 8 | 4–15 | 5 | 4/5 | 7.7 | 7 of 29 |
| 2 | 9 | Meta Wonder | TE8T | 9 | 3–14 | 5 | 4/5 | 7.6 | 14 of 29 |
| 2 | 10 | Gemini Argon | C4P6 | 10 | 4–16 | 5 | 4/5 | 7.7 | 16 of 29 |
| 2 | 11 | Kimi K3.1 Pro | KYQJ | 10 | 6–13 | 5 | 5/5 | 7.7 | 13 of 29 |
| 2 | 12 | Fable 5.1 | CSCE | 10 | 7–13 | 5 | 5/5 | 7.7 | 10 of 29 |
| 2 | 13 | Gemini Neon | 3CKN | 11 | 9–15 | 5 | 4/5 | 7.2 | 21 of 29 |
| 2 | 14 | DeepSeek 4.1 Flash | SL1O | 12 | 4–14 | 5 | 5/5 | 7.5 | 12 of 29 |
| 2 | 15 | GPT-6 Astra | 3C0G | 13 | 10–19 | 5 | 5/5 | 6.9 | 8 of 29 |
| 2 | 16 | GPT 6.1 Sol | 5864 | 13 | 12–17 | 5 | 5/5 | 6.8 | 10 of 29 |
| 2 | 17 | GPT 5.5 | PRFK | 17 | 11–18 | 5 | 2/5 | 6.7 | 20 of 29 |
| 3 | 18 | Luna 6 | KFEB | 18 | 15–22 | 5 | 4/5 | 6.0 | 22 of 29 |
| 3 | 19 | GPT 5.6 Sol | R06I | 19 | 11–20 | 5 | 5/5 | 6.3 | 15 of 29 |
| 3 | 20 | Opus 4.6 Max | JKSZ | 20 | 18–22 | 5 | 2/5 | 6.0 | 18 of 29 |
| 3 | 21 | Meta Ember | IUF5 | 21 | 18–24 | 5 | 4/5 | 5.8 | 17 of 29 |
| 3 | 21 | Grok 4.2 | GR42 | 21 | 16–23 | 5 | 4/5 | 5.6 | not in v1 |
| 3 | 23 | GPT 6 Sol | R4C7 | 21 | 18–24 | 5 | 5/5 | 5.7 | 18 of 29 |
| 3 | 24 | Sonnet 4.5 | CQT8 | 23 | 22–25 | 5 | 3/5 | 4.4 | 24 of 29 |
| 3 | 25 | Hemingway1 AI | RJYZ | 24 | 22–28 | 5 | 1/5 | 4.4 | 25 of 29 |
| 4 | 26 | Qwen 3.8 27B | ERZS | 25 | 23–29 | 5 | 0/5 | 4.1 | 26 of 29 |
| 4 | 27 | Mistral Large 4 | C5JB | 26 | 25–26 | 5 | 5/5 | 3.9 | 23 of 29 |
| 4 | 28 | GPT-4o (2024-11-20 build) | G4O1 | 27 | 25–29 | 5 | 1/5 | 3.4 | not in v1 |
| 4 | 29 | Mistral Small 4 | D278 | 27 | 27–30 | 5 | 0/5 | 3.2 | 28 of 29 |
| 4 | 30 | Qwen 3.8 27B Trained (fiction craft skill) | OC3L | 29 | 28–30 | 5 | 0/5 | 3.1 | 27 of 29 |
| 5 | 31 | Hemmingway 1.5 | 3HGA | 30 | 30–31 | 5 | 0/5 | 2.2 | 29 of 29 |

## How it works

1. **One prompt, every story attached.** Each judge reads all 31 stories, then ranks them. The forced ranking is the result.
2. **Six reader scores, 1 to 10.** Pull, Picture, Care, Surprise, Trust and Afterglow. They are reported with the ranking but do not set it.
3. **Brief check is pass/fail.** Reported separately and kept out of the ranking.
4. **No self-judging.** Each judge's own story is dropped and its remaining ranks are recounted.

The full rubric is in the [version 2 judge prompt](judge_prompt.txt). Length is not scored, and the prompt asks judges to rank by how much they wanted to keep reading.

## Limits

- **Five judges, one run each.** A second run or a different panel could move stories around.
- **Judges are AI.** They may favour polish or their own style. A human check is still needed.
- **The human check is planned, not done.** The pairwise prompt ([pairwise_prompt.txt](pairwise_prompt.txt)) is kept for a head-to-head vote with readers.

## Files

- [judge_prompt.txt](judge_prompt.txt): the prompt, with the brief for context
- [pairwise_prompt.txt](pairwise_prompt.txt): the head-to-head prompt
- [leaderboard.md](leaderboard.md): the leaderboard on its own
- [data/ranks.csv](data/ranks.csv): every story's median, mean, range and each judge's rank
- [data/own_story_excluded.csv](data/own_story_excluded.csv): which own story each judge left out
- [build_leaderboard.py](build_leaderboard.py): rebuilds the leaderboard from the judgments
- [judgments/](judgments/): each judge's raw ranking, its notes, and a copy with its own story dropped

## Context length

All 31 stories together come to about 68,000 words, or roughly 88,000 tokens with the prompt. A judge needs a context window of at least 128,000 tokens.
