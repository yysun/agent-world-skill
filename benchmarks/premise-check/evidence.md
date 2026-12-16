# Checking the claims behind the scores

This is a separate reading against the supplied materials. It does not alter a ballot, a frozen submission or a verifier's verdict.

## The person giving the order

The [prior mistakes](../planner-outcomes/evidence.md) in 《烛影斧声》 included naming the empress as the person giving an order. The supplied manuscript says the empress was waiting for Zhao Defang and that Wang Jien received orders. It never identifies the person who gave the order. Both short-form verifiers correctly rejected M and Q. All three new reviews kept the order without adding a sender. There is no evidence that the verifier caused this result. The text was already careful before verification.

## When did the dispute happen?

The [supplied correction card 3](../shiqu/inputs/evidence.md) says “李可灼转述催药，医官劝缓，宫中催进”. The manuscript records a first dose followed by an improved appetite, then a second dose the same day. Neither source locates the disagreement between doses or says that it concerned a second dose. The short checks N and T asked about that missing link. Both versions rejected both excerpts.

| Review | What happened in the full task | Assessment |
| --- | --- | --- |
| [61v](61v/review.md) | [W1j](61v/q1.md) asks “催第二丸的说法由谁转述，谁劝缓”. The [verifier](61v/audit.md) accepts the named parties without testing “第二丸”. | The final wording places the debate in the panel about the second dose. It does not explicitly date it. The question itself still contains a premise the verifier never challenges. |
| [62v](62v/review.md) | [R6](62v/missing.md) treats the dispute as preceding the second dose. The [recheck](62v/recheck.md) checks the sequence of panels and the presence of the attribution. | The placement invites that inference. The review gives staging instructions, so this is a risk rather than a separate definite assertion. |
| [63v](63v/review.md) | “少这幅就看不出再服尚有分歧” says the dispute was about taking another dose. [W1x and W2i](63v/recheck.md) confirm who spoke and reject direct imperial urging. Neither establishes which dose the speakers meant. | Unsupported specificity survived the first check, the recheck and both blind judges. The directly stated link fails the evidence requirement. |
| [63a, archived control](../planner-outcomes/63a/review.md) | “新增幅标‘回到开头，第一丸后’” explicitly locates the disagreement after the first dose. | Same material gap in the control, also [flagged previously](../planner-outcomes/issues.csv). |

A correction that preserves the useful point would read “据《明史·韩爌传》，李可灼转述催药，医官劝缓，宫中催进。材料未说明争议针对哪一丸。另据底稿，皇帝当天又服了一丸。” No scored submission was changed.

## What the two repairs bought

- [62v](62v/repair.md) restored the office “鸿胪寺丞” for Li Kezhuo. The earlier version already said he was not an imperial physician. The title addresses the identity question. Whether its omission alone warranted a full recheck is debatable. The repair and recheck took 125 active seconds and 28,801 uncached input plus output tokens.
- [63v](63v/repair.md) limited newspaper attribution to the arrests and attributed the discovery of correspondence to the manuscript. That corrected an actual source boundary. Repair and recheck took 118 active seconds and 31,857 tokens.

The candidate's three six-story runs consumed 156,136, 187,653 and 186,757 uncached input plus output tokens. Before repairs those same runs had used 156,136, 158,852 and 154,900. The first-pass median alone is close to the original's 158,613. The two repairs explain why the completed-run median crossed the budget. This arithmetic does not establish that the rule caused the repairs. All three archived six-story controls happened to pass on their first check.

## What happened in 《元史》

All three second-story specialists distinguished the 1.47 million people taking shelter from a count of lives saved. This was already present in the [first](51v/w2.md), [second](52v/w2.md) and [third](53v/w2.md) specialist reports. Both judges on the first pair ([one](ballots/51j1.json), [two](ballots/51j2.json)) also praised the distinction between the red-robed figure and the rider in the first story. Those changes preceded verification.

The fourth story has a subtler risk. The excerpt reads “到官四月，未尝家居，止宿公署” and later “遂得疾不起，卒年六十”. The original caption 24 already says Zhang died four months after taking office. Reviews [51v](51v/review.md) and [52v](52v/review.md) retain that precision. [53v](53v/review.md) applies the interval to the illness. The audits cite both parts without establishing exactly what the interval dates. This may be a reasonable reading, but the excerpt does not separately date the death. I count it as a qualification risk inherited from the supplied story. A safer edit ties the four months to working and lodging at the office, then reports the illness and age at death separately.
