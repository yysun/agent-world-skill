# Agent World tutorial rehearsal

[Beginner’s script and copyable prompts](../examples/Agent-World-Tutorial-Script.md) · [Workflow definitions](../skills/agent-world/SKILL.md)

This rehearsal covers Chats 01–14. The updated tutorial opens with a separate [goal-only starter](verification/starter.md), tested in Codex so far. The [script comparison](verification/README.md) and [three-level benchmark](levels/README.md) cover all 15 demonstrations.

## What we tried

On December 15, 2026, we used the skill in two ways. First, a team reviewed the script using the local instructions in Codex. Then we selected the installed **agent world** skill in ChatGPT and ran the 14 examples on **6.2 Sol Medium**, each in a fresh chat. We checked the answer against the task and counted roles marked **Done** in the Subagents panel. The chats used an existing installation. We did not test creating the skill from scratch.

## What happened in ChatGPT

All 14 chats returned an answer. The Subagents panels showed 48 completed roles in total. The table counts separate helpers. A helper can reply more than once. Where the reply described a handoff or a reused thread, that detail comes from the chat’s report. The panel alone does not establish message order or simultaneous work.

| Chat | Helpers | What to look for in this take |
| --- | ---: | --- |
| 01 · Invitation | 2 | The organizer and writer finished. The invitation kept Saturday, 3 pm and Oak Park and came in under 20 words. |
| 02 · Dinner | 5 | The team chose chickpea and spinach curry with rice. It checked the shopping list for six servings. |
| 03 · Rainy picnic | 4 | The plan cost $64. A $14 packed lunch brought it to $60. Eating indoors depended on museum rules and seating. |
| 04 · Trips | 3 | Only the lake met both limits at $280 and two hours. |
| 05 · Adoption | 5 | Three perspectives led to a concrete question about reliable weekday care around midday. |
| 06 · Receipt | 2 | The router chose order support. The two-sentence draft gave the correct path through Orders. A different suitable specialist can also work. |
| 07 · Shopping | 4 | All four stage labels appeared. The checked list was milk, bread, apples, in that order. |
| 08 · Family car | 3 | Four replies. The buying advocate returned. The judge highlighted mileage terms and total cost over the same period. |
| 09 · Cabin | 4 | Walking and games on Saturday, reading and a picnic on Sunday. Finished at 2:30 pm. Focus the shot on the schedule and skip unrelated illustration cards. |
| 10 · Restaurant | 3 | The coordinator asked the researcher, who asked the critic. They finished in three replies and proposed timing the order, kitchen and delivery stages. |
| 11 · Sale | 3 | Five turns. The reviewer rejected the first line and approved “Half-price mugs this Saturday!” after revision. The editor kept it unchanged. |
| 12 · Checkout | 3 | Four replies. The judge favored guest checkout and named a reason to reconsider. There was no sales evidence to settle the question. |
| 13 · Receipts | 4 | The final answer combined checks for delivery errors and wrong recipients. These were proposals. No email was sent. |
| 14 · Export | 3 | Five turns. After rejection, the same writer and reviewer returned. The editor returned “Beta testers can export CSV files.” |

## Exact instructions for the script review

The original prompts below retain the old file path. Use the [current script](../examples/Agent-World-Tutorial-Script.md) for a new review.

In the first review the parent coordinated the local skill’s `multi-agent-fan-out` workflow. The lead spoke first. The two reviewers worked independently. The collector received both reports before recommending edits. These four messages were the role instructions, in dispatch order.

### Lead

```text
You are the lead role of the user's requested Agent World skill multi-agent-fan-out workflow. Only perform this lead turn. Read videos/Agent-World-Tutorial-Script.md and skills/agent-world/SKILL.md in the workspace. Brief two reviewers on how to test this script for first-time nontechnical ChatGPT users and for correct workflow routing, respectively. Give each 2-3 concrete acceptance checks and a focus, then hand off to QA and workflow reviewer via the parent. Do not delegate, use a browser, write files, or make video. Return at most 150 words.
```

### Beginner experience reviewer

```text
Agent World multi-agent-fan-out, QA role. Only read videos/Agent-World-Tutorial-Script.md. Lead brief: walk through setup and invitation using only the script as a first-time nontechnical ChatGPT user. Flag missing clicks, terms or copy steps. Jump to 04:45. Can a beginner start a fresh chat, select the skill and check both $4 overrun and rain? Can they recover if Skills or Subagents is missing and recognize incomplete results? Return independent script findings, timestamps, viewer impact and smallest corrections for the collector, under 200 words. No nested delegation, UI, edits or video.
```

