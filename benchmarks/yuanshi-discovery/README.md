# Skill discovery and verification on five 《元史》 stories

[Chinese review](review.md) · [Previous review](../yuanshi-refactor/review.md) · [Plan](plan.md) · [Discovery evidence](discovery.md) · [Verification](audit.md)

**Keep the completion check. Prefer the previous review for editing.** The planner inspected plausible skills and the verifier checked the completed version on the first attempt. Three judges preferred the earlier review and one scored the pair equally. Extra discovery did not produce a higher score in this run.

## Blind comparison

| Story | Previous panels → updated | Previous quality → updated |
| --- | ---: | ---: |
| 王著刺阿合马 | 20 → 21 | 96 → 96 |
| 耶律楚材救汴梁 | 12 → 12 | 99 → 99 |
| 哈剌哈孙定宫变 | 16 → 16 | 97 → 98 |
| 张养浩赈关中 | 22 → 23 | 95 → 87 |
| 郭守敬开通惠河 | 15 → 15 | 96 → 94 |
| **Total panels and mean score** | **85 → 87** | **96.6 → 94.8** |

[Four paired scores](votes.csv) · [Five scoring dimensions](quality.csv)

The prior review scored 97.2 in its earlier comparison. The 96.6 above is that exact text rescored alongside the new review. Both reviews earned 5/5 for engagement. Fidelity dropped from 5 to 4.75, entirely in 张养浩赈关中.

**Most of the difference came from one unresolved inference.** In [story four](roles/4.md), the reviewer first questioned how a hungry customer got a stamped banknote. The reviewer then recommended omitting the separate vouchers and saying the treasury issued the note. The editor acknowledged uncertainty in panel 15 but retained “官库发的另一张钞” in panel 17. The verifier flagged it as optional. All four judges identified the same problem. That story accounted for 1.6 of the overall 1.8 points lost.

The excerpt describes stamping notes, making vouchers, distributing relief and redeeming payments. It leaves the exact handoff to this individual uncertain. The practical edit is to show the merchant accepting the stamp and identify the recurring customer as illustrative. Keep the earlier review’s caution about the note’s origin. The benchmark preserves the checked text unchanged.

The planner's selection and the verifier's timing are observable. This run does not establish which change affected quality. For the next comparison, test whether carrying each unresolved claim into a specific acceptance check keeps that uncertainty intact in the final text.

## What ran

The [original Chinese request](../yuanshi/goal.txt) asked for a verdict, panel count and practical edits for each story. The planner chose a custom workflow with one reviewer per story, a coordinating editor and a fresh verifier. This preserved the previous division of work.

- **Discovery.** The [planner](plan.md) screened 12 candidate descriptions and read audit-ui-design in full. It adapted advice about visual hierarchy and the impact of findings. It supplied the five reviewers with a common brief informed by comics and historical-source teaching resources. The five reviewers used that brief. None ran a dedicated historical-editing skill. A separate planning test successfully assigned skill-creator for a matching task. [Evidence and limitations](discovery.md)
- **Parallel work.** At most three reviewers ran together. Five reviews consumed 227.6 summed seconds in 99.6 seconds of elapsed time. The last reviewer finished 4.1 seconds before the editor started. This join is intentional. The editor needs the five reports to judge the whole set.
- **Final text.** The editor wrote a draft at 21:51:35.571 UTC, revised it at 21:51:55.919 and finished at 21:52:00.289. The coordinator [froze a copy](freeze.txt) at 21:52:02.776. The verifier started at 21:52:07.100, **6.811 seconds after completion**. Its [full text read](handoffs.csv) and the [digest it reported](audit.md) match the delivered review. It passed on the first check.

The reusable [skill](engine.txt) tells the coordinator to await completion and verify a fixed copy. For this run a separate [benchmark helper](freeze.py) required completed receipts and made the copy read-only. The helper is local to this test. A future chat still depends on the coordinator following the instruction.

## Time and tokens

| Production measure | Previous | Updated | Change |
| --- | ---: | ---: | ---: |
| Native turns | 9 | 8 | −1 |
| Elapsed seconds | 336.601 | 332.092 | −1.3% |
| Summed role seconds | 388.556 | 445.384 | +14.6% |
| Uncached input | 111,906 | 112,597 | +691 |
| Output | 18,557 | 21,936 | +3,379 |
| Uncached input + output | 130,463 | 134,533 | +3.1% |
| Cached input | 1,868,180 | 1,861,768 | −6,412 |
| Total including cache | 1,998,643 | 1,996,301 | −0.1% |

| Stage | Prior seconds | New seconds | Prior uncached input + output | New uncached input + output |
| --- | ---: | ---: | ---: | ---: |
| Planner | 36.0 | 70.9 | 13,781 | 19,880 |
| Story reviewers | 75.3 | 99.6 | 35,599 | 48,757 |
| Editor | 83.3 | 92.4 | 31,204 | 40,461 |
| Verification including retries | 141.9 | 54.3 | 49,879 | 25,435 |

Through editing, the updated run took 66.8 seconds longer and used 28,514 extra uncached input plus output tokens. The longer reviewer reports and editor turn accounted for 22,415 of those tokens. Verification saved 24,444. The previous run includes its invalidated check and time between checks. Stage durations include parallel work and omit gaps between stages. The small overall time difference says little about the speed of discovery itself.

## How to check the result

The [protocol](protocol.md) fixed a single paired comparison with no quality retries. The run used native Codex agents and the same model, effort, [input hashes](inputs.sha256), source excerpts, 104 paintings and 5,500-character editorial limit. No installed ChatGPT app session was involved. Four fresh judges each evaluated both full reviews against the original works using the [same rubric](judge.md). Two saw each order. The five 1–5 scores per story were summed and multiplied by four, then averaged across stories and judges. Different panels can score the same text differently. Compare both reviews within this panel. These are model judgments, with no direct reader trial.

The [role receipts](roles.csv) report per-turn usage. Elapsed time spans the start of planning to the final verifier's completion. Excluded from production are preparation, the parent coordinator, separate discovery test and quality judging. The [usage report](usage.csv) lists judging separately. Token counts do not measure billed cost.

Run `python3 -B test_freeze.py` in this directory for the handoff tests and `python3 -B report.py` to check the receipts, timing, review hash, anonymous read order and [panel arithmetic](edits.csv) and regenerate the comparison. The [paired scores](scores.csv) and [individual ballots](ballots/) are preserved.
