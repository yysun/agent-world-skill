# Archived tutorial transcript and captions

This earlier 14-chat transcript and its subtitles refer to the retired recording. For the current 15-chat lesson, use the [beginner tutorial](../Agent-World-Tutorial-Script.md).

[Open the prompts](../workflows.md) · [English subtitles](Agent-World-Tutorial.srt)

**6 minutes 56 seconds · 16 chapters · 64 shots**

Each of the 14 demonstrations starts in a separate ChatGPT conversation. The footage compresses waiting time. The script follows the English captions, including their spelling of abbreviations. Times are minutes and seconds, rounded to a tenth of a second.

## 00:00.0 · Agent World — Choose a workflow

| Time | On screen | English narration |
| --- | --- | --- |
| 00:00.0–00:05.5 | Title and routing diagram. A brief goes to QA and security before a verdict. | Who should see the work next? That question helps you choose an Agent World workflow. |
| 00:05.5–00:12.0 | New chat and the Medium model picker. | Start a new chat for each task. I chose Medium here because this session supports native subagents. |
| 00:12.0–00:20.4 | The plus menu and the uploaded Agent-World.txt file. | Open the plus menu and attach Agent-World.txt. It contains the instructions from the Agent World heading to the end of the skill file. |
| 00:20.4–00:30.1 | The bookmarks prompt below the skill attachment. | Paste a prompt below the attachment. Ask for native threads, including the first and last roles. If delegation is unavailable, stop and check the mode. |

## 00:30.1 · Direct handoff — Write an empty state

`direct-handoff`

| Time | On screen | English narration |
| --- | --- | --- |
| 00:30.1–00:35.0 | New chat 01. Sender → UX writer. | Use a direct handoff when you already know which specialist should finish the job. |
| 00:35.0–00:40.0 | Highlighted prompt excerpt. “Have the writer deliver one friendly line of exactly six words that tells readers what to do.” | Here the sender briefs a writer. The user can save a page by tapping a star. |
| 00:40.0–00:46.8 | ChatGPT runs the workflow with the Subagents panel visible. | Give the writer a measurable constraint. We want exactly six words, and the line has to explain the action. |
| 00:46.8–00:53.7 | The UX writer delivers “Tap the star to save pages.” | Count them. Tap the star to save pages. Six words, and the instruction tells the reader where to tap. |

## 00:53.8 · Sequential pipeline — Build a seat counter

`sequential-pipeline`

| Time | On screen | English narration |
| --- | --- | --- |
| 00:53.8–00:58.0 | New chat 02. Intake → Architect → Builder → Reviewer → Final. | Choose a pipeline when each step needs the work from the previous one. |
| 00:58.0–01:04.0 | Highlighted prompt excerpt. “The reviewer checks (8, 3), (8, 8) and (8, 10) by inspection.” | Define the rule up front. If bookings exceed capacity, the function must return zero. |
| 01:04.0–01:11.5 | ChatGPT runs the workflow with the Subagents panel visible. | Intake sets the criteria. The architect chooses a rule, the builder writes it, and a reviewer checks three examples. |
| 01:11.5–01:19.9 | The JavaScript function and the test table show 5, 0 and 0. | With eight seats, five remain after three bookings. A full or overbooked room gives zero. These are expected results from inspection. |

## 01:19.9 · Fan-out — Review shared editing

`multi-agent-fan-out`

| Time | On screen | English narration |
| --- | --- | --- |
| 01:19.9–01:25.6 | New chat 03. Lead → QA + Security → Collector. | When a feature can fail in different ways, ask two specialists to review it independently. |
| 01:25.6–01:33.1 | Highlighted prompt excerpt. “Wait for both reports, including objections, before sending them to one collector.” | Anyone with a link can edit this list. Ask QA about conflicting edits, and security about unintended access. |
| 01:33.1–01:38.4 | ChatGPT runs the workflow with the Subagents panel visible. | Watch the collector. It needs both reports, even if one reviewer objects. |
| 01:38.4–01:44.7 | The collector recommends holding launch until all four tests pass. | The verdict is to hold the launch. These four tests are proposals. Someone still needs to run them. |

## 01:44.7 · Fan-in — Explain a signup drop

`fan-in-collector`

| Time | On screen | English narration |
| --- | --- | --- |
| 01:44.7–01:49.7 | New chat 04. Researcher → Analyst → Collector. | Use fan-in when a decision needs both the original evidence and an interpretation. |
| 01:49.7–01:56.1 | Highlighted prompt excerpt. “Give the collector both the original figures and the analyst’s report in one handoff.” | Give the researcher the visitor and signup counts for both periods. The analyst needs those figures first. |
| 01:56.1–02:01.2 | ChatGPT runs the workflow with the Subagents panel visible. | Send both reports to the collector so it can check the conclusion against the numbers. |
| 02:01.2–02:08.1 | Signup completion falls 20 percentage points. The collector recommends investigating before expansion. | Signups rose from eighty to ninety, yet the rate fell from eighty to sixty percent. The cause is still unknown. |

