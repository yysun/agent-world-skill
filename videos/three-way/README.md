# Does independent review improve the Agent World tutorial?

**Agent World beat a single pass. Its advantage over self-review remains uncertain.** It won 9 of 12 blind votes, including all three comparisons where both judges agreed. Against self-review, both judges preferred Agent World in one of three blocks. They split in the other two. The [rule set before writing](protocol.md) required two block wins against each rival. No method qualified as the overall winner.

**For this tutorial, start with [the strongest Agent World draft](w91.md).** It won all four of its votes. Before recording, cover the revealing lines of the prompt at [13:10](w91.md#at-1300) as well as the reply. One judge spotted that viewers could read both answers before predicting them. The [self-reviewed version](w58.md#at-1300) handles that screen action well. Keep the export wording from the Agent World draft. All nine submissions remain frozen.

## Quality, time and usage

Each method produced three independent full scripts. Time and usage are medians per run. Each method appeared in 12 ballots, six against each rival. No individual judge voted for a tie.

| Method | Blind wins | Beginner checks passed | Confirmed factual defects flagged | Time | Output tokens | Uncached input + output | All tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| Single pass | 4/12 | 68/72 | 0 | 2m 11s | 7,243 | 48,731 | 487,054 |
| Self-review | 5/12 | 72/72 | 1 | 3m 20s | 10,064 | 74,641 | 1,113,983 |
| Agent World | 9/12 | 71/72 | 0 | 3m 35s | 10,759 | 102,718 | 1,588,042 |

Agent World took a median **14.7 seconds longer than self-review** (+7.3%) and used 6.9% more output, 37.6% more uncached input plus output, and 42.6% more tokens including cache. Self-review took 69.1 seconds longer than a single pass and used 53.2% more uncached input plus output. The three methods had the same budget available. Actual consumption varied.

### Did the choice survive reversing the order?

Each cell below represents two fresh judges reading the same pair in opposite orders. A split means each script won once. Votes are shown in the order of the methods in the first column.

| Comparison | Block 1 | Block 2 | Block 3 | Votes | Blocks won, lost, split |
|---|---|---|---|---:|---:|
| Agent World vs. self-review | Split | Agent World | Split | 4–2 | 1, 0, 2 |
| Agent World vs. single pass | Split | Agent World | Agent World | 5–1 | 2, 0, 1 |
| Self-review vs. single pass | Split | Split | Split | 3–3 | 0, 0, 3 |

**Order mattered.** Judges picked the second script 15 times out of 18. Every method appeared first six times and second six times. In all six split comparisons, both judges chose the second script. In the other three, both judges chose Agent World. The pattern is consistent with a strong order effect. Reversal also changed the reviewer, so this experiment cannot isolate its cause. The 18 ballots reuse nine scripts on one topic. They are not 18 independent writing trials.

### What differed in the scripts

- **Independent review caught a claim the writer missed.** In block 2, [the team's first draft](w91-v0.md#at-1300) said that only beta testers could export. The accuracy reviewer requested a correction and [the final version](w91.md#at-1300) limited the claim to confirmed access. The [self-reviewed script](w58.md#at-1300) retained the same unsupported restriction at 13:21 even after revising that cue. The prompt confirms beta testers can export CSV files. It leaves other users' access unknown. All four judges who saw that script flagged this one defect. Both judges in the direct comparison cited accuracy in their choice. Removing block 2 leaves the two methods tied 2–2 head to head.
- **A pause alone did not protect the exercise.** At [11:40 in the single-pass draft](w26.md#at-1130), the on-screen prompt identifies the third speaker before viewers guess. All four judges who saw it marked the practice task blocked. The [team revision](w91.md#at-1130) hid the request before pasting. A similar risk at 13:10 accounted for the team's one missed check.
- **One small change made an example reusable.** At [03:48 in block 3](w75.md#at-0315), the beginner reviewer got the writer to restore the separate-helper requirement and stop condition in a copyable example. In that block Agent World beat the single pass in both orders and split with self-review. We did not score the pre-revision draft separately, so the size of this edit's effect is unknown.

The [judge guide](judge.md) tested setup, invitation checks, adaptation, choosing a workflow, predicting all three practice answers and recovery. Each method received 12 assessments of six tasks. Every failure concerned prediction. These are model walkthroughs, not trials with 72 people. A factual error could coexist with a completed task. Factual counts deduplicate judge reports per script and include only claims confirmed against the supplied evidence. A zero means no confirmed error was flagged.

## All nine submissions

| Block | Complete script | Votes won | Checks passed | Seconds | Output | Uncached input + output | All tokens | Timed cues revised after first draft |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | [Single pass](w17.md) | 2/4 | 24/24 | 115.0 | 6,211 | 46,582 | 282,581 | — |
| 1 | [Self-review](w42.md) | 2/4 | 24/24 | 203.2 | 10,064 | 80,342 | 1,350,917 | 13 |
| 1 | [Agent World](w63.md) | 2/4 | 24/24 | 234.6 | 11,670 | 112,625 | 2,102,437 | 5 |
| 2 | [Single pass](w26.md) | 1/4 | 20/24 | 131.0 | 7,243 | 49,928 | 487,054 | — |
| 2 | [Self-review](w58.md) | 1/4 | 24/24 | 200.1 | 9,464 | 69,697 | 1,037,049 | 13 |
| 2 | [Agent World](w91.md) | 4/4 | 23/24 | 195.5 | 10,641 | 102,718 | 1,569,219 | 6 |
| 3 | [Single pass](w84.md) | 1/4 | 24/24 | 140.5 | 7,385 | 48,731 | 578,257 | — |
| 3 | [Self-review](w31.md) | 2/4 | 24/24 | 192.9 | 10,110 | 74,641 | 1,113,983 | 11 |
| 3 | [Agent World](w75.md) | 3/4 | 24/24 | 214.8 | 10,759 | 101,175 | 1,588,042 | 1 |

All nine rewrote every screen action and narration cue, preserved 77 intervals and 14 verbatim prompts, included fresh-chat steps in each demo, and retained the 14:45 runtime. All passed the link and pacing checks. Estimated peak rates ranged from 125.5 to 135 words per minute. No example was executed again. The first-time installation steps and spoken timing remain untested. No video was created.

## How the comparison ran

1. On December 15, 2026, nine fresh Codex writers received the same [brief](brief.md), [frozen original](../comparison/source.txt), [rehearsal evidence](../benchmark/evidence.md), specialist skills (`openai-docs` and `video-spec-builder`), two official guides and [structural validator](check.py). Every session used `gpt-6.3-astra` with high reasoning. Initial writers were given a neutral filename and the same initial assignment. They could fix mechanical errors before saving. No script was selected from multiple attempts.
2. Single pass ended there. For [self-review](self.md) the same writer reviewed its complete draft. [Agent World](workflow.md) used the [local skill](../../skills/agent-world/SKILL.md) with a dedicated coordinator, writer and three independent reviewers. Both revision methods used [identical questions](review.md) about accuracy, story and beginner use. All six ran one revision, with a maximum of two. The three original Agent World reviewers returned to check each revision. See [review decisions and preserved drafts](revisions.md).
3. All files were frozen before judging. Each pair got two fresh model reviewers in random and reversed order. Judges received byte-identical copies named A and B, without method labels, timing, usage, revision notes or earlier ballots. The key was opened only after all 18 votes were locked. Each copy was verified against the final script hash. [Ballots with timestamps and reasons](ballots.json) and [flat table](ballots.csv) include the decoded key. The same model judged and wrote, so shared preferences remain possible.
4. Each run had soft limits of 12 minutes, 26,000 output tokens and 260,000 uncached input plus output tokens. All nine stayed within them. Time runs from initial task start through final completion, including queues. The worker limit allowed two team reviewers at once. The third waited. Each team ran alongside a single-pass writer. The self-review writers ran together afterward. Their handoff gaps were 3.5–5.7 seconds. Scheduling and cache history can affect measured differences. The result compares these complete processes under equal ceilings. It does not isolate extra compute, generalize to every workflow or compare the same initial draft under different reviews.

### Usage accounting

| Method | Median uncached input | Median cached input | All three runs, uncached input + output | All three runs, all tokens |
|---|---:|---:|---:|---:|
| Single pass | 41,346 | 437,126 | 145,241 | 1,347,892 |
| Self-review | 64,531 | 1,039,342 | 224,680 | 3,501,949 |
| Agent World | 92,077 | 1,486,867 | 316,518 | 5,259,698 |

Each median is calculated separately. The [per-run table](usage.csv) sums usage across all trial roles, including the team coordinator, and uses elapsed time instead of adding overlapping sessions. In the [session table](sessions.csv), fresh means uncached input, net means uncached input plus output, and total also includes repeated cached input. Flags identify terms present in tool requests, including links checked in the script. Every session's cumulative token counts matched its usage records. No dollar cost or subscription quota can be inferred.

The nine writing runs occupied 14m 18s from first start to final completion and used 10,109,539 tokens including cache. Judging took a further 2m 33s across 18 sessions and 2,910,728 tokens, including 405,011 uncached input plus output. Neither judge usage nor the outer benchmark setup and reporting is charged to any writing method. [Validation results and script hashes](validation.csv) preserve the mechanical checks.
