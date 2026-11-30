# Version 2: reader ranking (draft)

The current leaderboard uses the [version 1 rubric](../rubric.md). Version 2 is for the next run and doesn't change any current scores.

## How it works

- **One prompt, every story attached.** Each judge reads all the stories, then scores and ranks them.
- **Forced ranking is the headline.** Each judge ranks every story with no ties. The leaderboard uses each story's median rank across judges, grouped into tiers where the ranks overlap.
- **Six reader scores, 1 to 10.** Pull, Picture, Care, Surprise, Trust and Afterglow. They explain the ranking; they don't set it.
- **Brief check is pass/fail.** It's reported separately and doesn't affect the scores or the ranking.
- **No self-judging.** A judge's ranking of its own story is dropped, and the other stories' ranks are recounted without it.

## Files

- [judge_prompt.txt](judge_prompt.txt): the prompt, with the brief pasted in
- [pairwise_prompt.txt](pairwise_prompt.txt): an optional head-to-head prompt, kept for checking against human votes

## Context length

All the stories together come to roughly 65,000 words, or about 85,000 tokens with the prompt. Each judge needs a context window of at least 128,000 tokens to read them all and still have room to answer. If a judge can't fit them, split the stories into two batches with four stories in both, so the batches can be lined up.
