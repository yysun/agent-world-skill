# Native subagents in ChatGPT web

## Summary

ChatGPT web completed five Agent World workflows with **16 visible subagent threads and 19 reported role turns** on GPT-6.2 Sol Medium. Instant reported that delegation was unavailable. All live prompts explicitly requested native subagents.

The [skill](../../../../../skills/agent-world/SKILL.md) now assigns a thread to each role when it first has work. The parent routes replies, sends returning roles back to their threads where supported, waits for required reports and checks approval of the current draft. If native execution is required but unavailable, the run pauses. Otherwise the parent discloses when it performs roles inline.

The world stays in chat. A checkpoint carries the work into another conversation with fresh threads. The skill makes no promise of durable per-role sessions or automatic recovery after interruption.

## Verification

### Live setup

On December 12, 2026, the in-app browser was signed out. Testing used one new conversation in an existing signed-in Chrome session on ChatGPT web. I attached the plain-text instruction body, requested a compact execution trace and limited the tasks to the supplied facts. No local project, separate API account or installed skill was used in the web chat. I restored Instant afterward.

**Control.** On Instant, the request required real subagents and explicitly prohibited simulation. ChatGPT reported that native subagents were unavailable and stopped with zero dispatches. I switched the same chat to GPT-6.2 Sol Medium and asked it to check the current capabilities again.

### What ran on Medium

| Task and input | Observed result | Threads | Turns |
| --- | --- | ---: | ---: |
| Debate mandatory registration before checkout with no conversion data. Require a rebuttal. | Pro → con → pro → judge. The judge kept guest checkout and proposed a test. | 3 | 4 |
| Review emailing a receipt after checkout. Request QA and security in parallel. | Lead → QA and security → collector. Both reviewers showed Done before the collector was observed Working. Its verdict covered accuracy, duplicate prevention and sensitive data. | 4 | 4 |
| Submit “All customers can export now.” Only beta testers exporting CSV was confirmed. | Writer → reviewer → writer → reviewer → final editor. The reviewer rejected the audience and missing format, then explicitly approved the revision. The editor returned “Beta testers can export CSV.” | 3 | 5 |
| Review a shopping list editable by anyone with a link. Ask QA and security for two failures and tests each. | Both reports reached one collector. The combined review contained four checks. | 4 | 4 |
| Write a six-word empty state for a separate bookmarks feature. | Sender → receiver. “Save your first bookmark to begin.” | 2 | 2 |
| **Total** | **Five completed workflows across four Medium requests** | **16** | **19** |

**Evidence.** The Subagents panel listed 16 completed threads. I inspected the pro thread’s final rebuttal and the reviewer’s approval. The chat traces reported three repeat turns across pro, writer and reviewer, consistent with the thread count. The parent reported sending both review assignments before waiting. The observations did not establish simultaneous execution, timing gains or strict context isolation.

### Failure and retest

The initial Medium request bundled the first three workflows. It ended after the debate, leaving two tasks unfinished. Separate follow-ups completed the receipt review and revision loop. Those follow-ups count as individual successes. The original combined request completed **1 of 3**.

I changed the instructions to track each requested workflow separately, continue after a verdict and distinguish dispatch order from observed overlap. I supplied those two changes in the same chat, then requested the shopping-list review and bookmarks copy together. The parent finished the review and started the sender without another user message. **2 of 2** completed in order with six new threads. The original three-task request was not replayed in a fresh chat.

### Local checks

- The skill validator and `git diff --check` passed. The skill directory and ZIP each contained only `SKILL.md`. The archived file matched the source byte for byte. The 7,254-character plain-text export matched its body. All ten built-in pattern names matched the legacy schema.
- The [source](../../../../../skills/agent-world/SKILL.md) tested locally was the working tree over `a8d6e86`, SHA-256 `ba50ddf3c3f8a2e9af34b6816bd57c703a6366b62b3beb011593571d9f1da4ae`.
- This repository has no executable test suite. Nine targeted tests in the separate runner repository passed with scripted backends. They established comparison behavior for sessions, joins, review and recovery. They do not count as ChatGPT tests.

## Notes

- To repeat a trial, supply the [instructions](../../../../../skills/agent-world/SKILL.md) and one table task. Ask for native subagents, a turn trace and a stop if delegation is unavailable. Inspect the Subagents panel alongside the answer. For the combined case, send the last two tasks in one message.
- The trials covered explicit delegation with attached instructions. Automatic activation, installation from ZIP, implicit delegation, thread loss and all ten patterns in live use remain unverified. Availability may vary by account and mode.
- No formal RPD verification review was recorded for this change. The results above are direct test evidence.
