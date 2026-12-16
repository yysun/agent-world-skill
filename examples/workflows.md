# Agent World prompts

[Beginner tutorial](Agent-World-Tutorial-Script.md) · [Install or update Agent World](../README.md#install-or-update) · [Download the skill text](Agent-World.txt)

These extra examples cover ten built-in workflows, one custom review and [three practice tasks](#practice-in-three-new-chats). Each example includes a prompt and a way to check the result.

### Follow along

1. Start a **new chat for each example**. Choose a mode that supports native subagents.
2. Type `@agent` and select **Agent World** under Skills. If you haven't installed it, attach [Agent-World.txt](Agent-World.txt) and say “Use the attached instructions.”
3. Paste one prompt and send it. Open the Subagents panel and compare the handoffs with the check below the prompt.

In Codex with the skill installed, replace “Agent World,” with `$agent-world`.

### Workflow examples

| Workflow | Task |
| --- | --- |
| [Combine patterns from a goal](#combine-patterns-from-a-goal) | Schedule two teams sharing one lift |
| [Direct handoff](#direct-handoff) | Write an empty state |
| [Sequential pipeline](#sequential-pipeline) | Build a seat counter |
| [Fan-out](#multi-agent-fan-out) | Review shared editing |
| [Fan-in](#fan-in-collector) | Explain a signup drop |
| [Broadcast](#broadcast) | Test one question |
| [Intent router](#intent-router) | Find the right specialist |
| [State token](#fsm-state-token) | Clean a list of tags |
| [Debate](#debate-ping-pong-loop) | Decide on registration |
| [Orchestrator and workers](#orchestrator-worker) | Write a release note |
| [Free mention](#free-mention) | Pick the next bug fix |
| [Custom route](#custom-dag) | Review an export claim |
| [Practice 1](#1-challenge-a-proposal) | Challenge a proposal |
| [Practice 2](#2-review-email-receipts) | Review email receipts |
| [Practice 3](#3-check-the-revision-loop) | Check the revision loop |

These examples require native subagents so you can check the handoffs. If delegation is unavailable, stop there or explicitly ask for an inline walkthrough. The checks below describe what to look for in a successful run. You can change the scenario and keep the routing instructions.

## Combine patterns from a goal

**Give the planner the problem and the constraints.**

```text
Agent World, make one feasible move schedule for two teams sharing a lift.
Have each team lead assess only their own job sheet before combining them.
One collision or missed deadline cancels the move.

We have one lift from 09:00 to noon. Jobs can't overlap or be split.
There is no setup time or overtime.
Room A requests 09:00 for 80 minutes. It can start later but must finish by noon.
Room B requests 09:30 for 50 minutes. It cannot start earlier and must finish by 10:30.

Give start and end times, idle minutes and reasons for moving either request.
Use only these facts. Do not make bookings.
```

Check that both leads report before the schedule is assembled. B can run from 09:30 to 10:20, followed by A until 11:40. That leaves 50 idle minutes. Other feasible times are possible. In our [test](../.docs/done/2026/12/15/workflow-composition.md), the planner requested an independent check because a collision would cancel the move.

## direct-handoff

**Get one finished line of copy.**

```text
Agent World, run direct-handoff with native subagents only. The sender
should brief a UX writer on an empty bookmarks list. Readers can save
a page by tapping the star. Have the writer deliver one friendly line
of exactly six words that tells readers what to do. Use no other tools.
Show the handoff and word count, then the line on its own.
```

Check for two turns. The sender frames the task and the writer supplies the six words.

## sequential-pipeline

**Turn a requirement into a reviewed deliverable.**

```text
Agent World, run sequential-pipeline with native subagents only.
Write a JavaScript function remainingSeats(capacity, booked). Both
inputs are nonnegative integers. Overbooking must return zero.
Intake defines acceptance criteria. The architect chooses the rule.
The builder writes the function. The reviewer checks (8, 3), (8, 8)
and (8, 10) by inspection. The final role delivers the function and
a table of expected results. Show the five role turns in order.
Use no other tools and do not run code.
```

Check for five role turns and expected results of 5, 0 and 0. The reviewer should describe a manual check.

## multi-agent-fan-out

**Get independent reviews before making a launch decision.**

```text
Agent World, run multi-agent-fan-out with native subagents only.
Anyone with a link can edit a shared shopping list. Have the lead
brief QA on conflicting edits and security on unintended access.
Dispatch both before waiting. Each should propose two distinct
failures, a test for each and the expected safe outcome. Wait for
both reports, including objections, before sending them to one
collector. Return four checks and a launch verdict. Show the actual
order of dispatches and replies. Use no other tools.
```

Check that the collector received both reviews. Dispatching both before waiting does not establish that their execution overlapped.

## fan-in-collector

**Separate what the numbers show from what they might mean.**

```text
Agent World, run fan-in-collector with native subagents only.
Before a signup redesign, 80 of 100 visitors finished signup. After
it, 90 of 150 finished. We have no traffic source or experiment data.
Have the researcher calculate both completion rates. Pass the
figures to the analyst for interpretation. Give the collector both
the original figures and the analyst’s report in one handoff.
Show a compact trace, then give the collector’s recommendation
and one missing fact that could change it. Use no other tools.
```

Check that the analyst used the researcher’s figures. Completions rose by 10 while the rate fell from 80% to 60%. The data alone cannot establish the cause.

## broadcast

**Ask the same question from three perspectives.**

```text
Agent World, run broadcast with native subagents only. Have the
broadcaster prepare the question below verbatim. Send it to the
researcher, critic and planner before waiting for replies.

“In five onboarding sessions, three people skipped the tutorial.
All five completed their first task. Should we remove the tutorial,
and what evidence would change your answer?”

Keep replies independent and under 40 words each. Use no other
tools. After all three reply, have the collector identify the main
disagreement or shared uncertainty and recommend one next step.
Show the route and each role’s position in one line per role.
```

Check that all three recipients got the same question and that the collector considered every reply.

## intent-router

**Send a request to one specialist.**

```text
Agent World, run intent-router with native subagents only. Choose
exactly one of docs, code or ops to answer this request.

“The export feature works. People keep asking where it is. Write
a two-sentence help entry explaining how to open Reports, choose
Export and select CSV.”

Show the selected route and a short reason, then the specialist’s
answer. Do not call the other specialists or use any other tools.
```

Check for router → docs. Only two roles should take a turn.

## fsm-state-token

**Make each stage of a task visible.**

```text
Agent World, run fsm-state-token with native subagents only.
Clean this list of tags in chat, preserving first appearance.
Input is [" Blue ", "RED", "blue", " ", "Red", "green"].
The state_router opens with [STATE=INTAKE]. The planner states the
rules under [STATE=PLAN] for trimming, lowercasing, dropping blanks
and removing duplicates. The executor applies them under [STATE=EXECUTE].
The reviewer checks the output against the input under [STATE=REVIEW].
Show each role and state in order, then the checked list. No other tools.
```

Check for four stages in order and `["blue", "red", "green"]` as the reviewed result.

## debate-ping-pong-loop

**Challenge a proposal before deciding.**

```text
Agent World, run debate-ping-pong-loop with native subagents only.
Should we require registration before checkout? We have no conversion
data. Give pro the opening case, con the strongest objection, then
bring pro back to rebut it before the judge rules. Limit the run to
four turns and each reply to 45 words. Use no other tools. Show the
turns, including whether pro’s thread was reused. End with the judge’s
decision and one observation that would reverse it.
```

Check for pro → con → pro → judge. The verdict gets the last available turn. Either decision needs to account for the missing data.

## orchestrator-worker

**Divide a deliverable into different pieces.**

```text
Agent World, run orchestrator-worker with native subagents only.
Draft a release note for scheduled reports. Team admins can schedule
one weekly CSV email per workspace. Delivery is Monday at 09:00 UTC.
The orchestrator should assign worker_a the headline and benefit,
and worker_b the eligibility, limit and timing. Dispatch both before
waiting. Have the synthesizer combine both replies into one release
note of at most 45 words. Show who owned each piece, then the note.
Use no other tools and do not publish.
```

Check for two distinct assignments and one combined note that preserves the admin restriction, frequency, workspace limit and time zone.

## free-mention

**Let the team decide who should speak next.**

```text
Agent World, run free-mention with native subagents only. Start with
the coordinator. We can fix one issue this week. Eight users reported
a confusing label with a workaround. Two reported losing a draft with
no recovery. Which issue should we tackle first?

Let the coordinator, researcher and critic choose their own handoffs.
To continue, put one peer’s name (e.g. @critic) on its own line
followed by one question. Any role may finish with a decision and the fact
most likely to change it. Use at most six turns and no other tools.
Show the actual mentions and how the run ended.
```

Check each handoff against the three roles. The path can vary. If the sixth reply still asks for another turn, expect `turn_limit_reached`.

## custom-dag

**Send a rejected draft back for revision and review.**

```text
Agent World, run custom-dag with native subagents only. Start with
the writer, who must submit “All customers can export now.” verbatim.
The only confirmed fact is that beta testers can export CSV.

Writer → reviewer on every draft. The reviewer must check audience
and format. REJECT sends specific feedback to the same writer for
revision. Only APPROVE on the current draft sends it to the final
editor, who returns that draft unchanged and ends the run.

Reuse returning threads where supported. Limit the run to six turns.
Show a compact trace of roles, new or reused threads and decisions.
After the trace, show only approved copy. If blocked, report why.
Use no other tools and never publish.
```

Check for rejection of the first draft and a fresh review of the revision. A successful one-revision run takes five turns. “Beta testers can export CSV.” satisfies the brief.

## Practice in three new chats

These are the final three exercises in the tutorial. Attach the same instructions in each chat and append the [follow-along line](#follow-along) to each prompt.

### 1. Challenge a proposal

```text
Agent World, run debate-ping-pong-loop with native subagents only.
Should registration be required before checkout? There is no conversion
data. Pro opens, con challenges, pro rebuts and the judge decides.
Show the actual role order, thread reuse and turn count. No other tools
or actions.
```

Check for a rebuttal from the original pro thread and a verdict on turn four.

### 2. Review email receipts

```text
Agent World, run multi-agent-fan-out with native subagents only on
emailing a receipt after checkout. After the lead’s brief, dispatch QA
and security before waiting. Give both reports to one collector for a
verdict. Show role order, turn count and thread reuse. Distinguish
dispatch order from observed overlap. No other tools or actions. Do
not send email.
```

Check that the collector covered both delivery and privacy, and that no email was sent.

### 3. Check the revision loop

```text
Agent World, run custom-dag with native subagents only. The writer must
first submit “All customers can export now.” verbatim. The only confirmed
fact is that beta testers can export CSV. The reviewer checks each draft.
A rejection returns feedback to the writer for revision and another
review. Only approval of the current draft lets the final editor return
it unchanged. Show roles, turns and thread reuse. No other tools or actions.
```

Check that the same writer and reviewer returned, then compare the final line with the approved revision.

## Run three workflows in order

Use this optional one-chat test to check whether the chat keeps going after the first verdict. It replays the three scenarios from the [dispatch check](../.docs/done/2026/12/12/native-subagent-workflows.md#failure-and-retest).

```text
Agent World, run A, B and C as separate new tasks in order. Use the
current model and native subagents only. If delegation is unavailable,
stop without simulating. Use no other tools, files or external actions.
Keep each role reply under 45 words. Start fresh threads for each task.
Finish each task or record its blocker before moving to the next.

A. Run debate-ping-pong-loop on requiring registration before checkout.
We have no conversion data. Pro opens, con challenges, pro rebuts and
the judge decides.

B. Run multi-agent-fan-out on emailing a receipt after checkout.
After the lead’s brief, dispatch QA and security before waiting.
Give both reports to one collector for a verdict. Do not send email.

C. Run custom-dag. The writer must first submit this line verbatim.
“All customers can export now.”
The only confirmed fact is that beta testers can export CSV.
The reviewer checks each draft against that fact. A rejection returns
feedback to the writer for revision and another review. Only approval
of the current draft lets the final editor return it unchanged.

For each task show the result or blocker, actual role order, turn
count and thread reuse. For B distinguish dispatch order from observed
overlap. End with the number of workflows completed out of three.
```

Check for three separate outcomes. With one revision in C, a complete run takes 4 + 4 + 5 = 13 role turns. Thread restarts can change the number of threads.
