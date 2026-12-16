# Which version helped a beginner use Agent World?

[Read the edited tutorial](../../examples/Agent-World-Tutorial-Script.md) · [Try the shop sign](starter.md) · [See how the test worked](method.md)

**Keep the current skill for this tutorial.** It won all six blind comparisons against the experimental verifier, and tied the earlier planner 3–3. No version met the [advance rule](protocol.md) of winning at least two of three blocks against each alternative. The strongest individual script came from the current skill.

## Nine full scripts, six blind readers

Each run rewrote the entire 14:45 lesson for a first-time user. All nine got the [same goal](goal.md), rehearsal evidence and timed outline. The story starts with a shop owner about to advertise “Everything is half price!” Only mugs qualify, and only this Saturday. Viewers try a goal alone before choosing any workflow.

| Version | Preferences won | Mean score /100 | Median elapsed | Output tokens | Uncached input + output | All tokens incl. cache |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [A · Earlier dedicated planner](a.txt) | 7/12 | 92.0 | 4m 28s | 11,544 | 91,014 | 1,539,577 |
| [B · Current skill](b.txt) | **9/12** | **93.3** | 4m 35s | 11,824 | 101,391 | 1,311,227 |
| [C · Experimental premise check](c.txt) | 2/12 | 89.3 | 4m 46s | 12,642 | 99,296 | 1,422,523 |

Token columns are per-script medians. B took about 7 seconds and 11.4% more uncached input plus output than A. It finished about 11 seconds sooner than C and used 2.1% more uncached input plus output. B had the lowest median total when counting cached context. Those measures answer different questions. They are usage counts, not bills.

A used a fresh final review. B also carried specialist questions through reconciliation and required the verifier to check each one. C further instructed that verifier to check the assumptions behind those questions against the sources, even when everyone agreed. All runs used the same sequence of roles, with native Codex helpers and the same model and effort. The planners could choose checks and specialist methods. This test cannot tell us how often they would choose the right workflow on their own.

| Head to head | Block 1 | Block 2 | Block 3 | Votes |
| --- | --- | --- | --- | --- |
| A vs B | A | Split | B | 3–3 |
| A vs C | A | Split | Split | 4–2 |
| B vs C | B | B | B | 6–0 |

Each block had two fresh AI judges who read anonymous scripts in opposite orders. They awarded every version 36/36 on the six task walkthroughs and filed no formal factual flags. The written comments still caught weak assumptions. No first-time human users took part. With only three blocks, a shared outline and judges from the same model family, the result supports a choice for this lesson. It cannot establish that extra checking generally hurts quality.

## What changed the lesson

- **A failed practice question gave the answer away.** In [1C](1c/audit.md), “Find two problems” came right after asking whether to approve a draft. The verifier sent it back. The [recheck](1c/recheck.md) accepted a neutral question. The edited lesson asks viewers to decide before they see the prompt or answer.
- **Hiding the answer also hid a click.** [2A’s verifier](2a/audit.md) caught that the practice card covered Paste. [The repair](2a/recheck.md) kept the action visible. The edited lesson shows the shortcut and Send while the text stays covered. These were the only two returns after final review. All nine drafts ultimately passed.
- **A passed script still assumed too much.** [A blind reader](ballots/3j1.json) spotted the claim that the picnic was exposed to rain. The request gave a forecast, with no details about shelter. The edited scene marks shelter unknown and asks viewers to check the museum’s rules and seating.

## Which draft became the tutorial?

| Block | Earlier planner | Current skill | Experimental check |
| --- | --- | --- | --- |
| 1 | [1A · 4 wins · 94](1a.md) | [1B · 2 wins · 92](1b.md) | [1C · 0 wins · 88](1c.md) |
| 2 | [2A · 2 wins · 90](2a.md) | [2B · 3 wins · 92](2b.md) | [2C · 1 win · 90](2c.md) |
| 3 | [3A · 1 win · 92](3a.md) | [3B · 4 wins · 96](3b.md) | [3C · 1 win · 90](3c.md) |

**3B** and **1A** each won all four comparisons in their blocks. The preselected tiebreak was mean score. Both judges scored 3B at 96, ahead of 1A’s mean of 94. They never compared these two scripts directly. 3B took 4m 21s and used 11,824 output tokens and 88,869 uncached input plus output.

The [edited script](../../examples/Agent-World-Tutorial-Script.md) builds on 3B. It draws on 1A’s spoken safeguards, 1B’s missing-approval instructions, 2A’s transition to optional workflows and 2B’s explanation of asking everyone the same question. It adds a [separate Codex example](starter.md) and collapsible practice answers. The 96 applies to the frozen 3B draft. A [fresh verifier](editorial-check.md) checked the edited script against all six tests and 13 questions, including [four raised during editing](editorial-questions.md). It passed, with 77 cues and an estimated peak of 125.5 spoken words per minute. We did not rescore it. The [14 rehearsed prompts](../Agent-World-Tutorial-Rehearsal.md) are unchanged. The new starter and first-time installation remain untested in ChatGPT.

## Cost and evidence

All nine runs stayed inside the per-script limits of 12 minutes, 26,000 output tokens and 260,000 uncached input plus output. The 49 production role turns used 905,211 uncached input plus output, including 110,907 output. The six blind judges separately used 211,093 uncached input plus output, including 6,222 output. Setup, parent coordination, the starter test, final editing and the post-edit check are excluded. Elapsed times include scheduling between roles.

[Results](results.csv) · [Trials and hashes](trials.csv) · [Role receipts](roles.csv) · [Scorecards](scores.csv) · [Pair results](pairs.csv) · [Votes](votes.csv) · [Anonymous ballots](ballots/) · [Recalculation](method.md)
