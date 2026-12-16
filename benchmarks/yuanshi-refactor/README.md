# Refactored Agent World on five 《元史》 stories

**The new review scored 97.2 against 95.4. All four blind judges ranked it higher.** The planner recovered the previous division of work and supplied useful editorial instructions. The strongest gain was in distinguishing evidence from inference. Pacing slipped. A premature handoff on my part forced a second verification and raised the measured cost.

[Chinese review](review.md) · [Previous review](../yuanshi/review.md) · [Planner brief](plan.md) · [Final verification](recheck.md) · [Run protocol](protocol.md)

## Quality by story

| Story | Source panels | Previous → new panels | Previous → new score | What changed |
| --- | ---: | ---: | ---: | --- |
| 王著刺阿合马 | 24 | 19 → 20 | 97 → 93 | The two fallen figures are easier to tell apart. Three judges flagged the decision to squeeze the capture in panel 22 into the execution and last words in 23. |
| 耶律楚材救汴梁 | 16 | 11 → 12 | 95 → 97 | Opening on the people under the eaves establishes the stakes. The revised ending avoids treating arrows in the general siege rule as evidence for this specific siege. |
| 哈剌哈孙定宫变 | 20 | 17 → 16 | 100 → 100 | Both preserve the reversal when the court celebrates and a rider appears outside the city. |
| 张养浩赈关中 | 24 | 20 → 22 | 89 → 96 | Panels 15–18 separate vouchers from stamped notes and remove a claim about how one customer obtained a note. The visual transition still needs care. |
| 郭守敬开通惠河 | 20 | 13 → 15 | 96 → 100 | Panel 10 limits the opposing arrows to the shared canal segment. The upstream route gets breathing room. |
| **Total panels and mean score** | **104** | **80 → 85** | **95.4 → 97.2** | Three improvements, one tie, one decline. |

The [edit ledger](edits.csv) accounts for five deletions, fourteen merges and one reorder. In the [five scoring dimensions](quality.csv), source fidelity rose from 4.55 to 5.00 and visual sequence fell from 4.90 to 4.65. The recommended follow-up for 王著 is to keep the final speech clear of secondary names and capture details. We left the scored reviews untouched.

Four fresh Codex judges each read the original materials and both complete anonymous answers. Two saw each order. The [ballots](ballots/) use the same [rubric](judge.md) as the previous test. Each story has five equally weighted 1–5 scores. Multiply their sum by four, then average across five stories and four judges. The [four paired margins](votes.csv) were +0.8, +1.6, +3.2 and +1.6. The previous answer's earlier 96.27 came from different judges and a different pairing. One run per version with same-model judges offers limited evidence about repeatability or human readers.

## What the planner selected

The [goal](../yuanshi/goal.txt) asked for a judgment, a panel count and practical changes for each story. The [planner](plan.md) treated these as interdependent decisions. It gave each story one owner and asked all five owners to apply three specialties.

| Specialty inferred from the goal | Test actually applied |
| --- | --- |
| Editing for general readers | Read the captions and paintings before the endnotes. Record the first point of confusion or interest. The [汴梁 review](roles/2.md) says the opening flag creates an expectation the siege never resolves. |
| Sequential art and pacing | Remove a panel mentally and reread the join. The [宫变 review](roles/3.md) keeps the courtiers smiling in panel 16 so readers can briefly share their mistaken conclusion. |
| Historical source checking | Compare inferences with supplied excerpts. The [赈关中 review](roles/4.md) distinguishes stamped banknotes from relief vouchers and flags the undocumented handoff. |

The goal made the priorities clear enough to proceed without a question. This tests automatic selection only. It leaves the planner's handling of ambiguous priorities and mid-run additions untested.

**Skill discovery remains only partly verified.** The planner read Agent World, reported no dedicated match in the visible catalog and made four web calls including a retry. Its temporary brief cites three editorial and comics resources. The queries concerned general methods. The historical check used the supplied excerpts. No production role opened a separate installed specialist skill. The records show no inspection of plausible candidate files, so the catalog-gap claim remains unproven. [All five reviewers](reader-order.csv) read the same brief and their own captions, opened their sheet, wrote a first impression, then read their notes. Those observations support use of the brief.

## How the workflows combined

The planner chose `custom-dag`. Its first part matches `orchestrator-worker` with five story owners, up to three active at once. A single editor received all five reports, captions, sources and sheets. A separate verifier received the goal, [tests](check.md), source material and candidate, with no earlier recommendations. The plan reserved a return path for defects. The [previous plan](../yuanshi/roles/plan.md) used essentially the same stages. This repeat shows the refactored planner could reconstruct the route. It cannot isolate the effect of a different workflow.

## Cost and the handoff error

| Production measure | Previous | Refactored | Difference |
| --- | ---: | ---: | ---: |
| Native role turns | 8 | 9 | +1 |
| Elapsed seconds | 280.063 | 336.601 | +20.2% |
| Summed role seconds | 351.310 | 388.556 | +10.6% |
| Uncached input | 97,388 | 111,906 | +14.9% |
| Output | 15,807 | 18,557 | +17.4% |
| Uncached input plus output | 113,195 | 130,463 | +15.3% |
| Cached input | 1,675,148 | 1,868,180 | +11.5% |
| Total including cache | 1,788,343 | 1,998,643 | +11.8% |

I launched the verifier while the editor was finishing. The [read records](handoffs.csv) show the verifier received the [earlier text](early.md) at 21:42:13.650 UTC. The editor updated three passages at 21:42:17.040. I discarded the [first pass](audit.md) and had the same independent verifier reread the entire completed draft, all five sheets, captions and excerpts. The [second check](recheck.md) passed the exact SHA-256 of the delivered review. It flagged two optional clarifications about the chronology in 王著 16 and the distant boats in 郭守敬 18. All four judges read the completed text.

| Stage | Previous uncached input + output | New uncached input + output |
| --- | ---: | ---: |
| Planner | 17,864 | 13,781 |
| Five story owners | 36,843 | 35,599 |
| Coordinating editor | 34,935 | 31,204 |
| Invalidated verification | 0 | 25,016 |
| Final verification | 23,553 | 24,863 |

Through editing, the new run used 80,584 uncached input plus output tokens against 89,642 previously. The invalidated check alone exceeded the 17,268-token increase for the whole run. The observed elapsed time includes 39.7 seconds between checks while I investigated the mismatch and blind judging was underway. The timing penalty cannot be assigned to the planner. **Wait for the editor's completion receipt, freeze the text, and give the verifier that exact version.**

## Measurement and reproduction

The run used native Codex agents with the [refactored skill text](engine.txt) and the same model and effort as the [previous production run](../yuanshi/roles.csv). No new ChatGPT app session was tested. The five HTML files, text views and five image sheets matched the [previous input hashes](inputs.sha256). The source works were unchanged. The verifier checked historical claims against the supplied excerpts only.

[Role receipts](roles.csv) use per-turn token deltas. The observed column records input matches, with numbers for the five reports. The [handoff log](handoffs.csv) matches full review text against tool returns. Elapsed time runs from the planner's start to the last verification completion. Summed role time includes parallel work. The harness and setup are excluded. The four judges used 101,221 uncached input plus output tokens over 74.4 seconds, tracked separately in [usage](usage.csv). Their overlapping time should not be added to production. Token counts do not represent billed cost.

Run `python3 -B report.py` in this directory to reproduce scores and costs from the saved ballots and receipts, check image counts, compare review digests and validate the panel arithmetic. The saved [protocol](protocol.md) and [pair preparation script](blind.py) document the order assignments.
