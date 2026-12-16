# How much direction should you give Agent World?

**For this tutorial, name the skills if you already know them.** The three-field request delivered the fastest median script, used the fewest tokens and had the highest average score. **No level won the quality test.** The three-field scripts split the votes 3–3 with criteria alone. Goal only produced the highest-scoring individual script.

[What we fixed before starting](protocol.md) · [Prompts and method](method.md) · [All nine runs](trials.csv) · [Blind ballots](ballots/) · [Per-role usage](roles.csv)

## Quality and cost per full 14:45 script

Three fresh Codex runs per level. Quality is the mean of six blind ratings. Times and usage are independent medians across three runs, including the native coordinator, all workers, reviews and revisions. Tokens here mean uncached input plus output. The last column includes cached input as well.

| Request | Score /100 | Blind wins | Elapsed | Tokens | Output only | Total incl. cache |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [1 · Goal](receipts/level1.txt) | 93.33 | 4/12 | 6m 05s | 276,293 | 23,357 | 4,013,651 |
| [2 · Goal + criteria](receipts/level2.txt) | 93.33 | 7/12 | 6m 00s | 323,917 | 25,211 | 4,936,836 |
| [3 · Goal + skills + criteria](receipts/level3.txt) | **94.67** | **7/12** | **4m 45s** | **257,944** | **20,261** | **3,313,795** |

- **Goal only** works when you know the outcome. Its best draft scored 98. It matched level 2 on mean score while using 47,624 fewer tokens at the median.
- **Add criteria** when specific checks matter. The three questions covered evidence, story payoff and beginner recovery. Compared with goal only, the average demonstration score rose from 4.50 to 5.00 out of five, while pacing fell from 4.67 to 4.17. Token use rose 17.2%.
- **Name skills as well** when you want the review loop and know which methods to apply. Versus goal only, this saved 80 seconds (21.9%) and 18,349 tokens (6.6%). Versus criteria alone, it saved 76 seconds (21.0%) and 65,973 tokens (20.4%). Differences use unrounded medians. It was fastest in all three blocks, but used more tokens than goal only in block 2.

## Why the score lead is inconclusive

| Comparison | Block 1 | Block 2 | Block 3 | Votes |
| --- | --- | --- | --- | ---: |
| Criteria vs goal | Split | Criteria | Split | 4–2 |
| Skills + criteria vs goal | Split | Skills + criteria | Split | 4–2 |
| Skills + criteria vs criteria | Split | Split | Split | 3–3 |

Two new judges read each set of three anonymous scripts in opposite orders. Each level occupied each position twice. Judges favored the later script in **14 of 18** comparisons. Both leads over goal only came entirely from block 2. No approach won the required two blocks against each alternative. [Preferences](preferences.csv) · [Scores](scores.csv) · [Head-to-head results](matches.csv)

The clearest difference was what viewers could do at 03:26. [Goal only](21.md#at-0248) reported that the invitation was under 20 words. [Criteria](22.md#at-0248) asked viewers to count the words. [Skills and criteria](23.md#at-0248) also isolated the invitation from the explanation before counting. Both judges noted the weaker counting guidance in the goal-only script. It also revealed the corrected shop sign at 00:23, before the viewer had a chance to solve it. See [judge 3](ballots/J3.json) and [judge 4](ballots/J4.json).

Each level passed all 36 beginner walkthrough checks. Judges flagged no demonstrable factual errors. The results reflect six same-model judges and one detailed production brief. No first-time viewers participated. The findings do not establish a general quality gain or prove that naming skills caused the difference.

## What actually ran

| Level | Dedicated planner | Independent reviewers per draft | Separate final verifier | Writer read video-spec-builder | Writer read openai-docs |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 3/3 | 2 | 2/3 | 3/3 | 0/3 |
| 2 | 3/3 | 3 | 2/3 | 3/3 | 0/3 |
| 3 | 0/3 | 3 | 0/3 | 3/3 | 3/3 |

The three-field shortcut changed the workflow. It sent the task straight to the writer and three reviewers. That avoided planner and separate final-verifier turns. In [run 21](receipts/21.txt) one of the two reviewers also checked verification during review. The table counts only fresh verifiers after approval. The read counts reflect skill text in writer tool results. All teams worked from the same frozen facts, with no live documentation lookup. All nine scripts were revised once and approved internally before blind judging.

## Read the submissions

Links open the frozen scripts. Each cell shows the mean of two ratings and paired wins out of four.

| Block | Goal | Goal + criteria | Goal + skills + criteria |
| --- | --- | --- | --- |
| 1 | [98 · 2 wins](11.md) | [92 · 2 wins](12.md) | [94 · 2 wins](13.md) |
| 2 | [90 · 0 wins](21.md) | [96 · 3 wins](22.md) | [94 · 3 wins](23.md) |
| 3 | [92 · 2 wins](31.md) | [92 · 2 wins](32.md) | [96 · 2 wins](33.md) |

Every submission rewrote all 77 cue pairs, preserved 15 prompts and four silent intervals, and stayed within 135 words per minute on both timing estimates. All 18 judge copies matched their frozen scripts and every cue appeared in the corresponding judge’s tool results. [File checks](checks.csv) · [Cue coverage](coverage.csv) · [First drafts and role reports](receipts/)

## Usage and limits

Writing used 2,570,816 uncached input plus output tokens across nine scripts. [Judging](judges.csv) used another 317,845. All runs stayed under 12 minutes and 26,000 output tokens. Seven exceeded the soft 260,000-token combined target when coordinator usage was included. No runs were discarded or repeated.

The previous tutorial comparison excluded the shared coordinating harness and fixed the route. The new totals include a separate coordinator in each trial. [Worker-only medians](summary.csv) were 203,777 tokens for goal only, 224,408 for criteria and 188,873 for skills plus criteria. These cost figures describe measured usage on this workload, not a price or a forecast for a new chat.

The default skill and production tutorial were unchanged.
