# Does a second review improve this tutorial?

[Fan-out script](fan-out.md) · [Direct handoff script](agent-world.md) · [OpenAI Docs script](openai-docs.md) · [Original two-way comparison](README.md)

**For a narrated business demo, I’d pick fan-out. For a beginner copying prompts as they watch, I’d keep the OpenAI Docs practice sequence.** The clearest improvement from fan-out was a concrete consequence for the shop and an independent task for the viewer at the end. The most important remaining weakness was when the viewer sees the prompt.

## What changed for the viewer

| Part of the lesson | Codex with OpenAI Docs | Agent World direct handoff | Agent World fan-out |
| --- | --- | --- | --- |
| 00:00 · Find the error | Starts with a shopper expecting a discount. The offer is on screen. | Reads both the offer and the faulty sign aloud. Easiest to follow without seeing the screen. | Asks what the ad promised and shows why a hypothetical $40 kettle sold for $20 would bring in $20 less. No actual sale or profit loss was measured. |
| 01:00–03:15 · Get started | Checks the workspace’s shared list as well as individual shares. Shows where to find help. | Gives precise copy boundaries and explains that sending a prompt leaves the invitation as a draft. | Gives both copy boundaries, says “no space” when typing the skill name and uses 19 as a clear maximum. Omits the workspace’s shared list. |
| 04:00–10:45 · Pick a workflow | Makes the choice concrete by asking if a shopping list can come before the menu. | Compares a dinner sequence with two planners working on separate days. | Connects different questions about a picnic to one identical question about dog care. Also compares a named writer to a specialist chosen for the task. |
| 10:45–11:30 · Recheck the promise | Brings the shopper back and asks whether the revised words would still mislead them. | Gives the viewer an item, discount and day checklist. | Returns to the kettle and checks each revised claim. Answers its own first question immediately, losing a chance for the viewer to decide. |
| 11:30–13:45 · Practice | Asks the viewer to pick a workflow, pauses, then opens the prompt. | Pauses before opening each prompt and reveals the answer in the same cue after the hold. | Gives four seconds to think and hides clues in the video. The person following along can still see answers in the prompt they paste. Ask first, then open the prompt. |
| 13:45–14:45 · Try it alone | Gives a recovery path and asks viewers to adapt a message they need this week. | Asks what readers might misunderstand and how to check it. | Asks viewers to swap Saturday mugs for Friday notebooks, then check whether the final wording was approved. It gives them a task they can grade themselves. |

## Checks on the three complete scripts

| Same test | OpenAI Docs | Direct handoff | Fan-out |
| --- | ---: | ---: | ---: |
| Rewritten cue pairs in original time slots | 77 | 77 | 77 |
| Fresh chats with original prompt text | 14 | 14 | 14 |
| Planned length | 14:45 | 14:45 | 14:45 |
| Narration words | 1,645 | 1,573 | 1,609 |
| Estimated words per minute | 111.5 | 106.6 | 109.1 |
| Planned silence per practice prediction | 3 s | 3 s | 4 s |
| Narration cues above 135 words per minute | 0 | 0 | 0 |

Each count uses the English narration cells, counting whitespace-separated words with at least one letter or number. Rates use the planned cue intervals. The four-second pauses fit the fan-out practice cues. No recording or user trial was made. The [rehearsal evidence](../Agent-World-Tutorial-Rehearsal.md) concerns the original 14 prompt runs, not viewer performance.

## Why the first run used direct handoff

The [writing brief](brief.md) asked for one complete script. It did not specify an Agent World workflow. At the time of this test, the routing rule in commit `6e777fe` asked the coordinator to choose the simplest fit when the user left the route open. The [current instructions](../../skills/agent-world/SKILL.md#plan-before-execution) give that decision to a dedicated planner. The coordinator took that to mean a sender could frame the assignment and one writer could finish it. That was a reasonable reading of the deliverable, though it left the teaching and storytelling judgments with one writer.

The earlier [review of the script](../Agent-World-Tutorial-Rehearsal.md#exact-instructions-for-the-script-review) used independent reviewers. That was a different run from the [full rewrite](agent-world.md). The initial comparison measured what Agent World chose by default for that particular brief.

## How this trial worked

I explicitly selected `multi-agent-fan-out` for a second full rewrite. The [brief](brief.md), [frozen input](source.txt), first two sections of the [rehearsal record](../Agent-World-Tutorial-Rehearsal.md) and intended audience were unchanged. The writing team received the frozen input and did not consult the other drafts or the current recording script.

1. **Lead** framed the business problem and assigned two reviews of the source and proposed approach.
2. **Beginner reviewer** checked the steps from setup to a finished invitation, possible points of confusion and recovery when a helper is missing.
3. **Story reviewer** checked the business consequence, workflow choices and how much silence each prediction could fit.
4. **Final writer** received both reports and wrote the entire script in one voice.

The two independent reviews happened before the rewrite. Neither reviewer approved the finished draft. I checked the result against the frozen source and both earlier candidates. The added reviews also added instructions and work, so we cannot attribute the differences to routing alone.

## Can a workflow use an existing skill?

**Yes, verified in Codex in a separate follow-up.** Agent World coordinated a sender and a receiver. The sender isolated the setup and recovery claims in the fan-out draft. I assigned the receiver `$openai-docs` by name without providing its file path. The receiver found the installed skill in its own catalog, read its instructions, checked official guidance and returned a timestamped review. The check happened after the comparison, so the draft above preserves its original wording.

Two useful findings came back.

- **01:10** · Check the [workspace’s shared skills as well as individual shares](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) before creating a new copy. That reduces the chance of installing a duplicate.
- **01:48–02:24** · OpenAI documents [selecting skills with the at sign](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills). The exact displayed name came from the rehearsal account. First-time installation was not tested.

[Codex subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents) describes skill inheritance and the ability to disable skills for individual agents. The coordinator should name the skill in the handoff, specify the evidence expected, and require the helper to disclose missing access. This test establishes that path in Codex. It does not establish that a ChatGPT web subagent has the same skill catalog.

### A prompt for the next full comparison in Codex

To measure the value of coordination, give a solo writer and a coordinated team access to the same documentation skill, source, evidence and brief. Then test whether a beginner can find the skill, finish the invitation and adapt the sale without help. The following is a suggested team prompt, not a claim that this additional full trial has run.

```text
Use $agent-world with multi-agent-fan-out. Use videos/comparison/brief.md
as the writing brief and videos/comparison/source.txt as the frozen input.
Have a lead frame the lesson. Have one reviewer use $openai-docs to check
setup and recovery against official sources. Have another reviewer test
the story, pacing and practice tasks from a beginner’s perspective.
If a required skill is unavailable, say so. The editor must wait for both
reports, resolve their findings and write one complete script. Preserve
the 14 tested prompts and wait to show each practice prompt until the
viewer has made a prediction. Do not create a video.
```
