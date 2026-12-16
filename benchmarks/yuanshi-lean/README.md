# Lean verification on five 《元史》 stories

**Lean cut production time by 52% and uncached input plus output tokens by 46.7% against exhaustive verification. It scored 3.2 points lower.** Use the exhaustive review for publication decisions on this evidence. Lean is a reasonable first pass when a reader will check the artwork before committing to edits.

[Chinese review](review.md) · [Verification record](audit.md) · [Blind votes](votes.csv) · [Usage](usage.csv) · [Method](method.md)

## Same task, three answers

Six fresh Codex judges scored three anonymous answers to the [same request](../yuanshi/goal.txt) on the same five illustrated stories and 104 original panels. Each judge saw one of six possible orders. The two older answers were rescored and their original production costs reused.

| Run | Score /100 | Highest votes | Elapsed | Role turns | Uncached input + output | Output alone | Including cached input |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| [Earlier skill discovery](../yuanshi-discovery/review.md) | 91.6 | 0/6 | 5m 32s | 8 | 134,533 | 21,936 | 1,996,301 |
| [Exhaustive verification](../yuanshi-extraction/review.md) | 98.0 | 5/6 | 10m 06s | 12 | 278,774 | 39,430 | 3,581,663 |
| [Lean verification](review.md) | 94.8 | 1/6 | 4m 51s | 8 | 148,459 | 20,372 | 1,968,250 |

All six scored lean above the earlier discovery answer. Lean gained 3.2 points and saved 41 seconds at a cost of 13,926 additional uncached input plus output tokens (+10.4%). Against exhaustive, lean saved 315 seconds and 130,315 tokens. The six judges together took another 1m 26s and used 178,838 uncached input plus output tokens, excluded from production.

The [predeclared targets](protocol.md) were mixed. Lean cleared the 30% token reduction and handled the known factual risk without prompting. It fell 0.2 points short of 95 and exceeded the two-point tolerance against exhaustive by 1.2 points.

## What the verifier caught and what the team missed

Five reviewers recorded 13 concerns. The editor read all five reports, checked for omissions while editing and escalated [one unresolved fact](flags.md). The earlier exhaustive workflow sent 84 issues, including 11 from an extra pass. A fresh verifier waited for the finished editor, checked the [frozen text](freeze.txt), the flagged question and [four required tests](check.md) across all five stories. It passed the first version unchanged. The [panel arithmetic](edits.csv) reconciles to 19, 10, 16, 19 and 13 panels, 77 in all.

- **张养浩, panel 17.** The source describes marked notes and relief vouchers. It leaves open exactly what one individual received. The reviewer flagged the ambiguity, the editor labeled the handoff an illustration in the same passage and the verifier confirmed the qualification. The story scored 96.7, up from 83.3 in discovery and close to exhaustive at 96.0.
- **哈剌哈孙, panel 19.** Five judges found that the lean advice repeated the caption about a capture while leaving the figures standing in a row. Exhaustive specified showing who was restrained. Lean scored 89.3 versus 96.7.
- **郭守敬, panels 11–12.** Lean showed the near gate opening. The far gate stayed closed in both pictures. Exhaustive showed each gate opening in turn and the boat moving through. Lean scored 92.0 versus 100.0 for the story. Judges also questioned the compressed survey maps.

The last two stories account for 3.07 of the 3.2 points lost. The [story three](roles/3.md) and [story five](roles/5.md) reviewers already proposed those weaker edits. Restoring every question would not necessarily have fixed them. For this task, a better specialist test is to cover the caption at the decisive transition and ask what change the reader can actually see. That test belongs in the editorial brief. It has not been benchmarked.

## How much did verification save?

The exhaustive verification and repair sequence used four turns and 105,879 uncached input plus output tokens. Lean used one turn and 23,203. That difference accounts for 63% of the total token saving. The rest came from earlier stages, including dropping a separate omissions pass. A future repair would reduce the savings.

There was one production run per approach. The planner also selected a different mix of specialist guidance, reviewers raised fewer questions and the editorial choices changed. This comparison cannot isolate the effect of routing alone. The six judges share a model. They measure editorial preference and do not establish how ordinary readers would respond. See the [per-story scores](quality.csv) and [raw ballots](ballots/).
