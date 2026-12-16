# 悬疑6篇 · Full verification

[Trial 1](1/review.md) · [Trial 2](2/review.md) · [Trial 3](3/review.md) · [Method](method.md) · [Protocol](protocol.md) · [Role costs](stages.csv) · [Blind scores](votes.csv)

## Result

**Research with reconciliation scored highest at 96.22. Full verification scored 93.22.** Five of the six judges preferred the earlier research answer. All six preferred the new answer over generated briefs alone. For the strongest single editorial review on this material, read [research trial 24](../shiqu-research/final/24.md), scored 97.00. The [strongest new run](2/review.md) scored 95.33.

We reran the same six Chinese mysteries on the updated skill in three fresh Codex trials. ChatGPT's installed instructions were updated and checked after reload. The two earlier experiments were the [generated-brief benchmark](../shiqu/README.md) and the [research and reconciliation benchmark](../shiqu-research/README.md). We reused their original outputs and measured costs. Six fresh blind judges compared all answers on the same scale. The first experiment's original planner is included as a control.

| Method | Quality /100 | Active time | Uncached input + output | Output alone | Total including cached input |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Original planner | 89.56 | 2m 09s | 59,647 | 5,716 | 743,266 |
| B · Generated specialist briefs | 86.44 | 2m 15s | 51,851 | 5,693 | 835,192 |
| D · Research and reconciliation | **96.22** | 3m 21s | 96,837 | 8,959 | 1,335,464 |
| E · Current full verification | 93.22 | 7m 48s | 179,996 | 24,894 | 2,434,972 |

Quality is a mean. Time and usage are medians per six-story review. Active time adds role durations. Median elapsed time for the new version was 8m 18s. Previous research coordinators ran in a separate batch, so there is no comparable live elapsed time for D. Against D, E took 2.33 times as much active time and 85.9% more uncached input plus output. Against B it gained 6.78 points at 3.47 times the time and tokens. [Scores by trial](summary.csv) · [Usage by trial](usage.csv)

## Why passing every check was insufficient

The [rubric](judge.md) gave all five dimensions equal weight. The current review earned 5.00/5 for fidelity, compared with 4.97 for research and reconciliation. Its largest losses were in executable advice (4.50 versus 4.86) and reader engagement (4.44 versus 4.67). The new panel reported no incompatible edits or unsupported historical claims for either of these two approaches. It did not independently flag the earlier attribution issue in D63.

**《刺马》 accounted for 1.78 of the 3.00 points lost.** It scored 83.33 against 94.00. Three judges found that the new ending asked readers to compare documents without explaining how the discrepancy bears on the opening mystery. Two others noted that the review identified a visual mix-up between a reader of a document and the deceased, yet prescribed a caption change that left the confusing image intact. See [ballot 3](ballots/3.json) and [ballot 5](ballots/5.json). The new reviews did better on 《刺宋》 and tied on 《东宫惊变》. [Per-story results](stories.csv)

For this assignment, have the editorial specialist demonstrate how the proposed final image answers the opening question and what a reader can actually see after each visual fix. Preserve independent checks for evidence and dependencies. This proposed specialist test was not part of the experiment. No new workflow rule was added.

## Cost and limits

The three new trials used 22 production turns, 541,366 uncached input plus output tokens and 7,197,591 including cache. They overlapped and took 9m 21s from first planner to last verifier. The [six judges](batch.csv) added 193,149 uncached input plus output tokens and 2,486,711 including cache. Judging overlapped production on finished trials.

All three trials exceeded the prior soft limit of 12,000 output tokens. Trials 1 and 3 also exceeded 160,000 uncached input plus output tokens. Trial 1 exceeded 480 active seconds. The first verification plus any repairs and recheck consumed 70,003, 37,651 and 66,769 uncached input plus output tokens respectively. The median cost through editing alone was already 113,227. The extra work started before verification.

Three trials and six same-model judges provide limited evidence. The workflow, planning, research, editor and specialist decisions varied. We did not independently score the new drafts before repair, so we cannot conclude that verification itself lowered quality.

## What happened during verification

All three planners chose independent verification and researched general editorial methods. Trials 1 and 3 used the information-density guidance from video-spec-builder. Trial 1 also used the visual-hierarchy guidance from audit-ui-design. Trial 2 used researched methods without a specialist skill. The [role receipts](roles.csv) contain the matching text markers and image counts. All three visual reviewers, editors and initial verifiers inspected all 13 sheets.

| Trial | Questions including recovered | First check and outcome | Panels | Active time | Elapsed | Uncached input + output |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| [1](1/review.md) | 63 including 18 | [Failed](1/audit.md), [passed after repair](1/recheck.md) | 45 | 8m 51s | 9m 21s | 212,232 |
| [2](2/review.md) | 67 including 8 | [Passed unchanged](2/audit.md) | 46 | 6m 04s | 6m 23s | 149,138 |
| [3](3/review.md) | 50 including 7 | [Failed](3/audit.md), [passed after repair](3/recheck.md) | 43 | 7m 48s | 8m 18s | 179,996 |

The specialists recorded 147 questions and the coordinators recovered 33 more. All 180 went to the editors and verifiers. Each returned version had a full recheck. The original verifiers retained the image context on the second pass. No one edited the verified text.

- **Trial 1** corrected who the messenger was ordered to fetch in 《烛影斧声》. The original instruction named 德芳. The messenger went to 晋王 instead. The verifier traced the problem to [recovered question R01](1/recovery.md). The editor also explained why another panel in 《刺宋》 would duplicate the ending. [Two paragraphs changed](1/repair.md).
- **Trial 3** promised a reveal in panel 5 of 《烛影斧声》 while panels 2 and 3 already identified the visitor. The [repair](3/repair.md) postponed the destination and name to panel 5. One paragraph changed.
- **All three** scoped 李可灼's reported speech in 《夺命红丸》 to the palace request. The [earlier research review](../shiqu-research/final/63.md) had attributed the physicians’ advice to him as well. That error was already absent in all three drafts, so the verifier gets no credit for that improvement.

## What the panel counts mean

The originals total 44. No global target was supplied. The [counts](panels.csv) come from the editorial recommendations. All three chose 6 for 《烛影斧声》, 9 for 《东宫惊变》 and 7 for 《刺马》. The differences concern whether to give the second dose in 《夺命红丸》 and the clothing evidence in 《帝后末日》 extra space, and whether two scenes in 《刺宋》 should share one panel. No changes were made to the source books.
