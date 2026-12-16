# Does research improve a six-story Shiqu review?

**Reconciliation resolved all detected conflicts. Research helped most before reconciliation.** Blind judges found incompatible instructions in 11 of 72 story reviews before reconciliation and zero afterward. Research improved the average score of the separate reviews by 2.33 points over the original planner. After reconciliation the lead was 0.55 points, with two wins and four ties. A source attribution still failed the evidence check.

Read the [highest-scoring research-backed plan](final/24.md) or compare the [conflicting advice](reviews/51.md) with the [resolved sequence](final/51.md). All outputs are advisory. The original stories and art were unchanged.

## Quality and cost

Each row covers three six-story runs. Quality is a mean out of 100. Times and token counts are medians per run. The second number includes the coordinator. Active seconds add role durations, so parallel work can take less elapsed time. Uncached tokens include fresh input and output. Total tokens also include cached input. Each column has its own median.

| Method | Quality before → after | Active seconds | Uncached tokens | Total tokens | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: |
| A · Original planner | 92.11 → 93.78 | 129 → 182 | 59,647 → 87,332 | 743,266 → 988,691 | 5,716 → 8,532 |
| B · Generated instructions | 90.44 → 92.44 | 135 → 193 | 51,851 → 79,725 | 835,192 → 1,150,043 | 5,693 → 8,547 |
| C · Prewritten storytelling skill | 89.78 → 93.89 | 143 → 209 | 49,493 → 77,088 | 914,519 → 1,151,448 | 6,080 → 8,897 |
| D · Research then generate | 94.44 → 94.33 | 153 → 201 | 69,040 → 96,837 | 1,028,081 → 1,335,464 | 6,099 → 8,959 |

**Research.** Before reconciliation D beat A and B on all six ballots each and beat C five times with one tie. Compared with B, researching first added 4.00 points, 19 active seconds and 17,189 uncached tokens. Compared with A, D took 19% more active time and used 16% more uncached tokens or 38% more including cache. At delivery, D cost about 18 more active seconds and 9,505 more uncached tokens than reconciled A. Scores near the top of the scale make small differences hard to interpret.

**Coordination.** Across the 12 pairs, mean quality moved from 91.69 to 93.61 and actionability from 4.32 to 4.67 out of 5. Ten pairs scored higher. Two research-backed pairs scored lower. The median extra pass cost 52.8 active seconds, 27,836 uncached tokens and 258,183 including cache. Nine of the 11 conflicts were identified by both judges. The other two were identified by one each. No judge flagged a remaining conflict. This measures detected conflicts, without testing actual production of the stories.

In [trial 51, story 1](reviews/51.md), the editor moved the palace-door scene ahead of two competing accounts. The illustrator needed the same door after those accounts. The [coordinator](final/51.md) used the door once, in the combined third panel, then placed the accounts in panels four and five. The five-panel sequence preserves the reveal and the disagreement between sources.

## Evidence audit and rollout

The [predeclared rule](protocol.md) required at least four points in six comparisons with A, at most 20% more uncached tokens and no extra confirmed unsupported claim. D cleared the vote and cost thresholds. Under the [original attribution standard](../shiqu/README.md), it failed the last check. The [evidence card](../shiqu/inputs/evidence.md) attributes the palace's request to hurry to Li Kezhuo. [D63](reviews/63.md) also places the doctors' advice to wait under his account. A safer edit is “医官劝缓。据李可灼转述，宫中却催进。” The [reconciled review](final/63.md) retained that error.

The blind judges flagged zero unsupported claims before reconciliation and [six afterward](issues.csv). Each flag came from one judge. A separate, unblinded check against the supplied materials found the following.

- The six flagged ideas already appear in the paired reviews. Detection changed between panels. They cannot be counted as six new errors introduced by the coordinator.
- [B16](final/16.md) treats a disputed telegram as settled and confuses whom the messenger was ordered to fetch with whom he went to fetch. The wording about the succession dispute also risks implying the prince personally pursued it. [B72](final/72.md) turns waiting four years into active pursuit. [A41](final/41.md) identifies a cup bearer the manuscript never names in that action. This last case is ambiguous as illustration direction. Counting it as a historical assertion would also charge raw A with one error, making the rollout decision sensitive to classification.
- Applying the same attribution test as D63 also catches [C58](final/58.md) and a new problem in [B72](final/72.md). [B72's reviewers](../shiqu/reviews/72.md) correctly limited the attribution to the palace request. The coordinator widened it. This check is limited to the supplied evidence and selected claims.

The initial rollout made research opt-in under the frozen [protocol](protocol.md). The user subsequently chose automatic selection. The [current planner](../../skills/agent-world/SKILL.md#assign-skills) researches an uncovered method when it could change a decision or a review test. Reconciliation remains automatic and includes checks for attribution and uncertainty. The benchmark explicitly required research in D and predates both changes. Its scores measure the researched reviews, not the planner's ability to decide when to search.

An offline dry run of the initial rollout preserved eight brochure pages after a merge and map insert, corrected dependent references, paused for a required missing skill, protected approved text and disclosed an optional model-only fallback when research was forbidden. The installed ChatGPT copy was unchanged.

## Design and records

The [same Chinese goal](assignment.md) asked for an assessment, panel count and specific edits per story. We verified the original input hashes for six manuscripts, captions, 44 panels on 13 sheets and the evidence cards. We reused the original nine A/B/C review pairs and costs unchanged. Three fresh D planners researched editorial methods without seeing the cases, then briefed six independent text and visual reviewers. All three planners opened sources and produced cited instructions. Only the planners used web research. See the [methods, sources and reproduction steps](methods.md) and plans [24](plans/24-plan.md), [63](plans/63-plan.md) and [51](plans/51-plan.md).

Twelve fresh [coordinator](coordinator.md) threads each saw a single pair and the common inputs. This isolates the cost of reconciliation. During regular use the parent coordinates. Twelve fresh [blind judges](judge.md) rated either paired or reconciled outputs, two per block in opposite orders. Each rated all four methods on historical fidelity, coherence, engagement, pacing and actionability. The 288 ratings cover the same stories repeatedly. Each rating sums five 1–5 scores and multiplies by four. These four-way scores replace the old three-way scores for this comparison only.

The 33 new benchmark roles used the same model and effort as the archived roles. Additional production used 549,163 uncached tokens and 6,382,870 including cache. Judging added 385,225 and 4,904,476 respectively. All trials stayed within budget. Parent orchestration, the dry run and previously incurred costs are excluded. The [usage ledger](usage.csv) includes elapsed time for the original review stage only. There is no continuous end-to-end wall clock for the archived controls plus new passes.

This small, repeated-model test cannot establish human preference or separate the effect of research from extra work and changed instructions. Different judges assessed each stage. The coordinator also rewrote prose, so the quality change includes editing. Workflow roles were dispatched under a controlled protocol. This did not test automatic routing in a new ChatGPT session.

[Summary](summary.csv) · [Paired changes](deltas.csv) · [Votes](votes.csv) · [Story scores](scores.csv) · [Role receipts](roles.csv) · [Checksums](checksums.txt)