### Workflow reviewer

```text
Agent World multi-agent-fan-out, workflow reviewer role. Read videos/Agent-World-Tutorial-Script.md and skills/agent-world/SKILL.md. Lead brief: trace 14 prompts, entry roles, required reports and final recipients. Verify shopping list tokens, debates’ returning speaker, restaurant’s six-reply limit. Confirm announcement examples require the same writer and reviewer and explicit approval before unchanged delivery. Return independent script findings for the collector, timestamps, viewer impact and smallest corrections in under 200 words. No nested delegation, UI, edits or video.
```

### Collector

```text
You are the collector role in an Agent World multi-agent-fan-out dogfood of videos/Agent-World-Tutorial-Script.md. Only perform this role, no edits, UI or delegation. Both independent script reviews are in. QA: after Shared with me install, skip editor, explain skill saved vs shown names, link access guide/workspace issues, first try/absent Subagents vs incomplete, include direct-jump spoken cue at rainy picnic. Require both findings, original $64 incl $4 over and rain, revised total and shelter. Routing review: all 14 routes fit. Shopping ask [STATE=INTAKE] etc, restaurant clarify @name on own line and six replies, sale and export recheck by same reviewer and require explicit approval of latest revision then unchanged editor. Other joins & debates OK. Consolidate into a prioritized list of minimal concrete revisions for nontechnical users, identify what should depend on live tests. Hand off to parent under 180 words.
```

## Earlier opening comparison

**Superseded by the [full-script comparison](comparison/README.md).** This earlier experiment tested a family story against ordinary ChatGPT. The current tutorial opens with a shop promotion. The family outing remains a separate practice example in chat 03.

We gave two fresh ChatGPT chats the same facts and the same 95–115 word writing brief on Medium. We looked for a reason to keep watching, a plain explanation of the skill, and a solution that preserved the budget and the unknown museum policy. The first chat received only the brief. For the second we selected **agent world** and put the following instruction above the brief, separated by a blank line.

```text
Run multi-agent-fan-out with a separate native subagent for each role. Stop if unavailable. A lead prepares a draft. Two independent reviewers check beginner appeal and factual accuracy respectively. A final editor waits for both reviews and returns only the improved voiceover.
```

### Shared brief

```text
Write a compelling first minute of a ChatGPT tutorial for someone who has never used an AI skill. Give only the English voiceover in 95–115 words. Make people want to try it. Avoid technical jargon. Explain what Agent World is, why it helps and how it works through this example. No setup steps yet. Use only these facts.

Agent World is a skill you save once in ChatGPT that coordinates separate AI assistants in one chat. We already have a family day plan. The limit is $60. The museum costs $36, travel $10 and an outdoor picnic $18. Rain is forecast all day. In a real run a lead sent our plan to a budget checker and a weather checker independently. A final helper used both reports to suggest a $14 packed lunch inside the museum, provided outside food and seating are allowed. This is a suggestion, not a verified museum policy.
```

### What the two openings showed

| Check | Ordinary ChatGPT · 107 words | Agent World · 114 words |
| --- | --- | --- |
| Reason to watch | Asked the viewer to imagine an AI team. | Opened with a question about a team of helpers. |
| Beginner explanation | Explained one saved skill, a single conversation and two independent checks. | Explained the same idea and showed which helper assigned the checks. |
| Can the viewer check the math? | Gave the $64 total and $14 replacement lunch. Left the individual costs and revised total implicit. | Named all three costs, the $64 total and the revised $60 total. |
| What still needs checking? | Flagged seating and permission to bring food. Treated forecast rain as a certainty. | Retained the forecast and flagged seating and permission to bring food. |

**Earlier editorial decision.** Use the four-helper explanation and the budget calculation from the reviewed version. Open with the viewer’s own challenge to spot two problems. Both generated versions started with the product. That draft put the plan first so viewers can try solving it before they hear the answer.

**What remains unknown.** The comparison used one prompt per approach. The extra review instructions, number of assistants and normal variation could all affect the result. Ordinary ChatGPT was the baseline. The OpenAI Docs skill helped with product instructions earlier and was outside this writing comparison. We have no evidence yet about viewer preference or unaided completion.

**A small first-viewing test.** Give first-time viewers one opening each, without identifying which version they saw. After a minute, ask what the skill did and what the family still needs to check. Then let each person try the invitation without coaching. Record who selects the skill, finds the two completed helpers and checks the invitation without help. Ask where they wanted to pause or skip ahead. Track interest and task completion separately.
