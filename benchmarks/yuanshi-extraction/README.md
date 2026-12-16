# Automatic specialist concerns on five 《元史》 stories

**All four judges preferred the updated review. It scored 97.8 versus 92.4, took 82% longer and used 107% more uncached input plus output tokens.** Keep automatic capture. The exhaustive review is expensive for everyday tasks.

[Chinese review](review.md) · [Previous full run](../yuanshi-discovery/review.md) · [Automatic handoff](concerns.md) · [Method and limitations](method.md) · [Role receipts](roles.csv)

## Did it work without a manual addition?

Yes in this run. The specialists supplied 73 questions. A native coordinator found 11 more in one pass. All 84 reached the editor and verifier unchanged. The [editor](decisions.md) and [verifier](audit.md) covered every ID. No one intervened to name the problem, add a test or write the fix.

D06 was the only blocking finding. The draft removed an unsupported claim, but left readers to infer how a customer with a voucher came to pay with a marked banknote. The [story owner](roles/fix4.md) proposed showing the same note in both scenes and labeling the handoff as an illustration. The [editor](repair.md) changed only line 53. The [full recheck](recheck.md) passed the exact revised version. The separate [test on the old unmarked report](legacy.md) independently recovered the missing question at Z10.

## Blind comparison

| Story | Previous → updated panels | Previous → updated quality |
| --- | ---: | ---: |
| 王著刺阿合马 | 21 → 21 | 93 → 98 |
| 耶律楚材救汴梁 | 12 → 12 | 98 → 100 |
| 哈剌哈孙定宫变 | 16 → 16 | 94 → 95 |
| 张养浩赈关中 | 23 → 20 | 87 → 96 |
| 郭守敬开通惠河 | 15 → 14 | 90 → 100 |
| **Total panels and mean quality** | **87 → 83** | **92.4 → 97.8** |

The previous review scored 94.8 in its original pairing. Four new judges scored both reviews against the same sources and [rubric](judge.md), two per order. [Paired margins](votes.csv) were +1.6, +8.8, +8.0 and +3.2. The larger margins when the new review came first suggest possible order sensitivity. One run per version cannot establish a repeatable gain or isolate the effect of extraction. The later [manually assisted repair](../yuanshi-concerns/README.md) was a partial replay and was excluded from the full-run comparison.

Fidelity rose from 4.75 to 5.00, comprehension from 4.55 to 4.85 and execution from 4.40 to 4.90. Engagement was already 5.00. See [scores](quality.csv) and [ballots](ballots/). The canal review improved the illustration of alternating gates. The relief story gained nine points, although all four judges flagged the clothing change between the merchant and Zhang. Retain a consistent identifying feature when Zhang reappears in panel 19. The scored text remains unchanged.

## Production cost

| Measure | Previous | Updated | Change |
| --- | ---: | ---: | ---: |
| Native role turns | 8 | 12 | +4 |
| Elapsed | 5m 32s | 10m 06s | +82.4% |
| Summed role seconds | 445.4 | 746.8 | +67.7% |
| Uncached input | 112,597 | 239,344 | +112.6% |
| Output | 21,936 | 39,430 | +79.8% |
| Uncached input + output | 134,533 | 278,774 | +107.2% |
| Total including cache | 1,996,301 | 3,581,663 | +79.4% |

| Stage | Prior uncached input + output | New uncached input + output |
| --- | ---: | ---: |
| Planner | 19,880 | 36,251 |
| Five story reviewers | 48,757 | 57,382 |
| Separate check for omissions | — | 20,838 |
| Editor | 40,461 | 58,424 |
| Verification, repairs and recheck | 25,435 | 105,879 |

The separate check took 24.8 seconds. The larger cost was the review cycle. Verification and repairs accounted for 80,444 of the additional 144,241 tokens. Even before the first verification, the updated run had already consumed 172,895 uncached input plus output tokens. Scope, model responses, scheduling and the triggered repair all changed the cost. The timing difference cannot be attributed solely to the new extraction rule.

## Decision

Capture concerns where the specialist notices them. Spending a separate review and a full recheck on every item is hard to justify for routine edits. The [measured run](usage.csv) includes the full workflow, with 84 line items and one repair. The [separate judging](usage.csv) took 62.9 seconds and 103,956 uncached input plus output tokens. No new ChatGPT app installation was involved.

A cheaper version could keep the original questions available and send only unresolved claims, specialist conflicts and consequential edits to the verifier. That version remains untested. Compare it on the same stories before changing the default. Require it to catch the individual banknote claim unaided and stay within two quality points while saving at least 30% of uncached input plus output tokens.
