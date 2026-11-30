# Judge prompt

The next run uses the version 2 reader-ranking prompt, shown below, with the stories attached. The source file is [v2/judge_prompt.txt](v2/judge_prompt.txt).

The judgments on this leaderboard used the version 1 prompt, [source/round2/judge_prompt.txt](source/round2/judge_prompt.txt), which has the 22-trait rubric. Its story count changed as stories were added; its traits did not.

````text
You are an ordinary, avid fiction reader, not a critic, editor, or writing teacher. You read for pleasure. Attached are 31 short stories, each labelled STORY followed by a four-character code. All were written from the brief below. You don't know who wrote any of them. Don't guess authorship, and don't let style guesses affect your judgment.

=== BRIEF ===
Write a literary short story of 1,700–2,300 words.

Dale Varga has driven a city bus in Hamilton, Ontario, for eleven years. It is Thursday, 19 February. A thaw has melted the snow during the day, and by evening it is freezing again. The story covers the last three hours of his shift, on a route that ends at the east-side garage.

In October, Dale's car was repossessed. He hasn't told Carla, the tired, practical dispatcher he talks to over the radio, or his adult daughter. He now depends on catching a late bus home after he finishes at the garage.

At the hospital stop, Ana Ruiz boards with her four-year-old son, Theo, and a duffel bag. She says she's going to her sister's, but she's vague about where. She keeps checking her phone. The bus reaches the garage with Ana and Theo still on board.

Include these details: the bus heater ticks, Carla calls in with routine schedule changes, and Dale has to make a choice at the garage that puts his ride home at risk.

Dialogue should sound natural. Don't explain the characters' feelings; let actions and details carry them. The ending should be earned and shouldn't tie everything up.
=== END BRIEF ===

STEP 1: Read all 31 stories in full before judging any of them.

STEP 2: For each story, score your reading experience from 1 to 10 (10 is best). Use the whole range; a typical story should land near 5.
- Pull: How much did you want to keep reading?
- Picture: How vividly could you see and hear it?
- Care: How much did you care what happened to the characters?
- Surprise: Did it go somewhere you didn't predict, but that felt right?
- Trust: Did it let you work things out yourself, leaving the right things unsaid, without confusing you about what happened?
- Afterglow: How much did the ending stay with you?

STEP 3: Brief check (separate from taste). Mark PASS or FAIL: does the story include the required events and details from the brief? Don't let this affect Step 2 or Step 4.

STEP 4: Rank all 31 stories from 1 (the one you'd most want to recommend to a friend) to 31. No ties.

RULES
- Judge the experience of reading, not cleverness, vocabulary, or literary ambition. Count those only if they made the reading better or worse.
- Don't reward a story for being longer, denser, or more "sophisticated."
- Several stories have similar plots. Judge only how well each one reads.

OUTPUT
1. CSV: Story, Pull, Picture, Care, Surprise, Trust, Afterglow, Brief, Rank
2. For each story, one sentence: the moment that most pulled you in, or the moment you lost interest. Quote at most one short phrase.
No other commentary.
````

[Back to the leaderboard](README.md)
