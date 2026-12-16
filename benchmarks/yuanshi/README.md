# Independent verification on five illustrated 《元史》 stories

**The new review won all three blind comparisons. The verifier passed it unchanged.** Its measured contribution was a separate check of all 104 illustrations, claims and edit instructions at the cost of 54 seconds and 23,553 uncached tokens. The new review's quality advantage was already present before verification.

[Read the new Chinese review](review.md) · [Original review](original.md) · [Independent findings](audit.md) · [Planner's decisions](roles/plan.md)

## One run, three checkpoints

| Checkpoint | Blind quality /100 | Elapsed time | Uncached input + output | Output | Total including cache |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Archived review | 89.33 | 3m 40s | 243,049 | 15,907 | 4,367,340 |
| B · Reconciled draft | 96.27 | 3m 46s | 89,642 | 13,468 | 1,487,736 |
| C · Delivered after verification | 96.27 | 4m 40s | 113,195 | 15,807 | 1,788,343 |
| C minus B · Verification alone | 0 | +54s | +23,553 | +2,339 | +300,607 |

B and C are byte-identical. They share a single score. The independent verifier took 49.1 seconds, plus 5 seconds to dispatch. That increased elapsed time by 24% and uncached tokens by 26% over B. It found no blocking defects and offered one optional continuity suggestion about the merchant's clothing. We preserved the exact checked text.

The complete rerun took one minute longer than A and used 53% fewer uncached tokens. The original parent carried the earlier production conversation, opened large HTML files, prepared image sheets and synthesized the review. Its own turn consumed 165,605 uncached tokens. The rerun started fresh and used prepared input views. It also changed the division of work. The token reduction cannot be credited to verification. The clean comparison for that decision is C minus B.

## What the judges preferred

| Story | Existing panels | Earlier recommendation | New recommendation | Earlier score | New score |
| --- | ---: | ---: | ---: | ---: | ---: |
| 王著刺阿合马 | 24 | 20 | 19 | 89.33 | 96.00 |
| 耶律楚材救汴梁 | 16 | 10 | 11 | 90.67 | 100.00 |
| 哈剌哈孙定宫变 | 20 | 16 | 17 | 89.33 | 93.33 |
| 张养浩赈关中 | 24 | 20 | 20 | 84.00 | 97.33 |
| 郭守敬开通惠河 | 20 | 14 | 13 | 93.33 | 94.67 |
| **Total / mean** | **104** | **80** | **80** | **89.33** | **96.27** |

Both recommendations yield 80 panels. The new plan removes six and saves eighteen through mergers. The [edit ledger](edits.csv) records every operation. The largest gain was in 张养浩. The new review distinguishes the old notes held by the treasury from the customer's own note and treats the recurring customer as an illustration of the policy.

The [blind judges](votes.csv) scored historical fidelity 4.47 → 5.00, comprehension 4.27 → 4.73, engagement 5.00 → 5.00, sequencing 4.33 → 4.73 and execution 4.27 → 4.60. Each dimension is out of five. Two judges still wanted the review to address the mismatch between the scene and the caption in 王著 panel 23 and explain the second gate movement in 郭守敬. All three saw room to clarify the political stakes in 哈剌哈孙. A source and consistency check can pass while readers still have questions.

**Practical decision.** Keep the check selective. It is valuable when an erroneous count, unsupported claim or broken dependency would force expensive rework. For this run it provided assurance only. In a [separate controlled test](probe.md), a fresh verifier caught both a planted count error and a misattributed statistic, then passed the restored text. That test was excluded from the review scores and costs.

## Method and limits

- The same [goal](goal.txt) and the five original illustrated HTML works were used in Codex. All role receipts show the same model and effort. This was one repeat of an archived session. The [original instructions](before.txt) and [updated instructions](after.txt) are saved here.
- Previously three reviewers each covered all five stories. This time the planner selected five story owners and a coordinating editor. Each saw their own captions and illustration sheet before reading the ending and historical appendix. The editor inspected all five sheets and reconciled the recommendations. The planner reserved a fresh check for numbering, lost clues and attribution. A separate verifier received the full draft, original material and [checks](check.md) without the contributors' reports. There were eight production turns. Original artwork and captions were unchanged.
- The [protocol](protocol.md) preceded dispatch. The final instruction wording clarified the handoff, delivery and failed-check rules after planning. The planner's decision rule stayed unchanged. The editor used the updated text. A reviewer can see only what the supplied images and excerpts establish. No historical fact-check beyond them is implied.
- Three fresh [judges](judge.md) each saw both unique texts, with the first position reversed for the second judge. Paths and the original process introduction were removed. They scored each story on five equally weighted 1–5 dimensions. The mean sum times four gives quality out of 100. Three sessions of the same model reviewed the same material. Scores are near the ceiling. Similar wording may influence them. Human preference remains untested.
- Elapsed time spans first role start to last completion including dispatch and queueing. Archived parent time includes waits for children. Summing overlapping role times gives 370.5s for A, 302.2s for B and 351.3s for C. With all five workers starting together the idealized C duration would be 218.3s, assuming unchanged role times and zero dispatch delay. We had three simultaneous worker slots. Only measured elapsed times appear in the comparison.
- Token totals use per-turn differences in cumulative receipts. Uncached means input less cached input plus output. The old parent's earlier story creation was subtracted. For the rerun, input preparation, dispatching harness, independent judging and controls are excluded. The three judges separately used 78,533 uncached tokens and 759,808 including cache. [Role measurements](roles.csv) · [Costs](usage.csv) · [Story scores](scores.csv) · [Means](quality.csv).

## Reproduce the calculations

Run `python3 counts.py` and `python3 -B report.py` from this directory. Use `shasum -a 256 -c checksums.txt` to verify the frozen results. Calculations use saved role receipts and [ballots](ballots/). The private books and generated input sheets remain outside the repository. To verify them locally, run `prepare.cjs` from the story workspace with the original HTML folder and an empty output directory named `inputs` under a working directory. It requires the existing @napi-rs/canvas dependency. Run `python3 -B blind.py WORK` in this directory to reconstruct the anonymous copies, then `python3 -B report.py WORK HTML_FOLDER` to check the files against [input hashes](inputs.sha256).
