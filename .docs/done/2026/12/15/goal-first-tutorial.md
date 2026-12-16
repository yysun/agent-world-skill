# Let beginners try Agent World with a goal first

## Summary

The [14:45 tutorial](../../../../../examples/Agent-World-Tutorial-Script.md) now opens with a shop owner about to promise half off everything. Viewers fix the sign with a goal alone, then learn when to choose the steps themselves. The starter, ten named workflows, custom review and three practice exercises each use a fresh chat. Practice answers stay hidden until the viewer makes a prediction.

## Verification

The checksum below identifies the script before the move to `examples/`. Only relative links changed during the move.

In the [nine-script benchmark](../../../../../benchmarks/verification/README.md), six blind AI judges preferred the current skill over the experimental verifier 6–0 and split 3–3 against the earlier planner. No version met the overall win rule. We kept the current skill. [Run 3B](../../../../../benchmarks/verification/3b.md) won all four comparisons in its block and scored 96/100, breaking a tie with 1A on wins. The score applies to the draft. A fresh verifier checked the final edit separately.

<details>
<summary>Full independent verification of the edited script</summary>

PASS

SHA-256 `3c30af3e8dfab0cc773a3730be64b88f076e9e8b957e61b035577af31f92e15d`

## Acceptance tests

1. Both requested validators passed. validate.py counted 77 rewritten pairs, 15 preserved prompts, 1,572 words and zero errors against the scaffold. speech.py reported 1,584 spoken units. Independent timing found 77 contiguous cues through 885 seconds, 867 available after holds. Peak at 05:40 and 07:55 is 23 words in 11 seconds, 125.5 wpm. Recording notes assign the same narration column to speech and captions.
2. At 00:12 the Friday plate exposes both errors. At 00:36 a second reader checks the writer. Both setup routes and Installed match evidence.md, “Starter and setup.” Its 14 numbered rows sum to 48 helpers. The notes allow changed results and 07:21 allows another specialist.
3. The 02:00 block matches goal.md including “Draft only.” No roles prescribed. At 02:24 verify plan, helpers and checks on the take. At 02:37 check mugs only, 50%, this Saturday and draft status. See W2 and E4.
4. Independently traced all 15 chapters through New chat, @agent, agent world under Skills, paste, Send and Subagents in order. Prompt comparison passed validate.py. Against evidence.md rows 01–14 the checks cover invitation under 20 words, six servings, $64 reduced to $60, lake at $280 and two hours, weekday care, two-sentence Orders path, grocery order, buyer rebuttal, four distinct activities ending 30 minutes early, timing three stages, approved sign, reversible checkout recommendation, both receipt risks and beta CSV scope. Starter above. Recovery below.
5. At 02:48 organizer hands facts to writer. At 03:37 unsent Sunday picnic retains the stop rule. Chats 02–10 respectively trace dependent steps, separate risks, source plus analysis, identical questions, one routed specialist, stage labels, rebuttal, merged days and chosen next question. Each named prompt has an observable check in test 4. Chat 11 deliberately plants the error at 10:45 and follows rejection through revision and approval, consistent with evidence.md row 11.
6. The four silent captionless windows match goal.md exactly. After the opening three seconds of silence comes the plate. Each practice asks before five seconds of silence, then explains the returning speaker, delivery and privacy, or unsupported audience and omitted format at 11:51, 12:36 and 13:21.

## Editorial questions

- W1. “We used an existing installation” at 01:00 matches evidence.md opening. Access varies. First installation remains untested.
- W2. “Awaiting ChatGPT rehearsal” at 02:00 and conditional panel checks fit starter.md scope. The plan is checked when filmed.
- W3. At 03:15 completion comes from Done and handoff from the reply. At 08:51 three completions accompany four reported replies, matching evidence.md row 08 and its panel limits.
- W4. Practice masks precede Copy and persist through all three holds. Only task facts and questions remain. No labels or emphasis reveal decisions before the goal.md deadlines.
- W5. “Participation unverified” at 14:20 respects evidence.md’s limit on names. Unavailable required helpers stop the task.
- R1. Chat 07 first occurrences yield milk, bread, apples. “The order is wrong” at 08:18 infers no cause.
- R2. At 14:20 omitted text triggers a complete fresh retry. Unavailable helpers and missing evidence have separate outcomes per W5.
- R3. “Find both concerns in the combined reply” at 12:36 works with evidence.md row 13 alone. Duplicate delivery is labeled as an example.
- R4. Counting CSV as three gives 22 and 24 units in 12 seconds at 13:21 and 13:33, both below 27.
- E1. “Shelter unknown” at 05:06 follows Chat 03’s forecast alone. Indoor food and seating remain conditional per evidence.md row 03.
- E2. At 11:40, 12:25 and 13:10 the Paste shortcut and Send remain visible outside the text mask. Questions ask who, what risks and whether to approve without giving verdicts.
- E3. Chats 11 and 14 explicitly require APPROVE on the latest draft. At 11:06–11:30 and 13:33 missing approval or changed words hold the unpublished draft for review.
- E4. The separate “Codex example” at 02:37 reproduces starter.md’s two lines. The ChatGPT take gets its own comparison.

No material defects. This verifies the script only. First installation and the starter in ChatGPT still need live checks.

</details>

## Notes

- The benchmark fixed the sequence of roles. In the separate [Codex starter test](../../../../../benchmarks/verification/starter.md), the planner chose a direct handoff from a copywriter to a checker without the user naming either role.
- The [ChatGPT rehearsal](../../../../../benchmarks/Agent-World-Tutorial-Rehearsal.md) covered the 14 original prompts on an existing installation. Before recording, walk through setup on a first-time account and run the starter in a fresh ChatGPT chat. Check the actual plan, completed helpers, product, discount and day before matching narration and captions to the take.
- The tutorial work left the installed skill and video files unchanged. The [independent review](../../../../../benchmarks/verification/editorial-check.md) above is the final verification available for this edit. No separate RPD verification report was issued.