## 02:08.1 · Broadcast — Test one question

`broadcast`

| Time | On screen | English narration |
| --- | --- | --- |
| 02:08.1–02:13.0 | New chat 05. Broadcaster → Three perspectives → Collector. | Broadcast the same question when you want different perspectives on one decision. |
| 02:13.0–02:19.7 | Highlighted prompt excerpt. “Send it to the researcher, critic and planner before waiting for replies.” | Three of five people skipped a tutorial. Everyone finished the task. Is that enough evidence to remove it? |
| 02:19.7–02:27.4 | ChatGPT runs the workflow with the Subagents panel visible. | The researcher, critic and planner get identical wording. Keeping the question fixed makes their answers easier to compare. |
| 02:27.4–02:33.8 | All three roles recommend keeping the tutorial optional while testing with more users. | Look for the uncertainty they share. Five sessions tell us very little about how the next group will behave. |

## 02:33.8 · Intent router — Find the right specialist

`intent-router`

| Time | On screen | English narration |
| --- | --- | --- |
| 02:33.8–02:38.4 | New chat 06. Router → One specialist. | Choose a router when you know the request but need help picking who should handle it. |
| 02:38.4–02:45.3 | Highlighted prompt excerpt. “Choose exactly one of docs, code or ops to answer this request.” | Customers cannot find the export button. The feature works, so the request is for clearer instructions. |
| 02:45.3–02:52.4 | ChatGPT runs the workflow with the Subagents panel visible. | The router can choose documentation, code, or operations. Only one specialist should get the task. |
| 02:52.4–02:59.9 | Docs explains how to select Reports → Export → CSV. | Check the two threads. The documentation specialist describes the path from Reports to Export, then CSV. |

## 02:59.9 · State token — Clean a list of tags

`fsm-state-token`

| Time | On screen | English narration |
| --- | --- | --- |
| 02:59.9–03:05.0 | New chat 07. Intake → Plan → Execute → Review. | Use a state token when you need to see exactly which stage a task has reached. |
| 03:05.0–03:12.7 | Highlighted prompt excerpt. “Show each role and state in order, then the checked list.” | Ask each role to label its step. Here we trim spaces, lowercase the tags, and remove blanks and duplicates. |
| 03:12.7–03:19.5 | ChatGPT runs the workflow with the Subagents panel visible. | The planner defines the rules. The executor applies them. The reviewer checks both the result and the order. |
| 03:19.5–03:26.3 | The checked list contains blue, red and green in that order. | Read the labels from intake to review. Blue, red and green each appear once, in the order we first saw them. |

## 03:26.2 · Debate — Decide on registration

`debate-ping-pong-loop`

| Time | On screen | English narration |
| --- | --- | --- |
| 03:26.2–03:31.0 | New chat 08. Pro → Con → Pro → Judge. | Choose debate when a decision needs a strong objection and a chance to answer it. |
| 03:31.0–03:38.2 | Highlighted prompt excerpt. “Give pro the opening case, con the strongest objection, then bring pro back to rebut it before the judge rules.” | Should shoppers have to create an account? We have no conversion data, so ask what evidence would change the decision. |
| 03:38.2–03:44.3 | ChatGPT runs the workflow with the Subagents panel visible. | Allow four turns. The first speaker returns for a rebuttal, leaving the last turn for the judge. |
| 03:44.3–03:51.7 | The judge keeps guest checkout and names an experiment that could reverse the decision. | Compare the number of turns with the thread count. The returning speaker explains why there are four turns but only three threads. |

## 03:51.8 · Orchestrator and workers — Write a release note

`orchestrator-worker`

| Time | On screen | English narration |
| --- | --- | --- |
| 03:51.8–03:56.4 | New chat 09. Orchestrator → Two workers → Synthesizer. | Use an orchestrator when you can divide the deliverable into different pieces. |
| 03:56.4–04:03.2 | Highlighted prompt excerpt. “Have the synthesizer combine both replies into one release note of at most 45 words.” | One worker writes a headline and a benefit. The other owns eligibility, frequency and delivery time. |
| 04:03.2–04:10.2 | ChatGPT runs the workflow with the Subagents panel visible. | Compare this with broadcast. Each worker gets a different assignment here. The synthesizer needs both pieces. |
| 04:10.2–04:19.0 | The release note includes the admin restriction, one weekly CSV email per workspace and Monday delivery at 09:00 UTC. | Read the finished note against the brief. Look for team admins, one weekly email per workspace, and Monday at nine a.m. UTC. |

## 04:19.0 · Free mention — Pick the next bug fix

`free-mention`

