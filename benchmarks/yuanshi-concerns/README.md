# Carrying specialist concerns into verification

**The updated review passed the four original criteria and all 44 additional checks after two targeted corrections.** The editor identified the document being signed in 《哈剌哈孙定宫变》 and removed the unsupported account of who gave one customer a marked banknote in 《张养浩赈关中》. Only lines 21 and 31 changed. The recommendation remains 87 panels.

[Corrected Chinese review](review.md) · [Initial findings](audit.md) · [Full recheck](recheck.md) · [Frozen version](freeze.txt)

This regression test starts where the five 《元史》 reviewers finished. It reuses the [five original reports](../yuanshi-discovery/roles/), [goal](../yuanshi/goal.txt), [review criteria](../yuanshi-discovery/check.md) and [source hashes](../yuanshi-discovery/inputs.sha256). The [original review](../yuanshi-discovery/review.md), prior scores and prior verdict remain unchanged.

## What failed on the first attempt

A fresh coordinator turned the original reports into [14 tests](trial/tests.md). The [first verifier](trial/audit.md) passed the unchanged review. It could trace the payment in panel 17 of 《张养浩赈关中》 to the corresponding caption. That established what the caption said. It left open whether the historical excerpt supported it. The source under review was serving as its own proof.

The [initial rule](trial/engine.txt) required evidence per concern. The [second rule](second/engine.txt) asks what the audience would actually see after applying the advice. A disputed fact needs independent support or a qualification where it appears. A caveat elsewhere is insufficient.

## Second replay

A new coordinator read all five reports, the original goal, acceptance criteria and excerpts without the merged review or previous verdicts. It wrote [11 tests](second/tests.md) covering the five stories. The eighth traces the payment from refusal to redemption and asks whether the reader could infer an undocumented connection between two forms of relief. The verifier received the same unmodified review as in the first attempt. It did not receive specialist reports, previous verdicts or scores.

The [second audit](second/audit.md) blocked the result for two unrelated problems in the court and canal stories. It still accepted the payment because the verifier could explain that this was an illustrative detail. A reader of the proposed caption would not see that explanation. The check about the relationship between the instruments had lost the narrower question of who supplied this customer's banknote.

## Final rule

The [updated skill](engine.txt) requires the coordinator to compare tests against the exact doubts in the reports, including first impressions. For a disputed claim the verifier has to show the actual wording alongside independent evidence or a qualification visible to the reader. The coordinator must reject a check that answers a different question.

A fresh coordinator produced [43 proposed checks](proposed.md). The source of the marked notes in the treasury and the relationship between notes and vouchers were separate items. Neither item required evidence of the specific handoff to the pictured customer. During the coordinator's comparison with [the fourth report](../yuanshi-discovery/roles/4.md), I added that question to the [44 checks sent for verification](tests.md). This was a targeted intervention informed by the earlier failure. It tests whether a precise check works when carried forward. It does not demonstrate reliable automatic extraction of every concern.

The [verifier](audit.md) rejected the implication in panel 17 and the unclear object of the signature in the third story. It passed 42 other checks. A [separate single-story exercise](focus.md) also separated banknote origin from voucher usage, but still did not isolate the individual handoff as clearly as the coordinator's additional question.

## A separate example

In a short simulation, the sole source promised shipping by Friday. A headline promising arrival by Friday failed despite a caveat in the body. A headline promising shipping passed that particular check. The simulated reviewer also flagged an unsupported statement about delivery dates varying. A word choice preference stayed optional. A bare PASS with no evidence left the work unverified.

A [second simulation](receipts.csv) with the final skill retained an early question about when the recipient would get a parcel. Even when a specialist later suggested shorter wording, a promise of same-day arrival failed. The source committed to dispatch. The simulation also distinguished when a customer placed an order from when the seller received it.

## Scope

This is a targeted replay of reconciliation and verification in native Codex threads. The [receipts](receipts.csv) record times, returned images and text matches in tool outputs. The engine marker covers the coordinator and independent verification sections. No new blind quality score or ChatGPT app installation is implied.
