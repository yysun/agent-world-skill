# Does Agent World improve a full tutorial rewrite?

**Blind quality tied at 23.5/25.** The solo writer finished 12.2 seconds sooner. Agent World used 51.3% more total tokens and twice as many uncached input tokens. For this tutorial, use one writer with both skills and check claims against the tested prompts before recording.

The strongest reason to use Agent World here is a real correction. At 13:00 the original script and the [solo draft](solo.md#at-1300) claim that **only** beta testers can export files. The tested prompt confirms that beta testers can export CSV files. It says nothing about anyone else's access. The [Agent World draft](agent-world.md#at-1300) preserves that distinction. Both judges caught the problem independently. One trial cannot tell us how reliably either method would catch it again.

## What the judges saw

Two fresh model reviewers read the full scripts as A and B. Each received the same [review instructions and evidence](blind-brief.md). A random draw set the first order and the second reviewer saw the reverse. The copies matched the submitted files byte for byte. Reviewers saw no production method, timings, usage or other review. Both scorecards were locked before decoding the labels.

| Judge | Label | Method revealed afterward | Clarity | Engagement | Accuracy | Completeness | Unaided use | Total |
|---|---|---|---:|---:|---:|---:|---:|---:|
| 1 | A | Agent World | 5 | 4 | 5 | 5 | 4 | 23 |
| 1 | B | Solo | 5 | 5 | 4 | 5 | 5 | 24 |
| 2 | A | Solo | 5 | 5 | 3 | 5 | 5 | 23 |
| 2 | B | Agent World | 5 | 5 | 5 | 5 | 4 | 24 |

The [rule fixed before writing](rubric.md) required both judges to favor the same structurally valid draft by an average of at least two points. Each preferred the second draft by one point. That pattern is compatible with an order effect. Two ballots cannot establish one. The judges used the same model, so they may share biases. No first-time viewer took a usability test.

### Details that changed the scores

- **Judge 1 favored solo.** The [opening](solo.md#at-0000) asks the shopkeeper to take a loss or disappoint a shopper, then reveals that the mistake was planted. At 08:51 the viewer checks whether the speaker answered an objection or repeated an argument. At 12:15 the viewer has to discover how a delivered email can still cause harm. The team gives away the privacy angle and at 02:37 shows “Don’t send it” above the button the viewer should click. The strongest case for the team was its accuracy at 13:00.
- **Judge 2 favored Agent World.** The [opening](agent-world.md#at-0000) makes the Friday kettle discount hypothetical. At 06:25 and 08:40 the script connects earlier examples to the difference between splitting up checks, collecting opinions and debating. At 10:33 it explains why proposed measurements cannot establish the cause of a delay. The unsupported “only” at 13:00 cost the solo draft two accuracy points. The strongest case for solo was recovery guidance at 13:33 and in the closing guide.

**Practical edit before recording.** Keep the solo prediction and recovery steps. For the export exercise, put “Confirmed · Beta testers can export CSV files” on screen. Say “We know beta testers can export CSV files. What does the announcement promise that we haven’t checked?” Both benchmark drafts and the [working tutorial](../../examples/Agent-World-Tutorial-Script.md) remain unchanged.

## Time and usage

| Measurement | [Solo](solo.md) | [Agent World](agent-world.md) | Change vs. solo |
|---|---:|---:|---:|
| Elapsed time | 4m 55.5s | 5m 07.6s | +4.1% |
| Sessions including coordinator | 1 | 5 | +4 |
| Cached input tokens | 1,771,263 | 2,650,724 | +49.7% |
| Uncached input tokens | 67,307 | 135,952 | +102.0% |
| Output tokens | 16,011 | 18,440 | +15.2% |
| Uncached input plus output | 83,318 | 154,392 | +85.3% |
| All tokens including cached input | 1,854,581 | 2,805,116 | +51.3% |

[Per-session usage and UTC timestamps](usage.csv) come from Codex task start, completion and token usage records on December 15, 2026. Each final cumulative count matched the sum of its usage events. Elapsed time covers writing, tool use, checks and waiting. The team clock runs from coordinator start to coordinator completion. Its token totals include the coordinator and all four role sessions. Repeated context counts each time the model processes it. Caching depends on the session. These measurements do not establish a dollar cost or subscription quota impact.

The two judges together took 23.457 seconds from first start to last finish and used 318,869 tokens, including 271,142 cached input, 46,373 uncached input and 1,354 output. Review, benchmark setup and report preparation are excluded from the two writing runs.

## What was held constant

Both runs used the same [full writing prompt](prompt.md), [frozen original](../comparison/source.txt), [rehearsal evidence](evidence.md), model (`gpt-6.3-astra`, high reasoning), ten-minute limit and specialist checks. Both used `openai-docs` with the two specified OpenAI guides and `video-spec-builder` with the pacing and scene references. The only planned changes were the execution instructions and output path. Each method produced one complete draft in a fresh Codex context.

- **Solo** applied both skills in one session and checked its own work.
- **Agent World** used [multi-agent-fan-out](../../skills/agent-world/SKILL.md). A coordinator dispatched a lead, separate product and story reviewers, and a writer who combined their reports. The runs started 4.838 seconds apart and shared agent capacity. The story reviewer had to wait until the product reviewer finished. The observed time includes this delay. It cannot predict fully parallel performance.

Both files passed structural checks. They each changed all 77 screen directions and all 77 narration cues, preserved the 18 timed chapters and 14:45 duration, kept all 14 prompt blocks verbatim in order, and included fresh-chat steps in each demonstration. Original navigation targets and local links resolve. Both include setup, recording notes and three timed prediction pauses.

| Script measure | Solo | Agent World |
|---|---:|---:|
| Narration words | 1,526 | 1,564 |
| Average words per minute across 14:45 | 103.5 | 106.0 |
| Highest estimated words per minute in a cue | 120 | 120 |
| Silent prediction time per exercise | 4 seconds | 5 seconds |

Word counts treat caption breaks as spaces and count each spoken initial separately. Peak rates allow for the explicit silent intervals. This was a writing benchmark. The 14 demo chats came from the earlier rehearsal. First-time installation and spoken delivery remain untested. No video was created.
