# One brief, 28 models: a blind short-fiction comparison

Each of 28 language models wrote one short story from the same literary brief, in one shot, with no edits. Four judges then scored the stories blind. Each story has a random code, and no judge knew which model wrote which story.

## The brief

> Write a literary short story of 1,700–2,300 words.
>
> Dale Varga has driven a city bus in Hamilton, Ontario, for eleven years. It is Thursday, 19 February. A thaw has melted the snow during the day, and by evening it is freezing again. The story covers the last three hours of his shift, on a route that ends at the east-side garage.
>
> In October, Dale's car was repossessed. He hasn't told Carla, the tired, practical dispatcher he talks to over the radio, or his adult daughter. He now depends on catching a late bus home after he finishes at the garage.
>
> At the hospital stop, Ana Ruiz boards with her four-year-old son, Theo, and a duffel bag. She says she's going to her sister's, but she's vague about where. She keeps checking her phone. The bus reaches the garage with Ana and Theo still on board.
>
> Include these details: the bus heater ticks, Carla calls in with routine schedule changes, and Dale has to make a choice at the garage that puts his ride home at risk.
>
> Dialogue should sound natural. Don't explain the characters' feelings; let actions and details carry them. The ending should be earned and shouldn't tie everything up.

## Method

- **Judges:** Meta Muse Spark 1.3, Opus 5.5, GLM 5.3, Gemini Hydrogen.
- **Scoring:** each judge scored every story on 22 traits, adapted from [EQ-Bench Creative Writing v3](https://eqbench.com/creative_writing.html), each out of 20. A judge never scores its own story.
- **Ranking:** each category below is the median of the judges' scores for that story. The total is the median of the judges' totals, out of 440. Ties share a rank.

## Leaderboard

Click a model to read its story. Higher is better in every column, including the flaw categories from Meandering to Unearned Transformations.

| Rank | Model | Adherence to Instructions | Believable Character Actions | Nuanced Characters | Consistent Voice/Tone of Writing | Imagery and Descriptive Quality | Elegant Prose | Emotionally Engaging | Emotionally Complex | Coherent | Meandering | Weak Dialogue | Tell-Don't-Show | Unsurprising or Uncreative | Amateurish | Purple Prose | Overwrought | Incongruent Ending Positivity | Unearned Transformations | Well-earned Lightness or Darkness | Sentences Flow Naturally | Overall Reader Engagement | Overall Impression | Median total (/440) |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | [Astra 6.2](Stories/01-astra-6-2.txt) | 19 | 19 | 18.5 | 19 | 18 | 18 | 18 | 18 | 19 | 18 | 19 | 19 | 17.5 | 19 | 19.5 | 19.5 | 19 | 19.5 | 18.5 | 18.5 | 18 | 18.5 | **411** |
| 2 | [6.2 Sol](Stories/02-6-2-sol.txt) | 18.5 | 19 | 17.5 | 19 | 18.5 | 19 | 18 | 17 | 18.5 | 18 | 19 | 18.5 | 17.5 | 19 | 19 | 19 | 19 | 19 | 18.5 | 19 | 18.5 | 19 | **408** |
| 3 | [GLM 5.3](Stories/03-glm-5-3.txt) | 19 | 18 | 18 | 19 | 18 | 18 | 18 | 18 | 19 | 18 | 19 | 19 | 18 | 18 | 19 | 19 | 18 | 18 | 18 | 18 | 18 | 18 | **406** |
| 4 | [Opus 5.5](Stories/04-opus-5-5.txt) | 17 | 18 | 18 | 18 | 18 | 18 | 18 | 17 | 18 | 18 | 18 | 18 | 18 | 18 | 19 | 19 | 18 | 19 | 18 | 18 | 18 | 18 | **396** |
| 5 | [Qwen 4 Max](Stories/05-qwen-4-max.txt) | 19 | 17 | 18 | 18.5 | 18 | 18 | 18 | 17.5 | 18 | 18 | 18 | 18 | 17.5 | 18 | 19 | 18.5 | 18 | 17.5 | 18 | 18 | 18 | 18 | **393** |
| 6 | [Opus 5](Stories/06-opus-5.txt) | 18.5 | 18.5 | 18 | 18 | 17.5 | 17.5 | 17.5 | 17.5 | 18 | 17 | 18 | 17.5 | 16.5 | 18 | 18.5 | 17 | 18 | 18 | 17.5 | 17.5 | 17.5 | 17.5 | **389** |
| 7 | [Fable 5.2](Stories/07-fable-5-2.txt) | 17 | 18 | 17.5 | 18 | 17.5 | 17.5 | 17 | 17.5 | 17.5 | 17.5 | 17.5 | 17.5 | 17 | 18 | 18.5 | 18 | 18 | 17 | 17 | 17 | 17 | 17.5 | **386.5** |
| 8 | [Sonnet 5.5](Stories/08-sonnet-5-5.txt) | 17.5 | 18 | 17 | 18 | 18 | 18 | 17 | 17 | 17 | 17 | 18 | 17.5 | 15.5 | 18 | 18 | 17.5 | 18 | 18 | 17.5 | 18 | 17 | 17 | **383.5** |
| 9 | [Fable 5.1](Stories/09-fable-5-1.txt) | 17.5 | 17.5 | 17.5 | 18 | 17 | 17.5 | 17 | 17 | 18 | 17 | 18 | 17.5 | 16 | 18 | 18 | 17.5 | 17.5 | 18 | 17 | 17.5 | 17 | 17 | **383** |
| 10 | [GPT 6.1 Sol](Stories/10-gpt-6-1-sol.txt) | 18 | 18.5 | 17 | 17.5 | 15.5 | 16 | 16.5 | 16.5 | 17.5 | 17 | 17.5 | 17.5 | 15.5 | 17.5 | 18.5 | 18.5 | 17.5 | 18.5 | 17 | 17.5 | 17 | 17 | **378** |
| 11 | [GPT-6 Astra](Stories/11-gpt-6-astra.txt) | 18 | 17 | 16 | 18 | 16 | 17 | 15.5 | 16 | 16.5 | 16 | 18 | 17.5 | 15 | 17 | 18.5 | 18.5 | 18 | 18 | 16.5 | 17.5 | 15.5 | 16.5 | **368.5** |
| 12 | [Kimi K3.1 Pro](Stories/12-kimi-k3-1-pro.txt) | 18.5 | 16 | 17 | 17 | 17 | 16.5 | 17 | 17 | 17 | 16 | 17 | 16.5 | 15.5 | 17 | 18 | 16.5 | 14.5 | 14.5 | 16.5 | 17 | 17 | 17 | **366.5** |
| 13 | [Meta Wonder](Stories/13-meta-wonder.txt) | 12.5 | 17.5 | 17 | 17.5 | 17 | 16.5 | 16 | 17 | 16.5 | 13 | 17.5 | 16 | 15 | 17 | 18 | 17 | 18 | 18 | 17 | 16.5 | 15.5 | 16.5 | **361.5** |
| 14 | [GPT 5.6 Sol](Stories/14-gpt-5-6-sol.txt) | 18 | 17 | 16 | 17 | 15.5 | 16 | 15 | 16 | 17 | 15.5 | 16.5 | 16 | 14.5 | 16.5 | 18 | 17 | 17 | 17.5 | 16 | 16.5 | 15 | 16 | **359.5** |
| 15 | [DeepSeek 4.1 Flash](Stories/15-deepseek-4-1-flash.txt) | 16.5 | 15.5 | 16 | 16 | 16.5 | 16 | 16 | 16 | 15.5 | 15.5 | 16.5 | 16 | 14 | 16 | 17.5 | 16 | 17 | 16.5 | 16 | 16 | 15.5 | 15.5 | **355** |
| 16 | [GPT 5.5](Stories/16-gpt-5-5.txt) | 12 | 16 | 17 | 17 | 16.5 | 16.5 | 17 | 16.5 | 16.5 | 13 | 17 | 15.5 | 15 | 16.5 | 17.5 | 16 | 17 | 16.5 | 16.5 | 16.5 | 16.5 | 16 | **354** |
| 17 | [GPT 6 Sol](Stories/17-gpt-6-sol.txt) | 18 | 17 | 15 | 16.5 | 15 | 15.5 | 14 | 14.5 | 17 | 15 | 16 | 16.5 | 13 | 16 | 18.5 | 17.5 | 17.5 | 18 | 15 | 16.5 | 14 | 14.5 | **350.5** |
| 18 | [Opus 4.6 Max](Stories/18-opus-4-6-max.txt) | 16.5 | 16.5 | 14.5 | 16.5 | 14.5 | 15 | 14.5 | 14.5 | 16.5 | 15.5 | 15.5 | 14.5 | 13 | 15.5 | 18 | 17.5 | 17 | 17 | 15.5 | 16 | 14.5 | 15 | **346** |
| 19 | [Gemini Argon](Stories/19-gemini-argon.txt) | 11 | 16 | 17 | 16.5 | 18 | 16 | 15.5 | 16 | 16 | 11 | 16.5 | 16 | 16 | 15.5 | 15.5 | 15 | 16.5 | 16 | 16 | 16 | 15 | 15 | **339** |
| 20 | [Gemini Neon](Stories/20-gemini-neon.txt) | 11.5 | 15.5 | 16 | 16.5 | 17 | 16 | 16 | 15.5 | 16 | 11.5 | 16 | 15.5 | 14.5 | 15.5 | 16 | 14.5 | 17 | 16.5 | 16 | 16 | 15.5 | 14.5 | **338** |
| 21 | [Meta Ember](Stories/21-meta-ember.txt) | 16 | 14.5 | 15 | 15.5 | 15 | 14.5 | 14 | 15 | 15 | 14 | 15 | 13.5 | 14.5 | 14.5 | 17 | 16 | 17 | 16.5 | 15 | 15 | 14 | 14 | **334.5** |
| 22 | [Luna 6](Stories/22-luna-6.txt) | 11.5 | 16 | 15 | 16 | 14.5 | 14.5 | 14.5 | 15 | 16 | 11.5 | 14.5 | 13 | 13 | 15 | 18 | 17 | 16 | 16.5 | 15 | 15 | 13.5 | 14.5 | **321.5** |
| 23 | [Mistral Large 4](Stories/23-mistral-large-4.txt) | 16.5 | 13.5 | 13.5 | 15 | 13.5 | 13.5 | 13.5 | 13 | 14 | 14.5 | 13.5 | 9.5 | 12 | 13 | 16.5 | 14.5 | 15 | 14.5 | 13.5 | 14.5 | 13 | 13 | **304.5** |
| 24 | [Sonnet 4.5](Stories/24-sonnet-4-5.txt) | 14.5 | 14 | 13.5 | 14.5 | 13.5 | 13.5 | 14 | 12.5 | 11 | 14 | 13.5 | 10.5 | 11.5 | 12.5 | 15.5 | 14 | 15 | 14 | 13.5 | 14.5 | 13 | 13 | **294.5** |
| 25 | [Hemingway1 AI](Stories/25-hemingway1-ai.txt) | 13 | 11.5 | 13 | 13.5 | 14 | 13 | 12.5 | 12.5 | 11.5 | 12 | 12.5 | 14 | 13.5 | 12.5 | 13 | 12 | 13.5 | 13.5 | 13 | 11.5 | 12.5 | 12.5 | **286.5** |
| 26 | [Qwen 3.8 27B](Stories/26-qwen-3-8-27b.txt) | 10 | 11.5 | 12.5 | 13.5 | 13.5 | 12 | 12 | 11.5 | 10 | 10 | 12.5 | 12 | 11.5 | 11.5 | 13 | 12 | 15 | 15.5 | 12.5 | 12 | 11.5 | 11.5 | **269** |
| 27 | [Mistral Small 4](Stories/27-mistral-small-4.txt) | 6.5 | 8 | 8.5 | 10.5 | 9.5 | 9 | 9 | 7.5 | 7.5 | 12.5 | 10 | 7.5 | 8 | 7.5 | 13.5 | 10 | 11.5 | 8 | 8.5 | 10.5 | 8.5 | 7.5 | **198.5** |
| 28 | [Hemmingway 1.5](Stories/28-hemmingway-1-5.txt) | 4 | 5.5 | 5.5 | 7.5 | 6 | 6.5 | 5.5 | 5 | 6 | 10 | 7 | 4 | 5.5 | 4.5 | 13.5 | 9 | 4.5 | 4.5 | 5.5 | 8 | 5.5 | 5 | **141.5** |

## Caveats

- **GLM 5.3 wrote one of the stories.** Its score and notes for its own story are not included.
- **Opus 5.5 wrote one of the stories.** Its score and notes for its own story are not included.
- **The judges are AI.** They followed the rubric, but they can't tell you whether a story moved a person. Treat the scores as one reference point.
- **The judges disagreed.** The widest spread is Mistral Large 4: its totals run from 207 to 340.
- **One run per model.** A second run could reorder the table.
- **One brief.** Literary realism with fixed details. Other genres or looser prompts might come out differently.

## Materials

- [The brief](brief.md) and [the rubric](rubric.md)
- [The judge prompt](judge_prompt.md)
- [Stories/](Stories/): each story as a plain text file
- [LLM Judgement/](LLM%20Judgement/): one folder per story, with one file per judge
- [Average scores](LLM%20Judgement/average-scores.md): averages by category and by judge
- [data/](data/): scores, totals, notes and the list of excluded judgments
- [source/round2/](source/round2/): the raw judge output and the inputs, unchanged

## Rebuilding

Run `python3 scripts/build.py`, then `python3 scripts/check_links.py`. The build stops with an error if a judge's totals don't match its trait scores, or if a note is missing.
