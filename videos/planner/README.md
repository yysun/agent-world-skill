# Does a dedicated planner improve goal-only Agent World?

**For this tutorial, yes.** The planner won all six blind votes against the earlier goal-only workflow and split 3–3 with the guided workflow. The planner reduced median uncached input plus output by 27.2% relative to goal-only while adding 12.8 seconds. The guided workflow still used the fewest tokens and had the shortest median time.

Use the planner when the user can explain the goal but needs help deciding what to check. When a team already knows its acceptance tests, keep the explicit route. There was no overall quality winner under the [rule fixed before writing](protocol.md).

**Start with [planner run 2](p47.md) for the strongest new script.** It won both comparisons in both orders. It explains how to change a prompt safely and keeps the answer hidden for viewers working alongside the video. The production script is unchanged.

## Results across nine scripts

Three complete writing trials per approach. Time and token counts are independent medians across those trials. Each method appeared on twelve paired ballots. Each ballot tested six beginner tasks per script.

| Method | Votes won | Walkthrough checks | Median time | Output | Uncached input + output | Including cache |
|---|---:|---:|---:|---:|---:|---:|
| Guided, with named skills and review criteria | 9/12 | 71/72 | 3m 35s | 10,759 | 102,718 | 1,588,042 |
| Goal-only, coordinator plans | 0/12 | 65/72 | 3m 46s | 13,136 | 182,279 | 2,660,335 |
| Goal-only, dedicated planner | 9/12 | 71/72 | 3m 59s | 13,166 | 132,698 | 2,157,760 |

| Planner compared with | Median seconds | Output | Uncached input + output | Including cache |
|---|---:|---:|---:|---:|
| Earlier goal-only | +12.8 (+5.6%) | +0.2% | −27.2% | −18.9% |
| Guided | +24.3 (+11.3%) | +22.4% | +29.2% | +35.9% |

Differences use unrounded medians. Timing varied. The planner ran faster than the earlier goal-only method in pairs 2 and 3, but had a higher median across runs. Its three runs summed to 670.1 seconds versus 703.8 for goal-only and 644.8 for guided. Three runs are too few for a general speed claim.

### Blind votes in both reading orders

Cells show votes for the first named method followed by votes for its opponent. Each pair received two fresh judges reading identical copies in opposite orders.

| Matchup | Pair 1 | Pair 2 | Pair 3 | Votes | Pairs won / lost / split |
|---|---:|---:|---:|---:|---:|
| Planner vs. goal-only | 2–0 | 2–0 | 2–0 | 6–0 | 3 / 0 / 0 |
| Planner vs. guided | 1–1 | 2–0 | 0–2 | 3–3 | 1 / 1 / 1 |
| Guided vs. goal-only, archived | 2–0 | 2–0 | 2–0 | 6–0 | 3 / 0 / 0 |

The twelve new ballots selected the first script five times and the second seven times. There were no tied ballots. The six archived ballots were split equally by position. Neither leading method won two pairs against the other. A 3–3 split does not establish equivalence. The same three scripts per method were reused across comparisons.

### What changed for a beginner

