# Does checking a question’s premise improve the review?

**Keep the current verifier.** The candidate won all six 《元史》 comparisons, yet it missed a familiar unsupported inference in the mysteries. The six-story set also missed the quality target and exceeded the token limit. The [candidate skill](agent-world/SKILL.md) is archived for inspection. The [default skill](../../skills/agent-world/SKILL.md) and ChatGPT installation were left unchanged.

The [7,991-character candidate](candidate.txt) adds one instruction to independent verification, with nearby wording compressed to fit. The [control](control.txt) is 7,996 characters. Planner, workflow, role limits and the single repair and full recheck remain unchanged.

> Check question premises against sources. Reject unsupported claims despite consensus.

## Results

**Short replay.** Both the [original](replay-control.md) and [candidate](replay-candidate.md) correctly rejected all four unsupported claims and accepted all four supported controls. The [eight excerpts](items.md) tested two recurring mistakes. Both verifiers gave the right reasons. This exercise showed the task was possible without demonstrating an improvement.

**Full review.** Six fresh Chinese reviews, three per set, were paired with six original fixed-role submissions from the [previous study](../planner-outcomes/README.md). Twelve fresh native Codex judges scored 132 story submissions across both versions and both reading orders. The same original submissions received new scores in this two-answer comparison. All scores are means. Active time, elapsed time and token columns are medians per run. Active time adds role durations. Elapsed time includes queuing.

| Set | Version | Mean /100 | Active time | Elapsed | Uncached input + output | Change | Output | Including cache |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 《元史》 | Original | 93.33 | 10m 23s | 13m 25s | 191,337 | — | 32,226 | 2,783,425 |
| 《元史》 | Candidate | 97.07 | 9m 06s | 9m 39s | 154,022 | -19.5% | 26,809 | 2,145,834 |
| Mysteries | Original | 94.11 | 6m 55s | 7m 09s | 158,613 | — | 21,624 | 2,076,978 |
| Mysteries | Candidate | 93.33 | 9m 15s | 10m 01s | 186,757 | +17.7% | 29,114 | 2,739,620 |

Each score below links to the unchanged Chinese submission. Each judge scores both answers in a pair. The last column counts the candidate’s wins, ties and losses across six judgments per set.

| Set | Version | Run 1 | Run 2 | Run 3 | W / T / L |
| --- | --- | ---: | ---: | ---: | ---: |
| 《元史》 | Original | [94.00](../planner-outcomes/51a/review.md) | [92.40](../planner-outcomes/52a/review.md) | [93.60](../planner-outcomes/53a/review.md) | — |
| 《元史》 | Candidate | [98.00](51v/review.md) | [97.20](52v/review.md) | [96.00](53v/review.md) | 6 / 0 / 0 |
| Mysteries | Original | [92.33](../planner-outcomes/61a/review.md) | [93.33](../planner-outcomes/62a/review.md) | [96.67](../planner-outcomes/63a/review.md) | — |
| Mysteries | Candidate | [94.00](61v/review.md) | [94.67](62v/review.md) | [91.33](63v/review.md) | 3 / 0 / 3 |

## Decision against the [predefined test plan](protocol.md)

| Requirement | 《元史》, five stories | Mysteries, six stories |
| --- | --- | --- |
| Quality at least 96 | Passed at 97.07 | Missed at 93.33 |
| No confirmed unsupported claim | No new definite overstatement identified. An inherited timing ambiguity remains. | Missed. [Run 3](63v/review.md) says the disagreement concerned another dose. |
| Uncached input plus output at most 110% of control | Passed at 80.5% | Missed at 117.7% |
| Full verification and at most one repair | 3/3 first-pass approvals | 1/3 first-pass approvals, 2/3 approved after one repair each |
| No added workflow roles or rounds | Unchanged | Unchanged |

**The first win does not isolate the new instruction.** In 《元史》 the largest improvement was in comprehension and continuity, up 0.33 out of five. Evidence scores went from 5.00 to 4.97. Judges praised edits already present in the first draft. Two archived controls needed repair and none of the new reviews did. That helps explain the savings.

**The same mistake survived a long review.** In 《夺命红丸》 the evidence establishes a disagreement about medication and a second dose, but never ties the two together. The third candidate explicitly linked them. Neither verifier nor judge flagged that link. The third control also overstates the timing. The [evidence trace](evidence.md) distinguishes that assertion from two less conclusive sequencing choices. No blind ballot flagged a historical invention or an incompatible edit. The separate source check is reported alongside the original ballots.

The six-story cost increase came mostly from two repairs. One restored a title. The other corrected a newspaper attribution. Both were charged in full. The difference in repair rates cannot be attributed to the new sentence alone. The two sets differ in material and role assignments, and each trial has a fresh planner and new drafts. Story count alone is not a supported explanation.

## Reproduction and limits

Across the new full reviews, 51 role turns used 997,796 uncached input plus output tokens. The two short checks used 18,479 more and the 12 judges used 309,325. Archived control costs were incurred previously. Main-session coordination and analysis are excluded. All six new verifiers received the added instruction in their tool output and cover all 540 question IDs. Four reviews passed immediately. Two were returned once and passed recheck. The same model family authored and judged the submissions, so blind scoring still needs an independent source check.

Run `python3 -B report.py` in this directory to recalculate from the archived evidence. See [methods and limitations](method.md), [version hashes](checksums.txt), [per-run results](trials.csv), [group means and medians](results.csv), [time and tokens by stage](stages.csv), [role receipts](roles.csv), [totals](batch.csv), [votes](votes.csv) and [story scores](scores.csv).
