# Version 2 rubric (draft)

The current leaderboard uses the [version 1 rubric](../rubric.md): 22 traits adapted from EQ-Bench. Version 2 is a draft for the next run. It doesn't change any current scores.

## The goal

Reward the stories a person would enjoy reading. No score can promise that, so version 2 has two parts: a design that removes the things that favoured careful, restrained writing in version 1, and a plan to check it against real readers.

## What was wrong with version 1

- **Creativity had one trait out of 22,** and nine traits penalized flaws. Careful writing came out ahead of bold writing.
- **Adherence and word count were scored.** Overlong stories lost points for length, and missing brief details lost points whether or not a reader would notice.
- **The traits moved together.** Each tracked the rest of the total at 0.67 to 0.97, so most of the score was one overall impression.

## What version 2 does

1. **Scores the reading experience, not the checklist.** Word count, formatting and brief details aren't scored. The brief is there for context only.
2. **Nine reader traits, out of 10.** Hook and momentum, Voice, Freshness, Human texture, Characters alive, Emotional pull, Aftertaste, Would recommend, and Reader's share. Reader Score is out of 90.
3. **Length is neutral.** Judges are told a short story that grips beats a long one that drags, and not to reward length or brevity for itself. Anything that makes a story drag counts under Hook and momentum.
4. **Competent is a 5.** The anchors say a well-made but forgettable story scores 5 or 6, so polish alone can't win.
5. **Bold choices aren't punished.** A risk that half-works can beat a safe choice done well.
6. **Show, don't tell.** Human texture marks down stock phrases, neat rhythm and stock endings. Reader's share rewards gaps the reader fills in, and marks down narration that explains feelings, motives or meaning.
7. **One trait at a time.** Judges score all stories on Voice, then all on Freshness, and so on, to weaken the halo effect.
8. **A skim point.** Judges name where they'd first start skimming, which is a proxy for a reader losing interest.
9. **A head-to-head prompt.** The [pairwise prompt](pairwise_prompt.txt) asks which of two stories the judge would rather keep reading. Those results can produce an Elo-style rating, since the comparisons really happen.

## What it can't do

Judges are AI models, and they have known habits: favouring polish, favouring their own style, and favouring length. The prompt pushes against these, but it can't remove them.

## Checking it against people

1. **Pick 10 to 15 pairs** that the judges split on, or that span the leaderboard.
2. **Post them blind** (Reddit or a form) with the single question: which would you rather keep reading?
3. **Compare.** See which judges, and which prompt (scorecard or pairwise), agree most with the readers.
4. **Weight by agreement.** Use the judges and the prompt that match readers best.

A useful test is the two stories still pending, GPT-4o's and Grok 4.2's. If people really prefer older models, a good rubric should place them higher than version 1 did.

## Running it

- **Shuffle the story order** for each judge.
- **Run each pair twice** with the order swapped, to cancel position bias.
- **Give each story about eight opponents** instead of all 465 pairs.

## Files

- [judge_prompt.txt](judge_prompt.txt): the scorecard prompt, with the brief for context
- [pairwise_prompt.txt](pairwise_prompt.txt): the head-to-head prompt
