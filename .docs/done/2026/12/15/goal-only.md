# Goal-only tests in ChatGPT

On December 15, 2026, I ran nine fresh ChatGPT web chats with GPT-6.2 Sol Medium across four revisions of the installed Agent World skill. I selected Agent World and supplied one goal per chat. No prompt specified a workflow, a specialist skill to load or a list of success criteria. I checked the plans as they appeared, the native Subagents panel, individual role responses and the delivered text. I restored the original Instant setting afterward.

## Four goals

1. Fix our shop sign “Everything is half price!” for a sale on mugs this Saturday at 50% off.
2. Draft a reusable ChatGPT skill for shop staff to catch misleading sale signs before printing, using “Everything is half price!” and our half-price mug sale this Saturday as the example.
3. Help our shop decide whether to extend Saturday’s half-price mug sale through Sunday. We have 30 mugs left, each costs us $6 and normally sells for $16. We want to clear stock but protect margin.
4. Get our customer announcement ready for sign-off by product and support. Our draft says “Everyone can export files now.” The release notes confirm that beta testers can export CSV.

## Observations by revision

| Revision | Goal | Native threads | What happened |
| --- | --- | ---: | --- |
| Initial | Sign | 2 | The direct handoff checked product, discount and day. The coordinator added “only” to the copywriter’s answer without supporting evidence. |
| Initial | Skill draft | 2 | A writer and one reviewer checked scope, timing and usability. The reviewer combined the checks. |
| Initial | Pricing | 3 | Pro, Con and Judge considered margin, stock and uncertain demand. At half price, gross profit per mug is $2 compared with $10 at full price. The judge recommended a conditional discount. |
| Preserve final wording and separate votes | Sign | 2 | The delivered sign matched the writer’s text and omitted the unconfirmed restriction. |
| Same | Skill draft | 3 | A writer, reviewer and editor preserved an unsupported “only” in a worked example. |
| Same | Announcement | 4 | Writer, Product, Support and Editor. Both reviewers rejected unsupported exclusivity in version 1 and approved version 2, “Beta testers can export CSV files.” Real team sign-off remained pending. |
| Check examples against source facts | Sign | 2 | The two-line answer matched the receiver’s wording, “50% OFF MUGS” and “THIS SATURDAY”. |
| Same | Skill draft | 5 | Accuracy, usability and print readiness each approved the draft. The example was correct. A final editor changed two instructions after approval despite a claim of unchanged wording. |
| Skip automatic final editor | Skill draft | 2 | The writer produced the skill and one reviewer approved it. The 732-character visible draft matched the delivered text after normalizing whitespace and removing display formatting. The reviewer combined several checks. |

## What the tests establish

The coordinator identified success checks in advance and selected different routes for different goals. The native panel showed distinct threads. The writer and reviewer in the last run each reported reading or loading `skill-creator` and described applying it to naming, concise instructions and the worked example. ChatGPT exposed their reports without an independent skill-load log. The draft was never installed.

The changes addressed observed failures. Only the reusable skill goal was replayed on the final revision. These trials do not establish a fixed reviewer count, a quality advantage over another method, or a guarantee that the host will load any particular specialist. If separate sign-offs matter, name the required reviewers and check their verdicts on the same version before acting.
