# How to read the comparison

[Protocol](protocol.md) · [User goal and recording constraints](goal.md) · [Rehearsal evidence](evidence.md) · [Template](template.md)

This test uses the earlier dedicated planner [A](a.txt), the current local body [B](b.txt) and the experimental verifier [C](c.txt). All teach the same current product. The engines control how to write and check the lesson. They do not change what a viewer is meant to learn.

Each of three blocks contains one new run of each version. Three seats were shared across versions. The runs could overlap and the next block could start while an earlier version was finishing. Inside a run a [planner](plan.md) defined the tests and assigned methods. A [writer](writer.md) replaced all 77 timed screen and voice pairs. An [independent specialist](reviewer.md) walked the whole draft, then the [original writer](reconcile.md) reconciled the findings. A [fresh final checker](final.md) received the frozen version and evidence. A used final independent review. B and C additionally carried the original questions forward and checked each ID under their own independent verification rules. A rejected version could be repaired once and fully rechecked. The final script for each run is exactly the last checked text.

This uses native Codex roles and a shared coordinating harness. The route, number of reviewers, static prompt blocks and cue times were held constant to exercise the verification change. This does not measure whether the planner would autonomously select that route, nor is it a fresh installation or a ChatGPT recording. The previous tutorial tests had 14 chats. Here all three conditions received a new 15th chat in front of the original 14. The previous timing and scores are not controls.

## Scoring

Two fresh [blind judges](judge.md) read each block in opposite orders. All six possible orders occur once. Each judge ranks all three pairs and scores each script on five equally weighted dimensions. The sum of five 1–5 ratings times four gives a score out of 100. Each script has two ratings. Each version appears in twelve comparisons and 36 walkthrough tasks. A preference earns one point and a tie half a point. A block win requires a strict majority of its two preferences for a given pair. Naming a winner requires taking two or more blocks against each alternative. Preferences and numerical ratings are separate judgments. The three pair judgments on one ballot share a reader and are correlated.

[Roles](roles.csv) records completed role turns from Codex receipts. A follow-up is charged the difference since the previous turn. Elapsed time spans the first planner start through the last checker response, including scheduling. Active seconds sum all role durations. Medians are per script. Uncached input plus output is the main usage measure. Output, uncached input, cached input and all tokens are separate columns. The shared parent, setup, scoring, reporting and production editing are excluded from writing costs. Judges are metered separately. The observed column records text visible in tool returns, not a guarantee of correct method use.

## Recalculation

Run `python3 -B report.py` here with Python and markdown-it-py. The script checks the role order, freeze times, hashes, findings and IDs, rubric completeness, raw ballots, walkthroughs, speech limits and Markdown tables. Run `python3 -B validate.py ../../examples/Agent-World-Tutorial-Script.md` and `python3 -B speech.py ../../examples/Agent-World-Tutorial-Script.md` for the curated file. The second estimate expands common abbreviations and hyphenated words. Neither is a timed human read.

Files named 1a.md through 3c.md are the nine frozen submissions. The matching subdirectories are process records. Their draft links are relative to the submission directory, benchmarks/verification. The original script is preserved in [before.txt](before.txt). The final production script is an editorial adaptation made after scoring. No score is assigned to it.

The judges used the same model as the writers, and no first-time viewers were observed. All three versions used similar planning inputs and shared a scaffold. An apparent win is evidence about these scripts under this route. It cannot establish general superiority or attribute a difference to a single sentence.
