# Goal-only vs. guided Agent World on the full tutorial

**Keep the guided workflow for this tutorial.** It won all six blind votes across three matched pairs. Goal-only took 11.5 seconds longer at the median and used 77.5% more uncached input plus output. Its strongest contribution was the way it explained the deliberately misleading sale sign and brought the customer back at the end.

The earlier “three-field” condition was the [archived Agent World benchmark](../three-way/README.md). It used a [detailed brief](../three-way/brief.md), two named specialist skills, [three review perspectives](../three-way/review.md) and [prescribed handoffs](../three-way/workflow.md). The shorter README prompt came later. This comparison measures the two complete approaches. It cannot establish how much of the difference came from prompt length, planning, reviewer choice or the updated skill.

## What the user supplied

> Rewrite the entire Agent World tutorial as a 14:45 English recording script for nontechnical first-time ChatGPT users, opening with the half-price mug sale and teaching all ten workflows, one custom review and three practice tasks in 14 fresh chats, with screen actions, narration and matching captions.

The [test assignment](assignment.md) also provided the original source, rehearsal facts, recording template, validator, budget and file instructions. Those controls kept both sides on the same production task. The goal-only coordinator chose its own success criteria, workflow, specialist skills and reviewers. No one supplied the previous editorial checklist. This was a controlled rewrite in Codex. A one-sentence request in an empty ChatGPT conversation would lack the template and rehearsal evidence.

## Results

Medians are per complete writing run across all roles. Quality counts use only the six new matched ballots. The earlier 9/12 score included different rivals and is excluded here.

| Measure | Guided | Goal-only | Goal-only change |
|---|---:|---:|---:|
| Blind votes won | 6/6 | 0/6 | −6 |
| Pairs won in both orders | 3/3 | 0/3 | −3 |
| Beginner walkthrough checks passed | 36/36 | 33/36 | −3 |
| Confirmed factual errors flagged | 0 | 0 | 0 |
| Elapsed time | 214.8 s | 226.2 s | +5.3% |
| Uncached input | 92,077 | 169,143 | +83.7% |
| Output | 10,759 | 13,136 | +22.1% |
| Uncached input + output | 102,718 | 182,279 | **+77.5%** |
| Cached input | 1,486,867 | 2,478,056 | +66.7% |
| Total including cached input | 1,588,042 | 2,660,335 | +67.5% |

Every measure has its own median. Changes use unrounded values. Elapsed time covers the coordinator's start through the last completion, including waits. Usage counts every participating session once. Cached input includes repeated context. These counts do not imply a dollar cost or a subscription quota.

| Pair | Full script | Votes | Checks | Seconds | Output | Uncached input + output | Total incl. cache |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | [Guided](../three-way/w63.md) | 2/2 | 12/12 | 234.6 | 11,670 | 112,625 | 2,102,437 |
| 1 | [Goal-only](g14.md) | 0/2 | 12/12 | 226.2 | 12,267 | 120,324 | 1,860,343 |
| 2 | [Guided](../three-way/w91.md) | 2/2 | 12/12 | 195.5 | 10,641 | 102,718 | 1,569,219 |
| 2 | [Goal-only](g52.md) | 0/2 | 10/12 | 260.2 | 14,607 | 217,741 | 4,014,327 |
| 3 | [Guided](../three-way/w75.md) | 2/2 | 12/12 | 214.8 | 10,759 | 101,175 | 1,588,042 |
| 3 | [Goal-only](g87.md) | 0/2 | 11/12 | 217.3 | 13,136 | 182,279 | 2,660,335 |

## Why the judges chose the guided scripts