| Time | On screen | English narration |
| --- | --- | --- |
| 04:19.0–04:24.0 | New chat 10. Coordinator • Researcher • Critic. | Free mention lets the current speaker decide whose help would be useful next. |
| 04:24.0–04:30.6 | Highlighted prompt excerpt. “To continue, put one peer’s name (e.g. @critic) on its own line followed by one question.” | Eight people report a confusing label. Two lost drafts they cannot recover. Which fix should come first? |
| 04:30.6–04:37.4 | ChatGPT runs the workflow with the Subagents panel visible. | Give each speaker one question and one peer to mention. Set a turn limit so the conversation has a boundary. |
| 04:37.4–04:43.6 | The critic prioritizes lost drafts and states what would change the decision. | Follow the actual mentions. The most useful part of the decision is the condition that could change it. |

## 04:43.6 · Custom route — Review an export claim

`custom-dag`

| Time | On screen | English narration |
| --- | --- | --- |
| 04:43.6–04:47.8 | New chat 11. Writer → Reviewer → Writer or Editor. | Use a custom route when a decision changes who should act next. |
| 04:47.8–04:57.0 | Highlighted prompt excerpt. “Only APPROVE on the current draft sends it to the final editor, who returns that draft unchanged and ends the run.” | Start with a deliberately inaccurate draft. It says all customers can export. The evidence covers only beta testers exporting CSV. |
| 04:57.0–05:03.1 | ChatGPT runs the workflow with the Subagents panel visible. | Rejection goes back to the writer. Require another review of the revision before the editor can see it. |
| 05:03.1–05:10.5 | The editor returns “Beta testers can export CSV.” | Check the approved version. It should identify the audience and the format. The editor can only return the approved wording. |

## 05:10.5 · Practice 1 — Challenge a proposal

`debate-ping-pong-loop`

| Time | On screen | English narration |
| --- | --- | --- |
| 05:10.5–05:16.3 | New chat 12. Pro → Con → Pro → Judge. | Now try three tasks from the combined exercise. Open a separate new chat for each one. |
| 05:16.3–05:22.3 | Highlighted prompt excerpt. “Pro opens, con challenges, pro rebuts and the judge decides.” | First, ask whether registration should be mandatory. Decide who gets to speak twice. |
| 05:22.3–05:28.2 | ChatGPT runs the workflow with the Subagents panel visible. | Give the opening speaker the rebuttal and ask the judge for a decision. Watch for the repeat turn. |
| 05:28.2–05:35.7 | The judge recommends guest checkout with optional registration. | Can you find the verdict and the evidence behind it? Without conversion data, any predicted impact remains a hypothesis. |

## 05:35.8 · Practice 2 — Review email receipts

`multi-agent-fan-out`

| Time | On screen | English narration |
| --- | --- | --- |
| 05:35.8–05:42.6 | New chat 13. Lead → QA + Security → Collector. | For the second task, open another chat. You want to review a checkout feature without sending any email. |
| 05:42.6–05:49.6 | Highlighted prompt excerpt. “Give both reports to one collector for a verdict.” | Ask for two independent checks. One covers receipt delivery. The other covers who can see the information. |
| 05:49.6–05:56.9 | ChatGPT runs the workflow with the Subagents panel visible. | Both reviewers should receive their assignments before the parent waits. That alone cannot prove simultaneous execution. |
| 05:56.9–06:04.4 | The collector recommends holding launch until delivery, correctness, duplicate prevention and security tests pass. | Read the collector's recommendation. It should address both delivery failures and the risk of sending information to the wrong person. |

## 06:04.4 · Practice 3 — Check the revision loop

`custom-dag`

| Time | On screen | English narration |
| --- | --- | --- |
| 06:04.4–06:10.9 | New chat 14. Draft → Review → Revision → Approval. | In one last new chat, try the export claim again. This time, watch which threads come back. |
| 06:10.9–06:16.2 | Highlighted prompt excerpt. “A rejection returns feedback to the writer for revision and another review.” | Give the writer the exact first draft and give the reviewer the one fact that can support it. |
| 06:16.2–06:23.0 | ChatGPT runs the workflow with the Subagents panel visible. | A rejection must lead to a revision. A revision must lead back to review. Only approval can lead to the editor. |
| 06:23.0–06:30.0 | The editor returns “Beta testers can now export data in CSV format.” | Look for two returning roles and the final line about beta testers exporting CSV. That completes the exercise. |

## 06:30.0 · Field guide — Choose your next workflow

| Time | On screen | English narration |
| --- | --- | --- |
| 06:30.0–06:37.8 | Choose the route. Compare handoff, fan-out and divided work. | Start with the simplest route that fits your task. One specialist can handle a handoff. Independent checks need a collector. |
| 06:37.8–06:45.1 | Set the decision rule. Compare debate and revision. | For a decision, try a debate. For a revision, spell out where a rejection goes and who can approve the new draft. |
| 06:45.1–06:50.8 | Make it your own. Open the prompt guide, replace the facts and start a new chat. | Open the prompt guide, choose an example, and replace the sample facts with your own. |
| 06:50.8–06:56.1 | Check the result. Review handoffs, evidence and completion. | Before you use the result, check the handoffs, the evidence and the stopping rule. |