- **Changing the invitation.** All three planners identified a failure when users adapt an example. Each asked for the draft-only rule, separate helpers and a stop condition to survive the edit. At [03:48 in planner run 2](p47.md#at-0315), viewers see the entire revised picnic prompt and learn which line to keep. The earlier [second](../goal-only/g52.md#at-0315) and [third](../goal-only/g87.md#at-0315) goal-only examples dropped those safeguards. All twelve new assessments of the planner scripts passed the adaptation task.
- **Predicting before opening the answer.** [Planner run 2](p47.md#at-1130) tells viewers to leave the copy panel closed until they predict and gives them the necessary facts above it. At 11:40 the presenter pastes after the pause. One judge found that [planner run 3](p82.md#at-1130) hid the prompt on camera while a learner copying along could still see who speaks third. That was the sole missed planner check.
- **Showing the stakes and repairing mistakes.** Both judges preferred [guided run 3](../three-way/w75.md#at-1045) over planner run 3. The shop risks a loss or a disappointed customer, and the viewer tests a partial fix that still omits Saturday. The guided version also explains how to correct an invitation that fails the word limit. Both judges preferred planner run 2 over [guided run 2](../three-way/w91.md) for its complete adaptation and clearer practice sequence.

No new ballot flagged a factual error. The archived four-blank flag was checked against the original template and dismissed in the [preceding report](../goal-only/README.md). These are model walkthroughs, not human completion rates. Pacing is estimated. First-time installation was not rehearsed.

## How the planner worked

All three runs used a separate native planner. The [session times](sessions.csv) show its one turn ended before the writer started. The coordinator retained control of execution, checks and approval. The planner's median turn took **14.7 seconds** and **13,048 uncached input plus output tokens**. Those costs are included above.

| Run | Route after planning | Planner seconds | Planner uncached input + output | Revisions | Votes | Run seconds | Run uncached input + output |
|---|---|---:|---:|---:|---:|---:|---:|
| [1](p16.md) | Writer, beginner and evidence reviewers | 14.2 | 13,048 | 1 | 3/4 | 240.6 | 159,003 |
| [2](p47.md) | Writer and one beginner reviewer | 14.7 | 12,984 | 1 | 4/4 | 239.0 | 127,789 |
| [3](p82.md) | Writer, teaching and evidence reviewers | 20.7 | 19,661 | 0 | 2/4 | 190.5 | 132,698 |

The planner chose roles and acceptance tests in every run. **Specialist selection varied.** Run 1 used Agent World and direct checks of official guidance. In run 2 the planner judged no additional package necessary, but the writer used video-spec-builder. Run 3's planner and writer both consulted video-spec-builder and its pacing rules. No planner-led trial showed an openai-docs load. A web lookup does not prove that skill ran. Name a required skill explicitly when its use matters.

[Run 1’s first draft](p16-v0.md) changed after feedback about the recipient, business consequence and visible Send clicks. [Run 2’s first draft](p47-v0.md) changed to support prediction with prompts closed and to clarify restrictions. The same reviewers approved the revisions. Run 3 passed its first review, though the later blind comparison identified a weakness.

### Where tokens went

Uncached input plus output, summed across all three trials per method.

| Role | Guided | Earlier goal-only | Dedicated planner |
|---|---:|---:|---:|
| Coordinator | 32,842 | 142,456 | 111,386 |
| Dedicated planner | 0 | 0 | 45,693 |
| Writer | 154,177 | 153,657 | 118,358 |
| Reviewers and other supporting roles | 129,499 | 224,231 | 144,053 |
| **Total** | **316,518** | **520,344** | **419,490** |

Planning and coordination together used 14,623 more tokens than the old goal-only coordinator. Writers used 35,299 fewer and supporting roles used 80,178 fewer. The net saving was **100,854 tokens across three trials**. Fewer revisions and different skill choices coincided with this change. The data cannot assign the savings to the planner alone.

## Controls and limits

On December 15, 2026, three fresh Codex coordinators used GPT-6.3 Astra with high reasoning. The [assignment](assignment.md) matches the [earlier goal-only assignment](../goal-only/assignment.md) except for the output folder. Each run received the same single-sentence goal, source, rehearsal evidence and recording constraints. Users supplied no specialist names or review criteria for either goal-only condition. The [guided benchmark](../three-way/workflow.md), often called the three-field approach, used a longer brief, named skills and prescribed reviewers. Its timing was recorded while another writer shared capacity. The two goal-only series ran sequentially.

The [tested skill](tested.txt) adds a planner and more concrete instructions on deriving checks for reuse and assigning evidence compared with the [previous skill](before.txt). It directly targeted an issue identified in earlier trials. This measures a revised workflow on one familiar tutorial. It cannot isolate the effect of a separate agent, establish transfer to unrelated tasks or predict ChatGPT app timing.

Every run stayed within 12 minutes, 26,000 output tokens and 260,000 uncached input plus output. Time spans start through final completion with waits. All role records reconciled to cumulative usage. Output includes reasoning tokens. Cached input includes repeated context. Usage is not a dollar estimate. The twelve additional judges used 262,518 uncached input plus output tokens and 1,926,234 including cache, excluded from all writing methods.

I verified archived hashes and froze the three new scripts before judging. All nine passed the [original validator](../three-way/check.py) with 77 rewritten screen and narration pairs, 14 unchanged prompts, working local links and peak speech below 135 wpm. The new judges saw the original [guide](../three-way/judge.md), A and B files, and no method labels or usage figures. I verified all script and guide lines appeared in each judge’s tool results. The key was decoded after all twelve ballots were saved. Each approach appeared first six times and second six times across the combined eighteen ballots.

[New ballots](ballots.json) · [Archived ballots](../goal-only/ballots.json) · [All ballot scores](scores.csv) · [Nine writing runs](comparison.csv) · [Usage including judges](usage.csv) · [Role-level records](sessions.csv) · [Validation and hashes](validation.csv)

No tutorial example was executed, no production script was replaced and no video was created.
