# Can an automatically written specialist brief improve a Shiqu review?

**Keep the current planner as the default.** The new planner generated missing methods in all three trials. Its reviews tied the baseline 3–3 in blind comparisons and scored 0.78 points lower on average. The [prewritten storytelling skill](manual/SKILL.md) won 5–1 against generated briefs, but did not beat the baseline head to head. This sample establishes no overall quality winner.

The [tested candidate](candidate/agent-world/SKILL.md) and [copyable instructions](candidate/Agent-World.txt) are available for local use. At the time of this test, both the local and installed ChatGPT skill used the earlier behavior. The [follow-up experiment](../shiqu-research/README.md) evaluates research and conflict resolution and records the current local rollout. The original Shiqu stories were not edited.

## What was tested

The [same goal](assignment.md) asked for a story-by-story editorial review for ordinary readers with a justified panel count and specific improvements. Each trial received the same [six manuscripts, 44 images, captions and evidence](inputs/README.md). Three independent runs per condition used a fresh native planner, a text reviewer and a visual reviewer. The two reviewers received their plan and worked independently, each covering all six stories. A script paired their answers without rewriting them.

| Condition | Planner | Extra specialist guidance |
| --- | --- | --- |
| A | [Baseline at 742819a](baseline.txt) | Search available skills and explain gaps |
| B | [Generated briefs](candidate/agent-world/SKILL.md#assign-skills) | Identify missing methods and write temporary instructions in the planning turn |
| C | Baseline | Supply a [fixed storytelling skill](manual/SKILL.md) to the planner and require the text reviewer to use it |

I wrote C's skill once before dispatch. It was not written by an outside historian. All conditions could consult the same host catalog. No reviewer saw another review or the previous Shiqu report. Each judge received anonymous X/Y/Z files and the same evidence. Two fresh judges per block saw opposite orders. The middle position rotated. All 33 native role sessions used the same model and high reasoning effort. Judges are repeated model assessments, not independent human readers.

## Quality and cost

Scores average all six stories, three runs and two judges per run. Each of five dimensions received 1–5 points. The total out of 25 was scaled to 100. Time and token figures are **medians per six-story review** across the three trials. Wall time includes waiting for a worker slot. Active seconds sum the three role durations. Shared parent dispatch, packaging, setup and judging are outside these figures.

| Planner | Quality /100 | Wall time | Active seconds | Output | Uncached input + output | Total incl. cached input |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A · Current | 89.56 | 136.0 s | 129.0 | 5,716 | 59,647 | 743,266 |
| B · Generated | 88.78 | 140.5 s | 134.7 | 5,693 | 51,851 | 835,192 |
| C · Prewritten | 90.22 | 149.2 s | 142.9 | 6,080 | 49,493 | 914,519 |

B used **13.1% fewer uncached input plus output tokens** than A, but **12.4% more total tokens**. The output difference was only 23 tokens. Cache reuse varied considerably, so the uncached reduction should not be treated as a guaranteed cost saving. All nine trials stayed within the [predefined limits](protocol.md). Production across nine runs used 484,828 uncached input plus output tokens and 7,526,664 including cache. Six judges added 173,021 and 2,133,258 respectively.

| Mean score /5 | Historical fidelity | Narrative | Engagement | Pacing | Actionable edits |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 5.00 | 4.67 | 4.50 | 4.22 | 4.00 |
| B | 4.94 | 4.64 | 4.47 | 4.14 | 4.00 |
| C | 4.92 | 4.61 | 4.67 | 4.22 | 4.14 |

| Blind pair | First wins | Ties | Second wins |
| --- | ---: | ---: | ---: |
| Generated vs current | 3 | 0 | 3 |
| Prewritten vs current | 2 | 1 | 3 |
| Prewritten vs generated | 5 | 0 | 1 |

Both judges favored B over A in block 1, both favored A in block 2, and they split in block 3. C’s large margin in block 1 explains why it had the highest average score while losing more often than it won against A. The number of independent outputs is three per condition. The six ballots per pair reuse those outputs.

## Why it missed the rollout threshold

- **The baseline already supplied editorial methods.** [A41](plans/41.md) asked how each clue changes a reader's interpretation and whether cuts would lose suspense. [B72](plans/72.md) explicitly turned missing expertise into temporary instructions, including a test for what removing or adding a panel would change. They led to similar work. All three B plans filled gaps, but none required an independent panel estimate before looking at existing captions. All three C plans requested one. The records cannot verify a private estimate.
- **The paired reviews sometimes contradict each other.** In [B16, story 4](reviews/16.md), the text review removes the notebook panel and the visual review redesigns it. [A33](reviews/33.md) also exhibited that conflict. In [C58, story 5](reviews/58.md), the two reviews reveal the evidence at different points. Nothing in this controlled comparison reconciled the two answers. A live coordinator could resolve such conflicts. The next useful test is for the coordinator to assemble one feasible sequence and check it against both reviews before delivery.
- **Two attribution issues surfaced.** [Judge 4](ballots/4.json) flagged B16's claim that “毁宋” originally meant harming a reputation. The manuscript describes an earlier plan to harm a reputation but leaves the telegram's meaning open. [Judge 2](ballots/2.json) flagged C58's attribution of both a warning to wait and the request to hurry to the same intermediary. The [evidence card](inputs/evidence.md) only supports that attribution for the request. Count one unsupported interpretation for B, one overbroad attribution for C and no flagged addition for A. These are checks against the supplied evidence, not comprehensive historical verification.

The [rollout rule](protocol.md) required at least four points out of six against A, no more confirmed unsupported additions, and at most 20% extra uncached usage. B met the usage criterion alone. Even setting aside attribution judgments, it missed the vote threshold.

## What decided the length?

The original production coordinator chose six panels per short story before asking Shiqu to plan scenes. The author then accepted a distribution of 6, 8, 6, 8, 6 and 10. A later review suggested a seventh panel for 帝后末日. There was no evidence of an aggregate 44-panel constraint in the original production instructions.

[Every new review](frames.csv) proposed seven panels for 帝后末日 and six or seven for 刺马. Five of nine retained a total of 44 while changing the distribution. The range was 41–45. Reviewers saw the existing illustrated stories and short manuscripts, so this measures editing within the short form. It does not estimate the best length of a new adaptation.

## Audit trail

| Block | Current | Generated | Prewritten | Blind ballots |
| --- | --- | --- | --- | --- |
| 1 | [Plan](plans/41.md) · [Review](reviews/41.md) | [Plan](plans/72.md) · [Review](reviews/72.md) | [Plan](plans/58.md) · [Review](reviews/58.md) | [1](ballots/1.json) · [2](ballots/2.json) |
| 2 | [Plan](plans/33.md) · [Review](reviews/33.md) | [Plan](plans/16.md) · [Review](reviews/16.md) | [Plan](plans/95.md) · [Review](reviews/95.md) | [3](ballots/3.json) · [4](ballots/4.json) |
| 3 | [Plan](plans/87.md) · [Review](reviews/87.md) | [Plan](plans/29.md) · [Review](reviews/29.md) | [Plan](plans/64.md) · [Review](reviews/64.md) | [5](ballots/5.json) · [6](ballots/6.json) |

[Judging instructions](judge.md) · [Role measurements](roles.csv) · [Trial costs](usage.csv) · [Individual scores](scores.csv) · [Pairwise results](votes.csv) · [Summary](summary.csv) · [File hashes](checksums.txt)

The role ledger records each completed thread's duration and last cumulative usage once. Agent labels use lane numbers and p, r, a for planner, reader and visual reviewer. j denotes judges. Markers identify returned tool content, including partial specialist reads. All 18 reviewers received their plan and evidence, all nine visual reviewers loaded 13 sheets and all three C readers opened the prewritten skill. The five additional manual-skill reads across planners and visual reviewers are visible in the ledger. A home path in an archived plan was abbreviated to ~. The [usage table](usage.csv) includes an idealized parallel estimate, calculated as planner time plus the longer reviewer duration.

Run `python3 score.py` then `python3 verify.py` in this directory to reproduce scores and validate the saved results. To generate new reviews, follow the [input notes](inputs/README.md), [protocol](protocol.md) and [role instructions](assignment.md). Use `python3 collect.py WORK` in a separate copy of this folder to pair reviews and prepare the blinded files. Retain original inputs and results separately.