**The difference appeared when the viewer tried a second task.** At [03:37–04:00 in guided run 2](../three-way/w91.md#at-0315), the viewer changes the invitation but keeps the draft-only instruction and the final handoff paragraph. The [second](g52.md#at-0315) and [third](g87.md#at-0315) goal-only scripts give the same picnic example without either the draft-only instruction or the requirement to stop if separate helpers are unavailable. Both judges in pair 2 and one in pair 3 marked that task blocked. These were the only missed walkthrough checks. The other judge in pair 3 thought the closing instruction to reuse the original was sufficient.

**A complete example beat a reminder.** In pair 1, both scripts passed every walkthrough task. [Goal-only run 1](g14.md#at-0315) kept the draft restriction and told viewers to append the workflow line. [Guided run 1](../three-way/w63.md#at-0315) showed the full two-paragraph example, warned about conflicting times and showed how to repair an invitation that was too long. Both judges preferred it. One judge flagged the four blanks as a counting error. The card has four fields for task, helpers, steps and result, so I excluded that flag from confirmed defects. The original vote is unchanged.

**Keep the teapot story.** Both judges in pair 2 praised [the goal-only opening](g52.md#at-0000). A customer takes a teapot to the register under an “Everything is half price!” sign. At 00:23 the writer's mistake is revealed as deliberate. At [11:18](g52.md#at-1045) the customer returns when the corrected mug offer appears. This gives the review a visible purpose. That script also withholds the full practice prompts until after viewers predict an answer. The guided script's 13:10 cue risks exposing the checks early.

## Where the tokens went

Uncached input plus output, summed across three runs per method. The supporting roles include the producer in goal-only run 1 and independent reviewers elsewhere.

| Role | Guided | Goal-only | Difference |
|---|---:|---:|---:|
| Coordinator | 32,842 | 142,456 | +109,614 |
| Writer | 154,177 | 153,657 | −520 |
| Supporting roles | 129,499 | 224,231 | +94,732 |
| **Total** | **316,518** | **520,344** | **+203,826** |

The coordinator accounts for 54% of the additional usage. Writer usage differed by less than 1%. The earlier coordinator delegated the research to the writer and gave reviewers narrowly defined checks. The current coordinators also consulted source material, specialist guidance and official documentation. Several roles repeated that work. The current review rules call for a complete recheck after edits, while the prior protocol allowed reviewers to read the changes. These differences help explain the overhead, but the measurements cannot separate their individual effects.

- **Run 1** chose a producer-to-writer handoff. The coordinator checked the draft and requested changes. There was no independent reviewer role. The [first draft](g14-v0.md) and [intermediate version](g14-v1.md) show changes to prediction timing and handoffs.
- **Run 2** chose a writer and two reviewers covering learner experience and evidence. Both approved after two rounds of changes. See the [first](g52-v0.md) and [intermediate](g52-v1.md) versions. This was the most expensive run.
- **Run 3** chose a writer and two reviewers covering facts and teaching. Both approved one revision to the [first draft](g87-v0.md). It explained CSV and beta testers before the last exercise.
- **Specialist selection** varied from the guided method. All three new writers used video-spec-builder and consulted the official guides. Their tool records show no read of openai-docs. The earlier writers used both named skills. Web research alone does not establish that a specialist skill ran.

**The next test should target the observed gap.** Give the coordinator a concrete rehearsal task to derive from the goal. Ask a reviewer to adapt a worked example from the page alone and identify every condition that must survive. Give roles one shared evidence summary and have them reopen sources when a claim is disputed. Test whether that restores the missed checks and reduces overhead before adopting it as a default.

## How to interpret the result

On December 15, 2026, three fresh Codex coordinators used the current Agent World skill and native subagents. All writing and judging sessions used GPT-6.3 Astra with high reasoning. All six writing runs fit the original soft ceilings of 12 minutes, 26,000 output tokens and 260,000 uncached input plus output. New runs were sequential. The archived guided runs shared capacity with a single-pass writer. Scheduling and cache conditions differed. Only one topic and three pairs were tested.

The [protocol](protocol.md) was saved before writing. All six scripts passed the [original validator](../three-way/check.py) with 77 rewritten action and narration pairs, 14 verbatim prompts, fresh-chat steps, working relative links and peak pacing at or below 135 wpm. The [validation table](validation.csv) includes hashes, changed cues and estimated pauses. Speech timing and first-time installation were not tested live.

I verified the three archived hashes, froze all six scripts and assigned anonymous byte-identical copies. Two fresh judges per pair read the same [guide](../three-way/judge.md) and opposite orders. Judges saw no method, scores, usage or revision history. I checked that all lines of both scripts and the guide appeared in each judge's input, including follow-up reads where an initial tool result was truncated. After all six ballots were locked, I verified copy hashes and decoded the labels. Three votes went to A, three to B. No ties. All pairs met the predeclared two-order win rule for the guided approach. These are model walkthroughs, not human outcomes. The same model family wrote and judged, and reversing order does not make the votes six independent writing trials.

[Raw ballots and key](ballots.json) · [Six-run comparison](comparison.csv) · [New run totals](usage.csv) · [New session records](sessions.csv) · [Prior session records](../three-way/sessions.csv)

New usage records reconciled with cumulative session totals. In the session table, fresh means uncached input, net adds output, and total includes cache. References identify terms in tool requests. Turns count session tasks, including the coordinator's own task. The six judges used a further 161,791 uncached input plus output tokens and 1,191,386 total including cache. Judging and outer reporting are excluded from both writing methods. The production script and existing media were left untouched.
