# One brief, 29 models: a blind short-fiction comparison

Each of 29 language models wrote one short story from the same literary brief, in one shot, with no edits. Six judges then scored the stories blind. Each story has a random code, and no judge knew which model wrote which story.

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

- **Judges:** Meta Muse Spark 1.3, Opus 5.5, GLM 5.3, Gemini Hydrogen, Luna 6 Thinking; Qwen 4 Max was added later as the sixth judge.
- **Scoring:** each judge scored every story on 22 traits, adapted from [EQ-Bench Creative Writing v3](https://eqbench.com/creative_writing.html), each out of 20. A judge never scores its own story.
- **Ranking:** each category below is the median of the judges' scores for that story. The total is the median of the judges' totals, out of 440. Ties share a rank, ordered by the average. The judges use different scales, so the median keeps one harsh or generous judge from moving a story; the average is used only to break ties.
- **Consensus:** the table after the leaderboard summarizes the judges' notes per story: one sentence on the biggest strength, one on the biggest weakness.

## Leaderboard

Click a model to read its story. Higher is better in every column, including the flaw categories from Meandering to Unearned Transformations.

| Rank | Model | Median total (/440) | Adherence to Instructions | Believable Character Actions | Nuanced Characters | Consistent Voice/Tone of Writing | Imagery and Descriptive Quality | Elegant Prose | Emotionally Engaging | Emotionally Complex | Coherent | Meandering | Weak Dialogue | Tell-Don't-Show | Unsurprising or Uncreative | Amateurish | Purple Prose | Overwrought | Incongruent Ending Positivity | Unearned Transformations | Well-earned Lightness or Darkness | Sentences Flow Naturally | Overall Reader Engagement | Overall Impression |
|--:|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | [Astra 6.2](Stories/01-astra-6-2.txt) | **416.5** | 19 | 19 | 18.5 | 19 | 18.5 | 18.5 | 18.5 | 18 | 19 | 18.5 | 19 | 19 | 17.5 | 19 | 19.5 | 19.5 | 19.5 | 19.5 | 19 | 19 | 18.5 | 19 |
| 2 | [6.2 Sol](Stories/02-6-2-sol.txt) | **410** | 19 | 19 | 18 | 19 | 18 | 19 | 18 | 18 | 18.5 | 18 | 19 | 18.5 | 18 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 | 19 |
| 3 | [GLM 5.3](Stories/03-glm-5-3.txt) | **406** | 19 | 18 | 18 | 19 | 18 | 18 | 18 | 18 | 19 | 18 | 19 | 18 | 18 | 18 | 19 | 19 | 19 | 18 | 19 | 18 | 19 | 19 |
| 4 | [Opus 5.5](Stories/04-opus-5-5.txt) | **400** | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 19 | 19 | 19 | 18 | 18 | 18 | 18 | 18 |
| 5 | [Fable 5.2](Stories/05-fable-5-2.txt) | **393.5** | 17.5 | 18.5 | 18 | 18 | 18 | 18 | 17.5 | 18 | 18 | 18 | 18 | 18 | 17 | 18 | 18.5 | 18 | 18.5 | 17.5 | 18 | 17.5 | 17.5 | 18 |
| 6 | [Qwen 4 Max](Stories/06-qwen-4-max.txt) | **393** | 19 | 17 | 18 | 18 | 18 | 18 | 18 | 18 | 18 | 17 | 18 | 18 | 17 | 18 | 19 | 18 | 18 | 18 | 18 | 18 | 18 | 18 |
| 7 | [Opus 5](Stories/07-opus-5.txt) | **389** | 18.5 | 18.5 | 18 | 18 | 18 | 17.5 | 18 | 18 | 18 | 17 | 18 | 17 | 16.5 | 18 | 18.5 | 17 | 18.5 | 18 | 17.5 | 18 | 18 | 18 |
| 8 | [GPT 6.1 Sol](Stories/08-gpt-6-1-sol.txt) | **388.5** | 18.5 | 18 | 17 | 18 | 16 | 16.5 | 17 | 17.5 | 18 | 17 | 18 | 17 | 16 | 17.5 | 18.5 | 18.5 | 18.5 | 18.5 | 18 | 18 | 17 | 18 |
| 9 | [Fable 5.1](Stories/09-fable-5-1.txt) | **385.5** | 18 | 18 | 18 | 18.5 | 17.5 | 18 | 17.5 | 17.5 | 18 | 17.5 | 18 | 17 | 17 | 18 | 18 | 17.5 | 18 | 18 | 17 | 18 | 17.5 | 17 |
| 10 | [Sonnet 5.5](Stories/10-sonnet-5-5.txt) | **383.5** | 18 | 18 | 17.5 | 18 | 18 | 18 | 17 | 17 | 17 | 17 | 18 | 17 | 16 | 18 | 18 | 17.5 | 18 | 18 | 18 | 18 | 17 | 17 |
| 11 | [GPT-6 Astra](Stories/11-gpt-6-astra.txt) | **381.5** | 18.5 | 17.5 | 16.5 | 18 | 16.5 | 17.5 | 16.5 | 16.5 | 17 | 16.5 | 18 | 16.5 | 15.5 | 17.5 | 18.5 | 18.5 | 18 | 18 | 17 | 18 | 16.5 | 17 |
| 12 | [DeepSeek 4.1 Flash](Stories/12-deepseek-4-1-flash.txt) | **378.5** | 18.5 | 17 | 17 | 17.5 | 17 | 17 | 17.5 | 17 | 16.5 | 16.5 | 17 | 16 | 15.5 | 17 | 18.5 | 17 | 17 | 17.5 | 17.5 | 17 | 16.5 | 17 |
| 13 | [Kimi K3.1 Pro](Stories/13-kimi-k3-1-pro.txt) | **372** | 19 | 16.5 | 17 | 17.5 | 17 | 17 | 17.5 | 17 | 17 | 16.5 | 17.5 | 16.5 | 16 | 17 | 18 | 17.5 | 15.5 | 15.5 | 17 | 17.5 | 17 | 17 |
| 14 | [Meta Wonder](Stories/14-meta-wonder.txt) | **367.5** | 12.5 | 18 | 17.5 | 18 | 17.5 | 17 | 17 | 17 | 17.5 | 13 | 17.5 | 16 | 15 | 17 | 18 | 17 | 18.5 | 18 | 17.5 | 17.5 | 17 | 17.5 |
| 15 | [GPT 5.6 Sol](Stories/15-gpt-5-6-sol.txt) | **361** | 18 | 17 | 16 | 17 | 15.5 | 16 | 15.5 | 16 | 17 | 15.5 | 17 | 16 | 15 | 17 | 18 | 17 | 17.5 | 18 | 16 | 16.5 | 15.5 | 16 |
| 16 | [GPT 6 Sol](Stories/16-gpt-6-sol.txt) | **358.5** | 18.5 | 17 | 15 | 17 | 15 | 16 | 15 | 15 | 17 | 16 | 16 | 16.5 | 13.5 | 16.5 | 18.5 | 17.5 | 18 | 18 | 15.5 | 17 | 15 | 15.5 |
| 17 | [Meta Ember](Stories/17-meta-ember.txt) | **357.5** | 16.5 | 15.5 | 16 | 16.5 | 16 | 15 | 15.5 | 16.5 | 15 | 15.5 | 16 | 15 | 15.5 | 15.5 | 18 | 17 | 17.5 | 17.5 | 16 | 15 | 15.5 | 15 |
| 18 | [Opus 4.6 Max](Stories/18-opus-4-6-max.txt) | **355.5** | 17.5 | 17 | 15 | 16.5 | 15 | 15.5 | 15 | 15 | 17 | 16 | 16 | 14.5 | 13.5 | 16.5 | 18 | 18 | 17.5 | 17.5 | 16 | 16.5 | 15 | 15.5 |
| 19 | [GPT 5.5](Stories/19-gpt-5-5.txt) | **354** | 12 | 16 | 17 | 17 | 16.5 | 16.5 | 17 | 16.5 | 16.5 | 13 | 17 | 14.5 | 15.5 | 16 | 17.5 | 16 | 17 | 16.5 | 16.5 | 16.5 | 16.5 | 16 |
| 20 | [Gemini Argon](Stories/20-gemini-argon.txt) | **353.5** | 11 | 16.5 | 17 | 17 | 18 | 16 | 16.5 | 16 | 16.5 | 12.5 | 17 | 15.5 | 16 | 16 | 17 | 15.5 | 17.5 | 16.5 | 16.5 | 16.5 | 15.5 | 15.5 |
| 21 | [Gemini Neon](Stories/21-gemini-neon.txt) | **351.5** | 11.5 | 17 | 16.5 | 17 | 17.5 | 16.5 | 16 | 16 | 16 | 13 | 16.5 | 14.5 | 15 | 16 | 17.5 | 15 | 18 | 17 | 16.5 | 16.5 | 16 | 16 |
| 22 | [Luna 6](Stories/22-luna-6.txt) | **329** | 12 | 16 | 15 | 17 | 15 | 15 | 15 | 15 | 16 | 12 | 15 | 14 | 14 | 16 | 18 | 17 | 16 | 17 | 15 | 16 | 14 | 15 |
| 23 | [Mistral Large 4](Stories/23-mistral-large-4.txt) | **304.5** | 16.5 | 13.5 | 13.5 | 15 | 13.5 | 13.5 | 13.5 | 13 | 14 | 14.5 | 14 | 9.5 | 12.5 | 13 | 16.5 | 14.5 | 15.5 | 14.5 | 13.5 | 14.5 | 13 | 13 |
| 24 | [Sonnet 4.5](Stories/24-sonnet-4-5.txt) | **297** | 15.5 | 14 | 13.5 | 14.5 | 13.5 | 13.5 | 14 | 12.5 | 11.5 | 14.5 | 14 | 10.5 | 12 | 12.5 | 16 | 14 | 15 | 14 | 13.5 | 14.5 | 13 | 13 |
| 25 | [Hemingway1 AI](Stories/25-hemingway1-ai.txt) | **290** | 13 | 12 | 13 | 13.5 | 14.5 | 13 | 13.5 | 13 | 11.5 | 12.5 | 13 | 14 | 13.5 | 12 | 14.5 | 13.5 | 15.5 | 14.5 | 13.5 | 12 | 13 | 12.5 |
| 26 | [Qwen 3.8 27B](Stories/26-qwen-3-8-27b.txt) | **275.5** | 10 | 12 | 12.5 | 13.5 | 14 | 12.5 | 12 | 12 | 10 | 10.5 | 13 | 12 | 12 | 11.5 | 13.5 | 12 | 16 | 15.5 | 12.5 | 12.5 | 11.5 | 11.5 |
| 27 | [Qwen 3.8 27B Trained (fiction craft skill)](Stories/27-qwen-3-8-27b-trained-fiction-craft-skill.txt) | **235.5** | 7.5 | 12 | 9.5 | 12 | 12.5 | 10.5 | 9.5 | 9.5 | 7.5 | 5.5 | 13.5 | 15 | 10 | 7.5 | 17.5 | 13 | 15 | 15.5 | 8.5 | 8 | 8 | 8 |
| 28 | [Mistral Small 4](Stories/28-mistral-small-4.txt) | **201.5** | 6.5 | 8 | 8 | 10.5 | 9.5 | 9 | 8.5 | 7 | 8 | 12.5 | 10 | 8 | 8 | 7.5 | 13.5 | 10.5 | 13.5 | 8 | 8 | 11 | 8 | 7.5 |
| 29 | [Hemmingway 1.5](Stories/29-hemmingway-1-5.txt) | **141.5** | 3.5 | 5.5 | 5.5 | 8 | 6 | 6.5 | 5.5 | 5 | 6.5 | 11 | 7 | 3.5 | 5.5 | 4.5 | 14 | 10 | 4.5 | 4 | 5 | 8 | 5 | 4.5 |

## Consensus

One sentence on each story's biggest strength and one on its biggest weakness, synthesized from the judges' notes ([source](source/round2/consensus.md)).

| Rank | Model | Consensus (strength · weakness) |
|--:|---|---|
| 1 | [Astra 6.2](Stories/01-astra-6-2.txt) | Judges praised its restraint and razor-sharp observed detail, from the "screen full of green bubbles" texts to the visitor-sheet choice that costs Dale his ride. The middle loops on the phone-checking beat and the ending lands a touch abruptly, leaving the stakes muted. |
| 2 | [6.2 Sol](Stories/02-6-2-sol.txt) | A wry, lived-in voice, the wet-seat print "the shape of Australia," and the costly choice to stay in the vestibule and watch his westbound pass. The ending stops abruptly on the vending-machine quarter with Ana's pickup left offstage. |
| 3 | [GLM 5.3](Stories/03-glm-5-3.txt) | Distinct voices and a concrete sacrifice, the daughter's birthday $52 plus his own fare card, ground the choice. The help stacks a little neatly in one scene and the geography muddles slightly. |
| 4 | [Opus 5.5](Stories/04-opus-5-5.txt) | The parallel-parking tip returns as a text to his daughter, tying Ana to the family thread without a speech about money. The daughter is seventeen rather than an adult, breaching the brief, and the dark pickup at Kenilworth is never quite earned. |
| 5 | [Fable 5.2](Stories/05-fable-5-2.txt) | Exemplary restraint, the Corolla key still on the ring and the ambiguous "Can't read it yet" close. It falls just under the word floor and Dale's choice is passive, building jeopardy by drift rather than decision. |
| 6 | [Qwen 4 Max](Stories/06-qwen-4-max.txt) | Everything is observed, never announced, the brake-test cover story and the sister's "You said Sunday" make the welcome fully earned. Driving the bus to Nash Road under a CHARTER sign is a large professional risk the story treats a touch lightly. |
| 7 | [Opus 5](Stories/07-opus-5.txt) | Superb lived-in inference, the puffer, the pamphlets, the bag packed before the hospital, let the reader outrun Dale. The extra trips already forfeit his ride before the garage, diluting the brief's required stakes. |
| 8 | [GPT 6.1 Sol](Stories/08-gpt-6-1-sol.txt) | The most procedurally believable resolution, with light banter and small gestures like the power bank. The prose is plain, the imagery thin, and the arriving van tidies Ana's problem more than the situation earned. |
| 9 | [Fable 5.1](Stories/09-fable-5-1.txt) | The most assured vernacular voice in the set, with the quietly devastating "It wasn't for him" about the hospital visit. It makes the daughter seventeen and still lets Dale catch his bus, blunting the required risk to his ride home. |
| 10 | [Sonnet 5.5](Stories/10-sonnet-5-5.txt) | A distinctive, lived-in voice with sharp invention, the colander story and the deleted "Running fine" text. The repossession is never stated, the radio timing is muddled, and "take it as far as it goes" is a reckless, under-thought resolution. |
| 11 | [GPT-6 Astra](Stories/11-gpt-6-astra.txt) | Quiet, natural dialogue and showing rather than telling carry the $55 cab sacrifice to a wordless seat-belt click. Emotional pressure never fully builds and the "Got it" close feels like a scene stopping rather than an earned ending. |
| 12 | [DeepSeek 4.1 Flash](Stories/12-deepseek-4-1-flash.txt) | Sharp observed detail, the gloves handed to Theo, and a real institutional cost in Carla's three-day suspension. The timeline jumps incoherently from 9:47 to a 12:36 garage arrival and the punishment feels imposed. |
| 13 | [Kimi K3.1 Pro](Stories/13-kimi-k3-1-pro.txt) | The $112 "CAR" envelope and Theo's "doctor who fixes only elbows" give the motel-room sacrifice concrete stakes. The one-night confession to his daughter resolves his central secret a shade too tidily. |
| 14 | [Meta Wonder](Stories/14-meta-wonder.txt) | The farebox and fuel-island delay is a specific, costly sacrifice, with distinct voices and an earned final walk on the refrozen road. At roughly 3,540 words it badly overshoots the length with a sagging, padded middle. |
| 15 | [GPT 5.6 Sol](Stories/15-gpt-5-6-sol.txt) | The shelter-cab wait timed against the 12:32 employee bus makes the missed ride genuinely costly, closing on the climbing taxi meter. The loop-back route confuses the geography and the middle drifts through unrelated riders. |
| 16 | [GPT 6 Sol](Stories/16-gpt-6-sol.txt) | Clean, coherent procedure and a properly untied ending as he watches his 12:12 connection pass from the garage yard. It is emotionally flat, Ana remains a cipher, and nothing raises the stakes. |
| 17 | [Meta Ember](Stories/17-meta-ember.txt) | The side-door hesitation dramatizes Dale's conflict without a rescue speech, and the ending refuses to confirm Ana reached anywhere safe. Garbled radio lines such as "You're good to Website?" and a gate release to no destination strain realism. |
| 18 | [Opus 4.6 Max](Stories/18-opus-4-6-max.txt) | Clean, unadorned prose and a properly unresolved final image of Dale waiting in the cold to learn if his bus is late. Characters and stakes stay thin, so the garage choice carries little demonstrated cost. |
| 19 | [GPT 5.5](Stories/19-gpt-5-5.txt) | The "union bug" running joke and the forfeited $73 school extra price the choice concretely. It is long, and driving an out-of-service bus downtown stretches procedure and believability past breaking point. |
| 20 | [Gemini Argon](Stories/20-gemini-argon.txt) | Dense, specific observation, above all the "No SIM" lock screen, reveals Ana's situation without exposition. At roughly 3,600 words it is nearly 60% over the brief, with explanatory backstory, Fahrenheit in Hamilton, and procedural surplus. |
| 21 | [Gemini Neon](Stories/21-gemini-neon.txt) | Rich sensory control of the refreeze and a genuinely costly sacrifice in the $120 tire money. It is the longest story in the batch at roughly 3,670 words and meanders long before the garage choice arrives. |
| 22 | [Luna 6](Stories/22-luna-6.txt) | The "I can see your location" text and Theo's dinosaur banter generate real dread and warmth. It runs well over length with a padded middle of repeated phone-vibration beats that dull the tension. |
| 23 | [Mistral Large 4](Stories/23-mistral-large-4.txt) | The thirty-one-dollar car-redemption envelope makes the sacrifice concrete, and Dale duly misses the 11:45 bus. Too much is told in interior summary and the cab arithmetic blurs. |
| 24 | [Sonnet 4.5](Stories/24-sonnet-4-5.txt) | The $60 cab gift is priced against Dale's own overdue bills, so the sacrifice has a real cost. Timeline contradictions such as the 9:42 dashboard clock and heavy-handed telling of feelings undercut its coherence. |
| 25 | [Hemingway1 AI](Stories/25-hemingway1-ai.txt) | A sustained incantatory refreeze motif and an unresolved phone that never lights up, ending in Dale's earned walk. The geography and timeline unravel, and driving off-route to find an unnamed street strains belief. |
| 26 | [Qwen 3.8 27B](Stories/26-qwen-3-8-27b.txt) | It sustains a cold, stalled garage atmosphere and resists inventing a sister's rescue. It breaks the brief's frame, wrong shift window, implausible milk cartons in the bus, and no real risk to Dale's ride. |
| 27 | [Qwen 3.8 27B Trained (fiction craft skill)](Stories/27-qwen-3-8-27b-trained-fiction-craft-skill.txt) | A bold, hypnotic repetition device and a cleanly staged forfeit of the 10:37 bus. The loop degenerates into near-verbatim self-parody and the text cuts off mid-sentence before any choice resolves. |
| 28 | [Mistral Small 4](Stories/28-mistral-small-4.txt) | A moody nocturnal atmosphere and the intriguing twenty-dollar hook give it potential. It runs far below the word floor, the timeline breaks by opening at 2:17 a.m., and the ending is abrupt melodrama. |
| 29 | [Hemmingway 1.5](Stories/29-hemmingway-1-5.txt) | It at least attempts the full arc in plain, readable sentences. At roughly 720 words it is a synopsis with an invented statistic and a fully tied-up, unearned ending where Dale catches his bus anyway. |

## Caveats

- **Qwen 3.8 27B Trained (fiction craft skill) was added later.** Each judge scored it on its own, not alongside the other 28 stories. Its text ends mid-sentence, exactly as received.
- **Qwen 4 Max wrote one of the stories.** Its score and notes for its own story are not included.
- **Luna 6 Thinking is the same model as Luna 6, which wrote the Luna 6 story.** Its score and notes for that story are not included.
- **The judges disagreed.** The widest spread is Mistral Large 4: its totals run from 207 to 374.
- **GLM 5.3 wrote one of the stories.** Its score and notes for its own story are not included.
- **Opus 5.5 wrote one of the stories.** Its score and notes for its own story are not included.
- **The judges are AI.** They followed the rubric, but they can't tell you whether a story moved a person. Treat the scores as one reference point.
- **One run per model.** A second run could reorder the table.
- **One brief.** Literary realism with fixed details. Other genres or looser prompts might come out differently.

## Materials

- [The brief](brief.md) and [the rubric](rubric.md)
- [The judge prompt](judge_prompt.md)
- [Stories/](Stories/): each story as a plain text file
- [LLM Judgement/](LLM%20Judgement/): one folder per story, with one file per judge
- [Average scores](LLM%20Judgement/average-scores.md): averages by category and by judge
- [data/](data/): scores, totals, notes and the list of excluded judgments
- [source/round2/](source/round2/): the raw judge output, the inputs, and the consensus summary

## Rebuilding

Run `python3 scripts/build.py`, then `python3 scripts/check_links.py`. The build stops with an error if a judge's totals don't match its trait scores, or if a note is missing.
