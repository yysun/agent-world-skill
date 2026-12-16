# Agent World

**Tell Agent World what you want to accomplish. A goal is enough.** The planner chooses and combines workflow patterns, defines success criteria and assigns specialists. The coordinator runs the plan in one ChatGPT or Codex conversation.

The entire skill is [one Markdown file](skills/agent-world/SKILL.md). It runs in chat without a local project, scripts or a separate API key.

[Read the beginner tutorial](examples/Agent-World-Tutorial-Script.md) · [Try more workflow prompts](examples/workflows.md) · [Get the instruction file](examples/Agent-World.txt)

## When to use Agent World

**Use Agent World when different people would catch different mistakes.** A release manager can check every promise against the release notes. A first-time customer can spot a missing step. Agent World brings those findings back to the writer and checks the revision.

For a short rewrite you can check at a glance, a single pass is usually enough. When specialists could recommend incompatible changes, ask for one executable plan. If a factual error or missed dependency could derail publication, supply the sources and require [independent verification](#when-does-agent-world-verify-the-result).

**What does review cost?** On a full tutorial script, Agent World won 5 of 6 blind votes against a single pass, took 1m 24s longer and used 2.1× the tokens. Against self-review, the margin narrowed to 4 of 6 votes for about 15 extra seconds and 38% more tokens. These figures count uncached input plus output.

[Compare quality, time and tokens across eight benchmarks](#benchmark-results)

## Three ways to use Agent World

**Start with what you know.** You can use any level in a fresh chat. More detailed instructions can save time without necessarily improving quality.

| What you provide | When to use it | What Agent World does |
| --- | --- | --- |
| **1. Goal only** | You know the outcome and need help deciding how to get there. | The planner chooses a workflow, finds relevant skills and defines success criteria. |
| **2. Goal + success criteria** | You know what a good result must do, but you want help choosing the specialists. | The planner keeps your tests, fills gaps and selects the skills and workflow. |
| **3. Goal + specialist skills + success criteria** | You know which skills to use and want a separate reviewer for each criterion. | The [three-field shortcut](#copy-the-review-loop-into-chatgpt) skips the planner and starts a review loop. The same reviewers check each revision. |

An explicit workflow takes priority at every level. If you have a checklist but no preferred skills, use level 2. There’s no need to search for skill names before starting.

## Try it with one sentence

In a new ChatGPT chat, type `@` and select **Agent World**. Paste this goal.

```text
Fix our shop sign “Everything is half price!” for a sale on mugs this Saturday at 50% off.
```

A good plan checks the product, discount and day before handing the rewrite to one specialist. A sign that passes all three checks reads **“Half-price mugs this Saturday!”** Three facts to check need only one rewrite.

Now try the same shop's recurring problem. Pick one of the following prompts and use it in a fresh chat.

**1. Goal only** — Let the planner decide what staff should check.

```text
Draft a reusable ChatGPT skill for shop staff to catch misleading sale signs before printing, using “Everything is half price!” and our half-price mug sale this Saturday as the example.
```

**2. Goal + success criteria** — Tell the planner which mistakes staff must catch.

```text
Draft a reusable ChatGPT skill for shop staff to check sale signs before printing.
Test “Everything is half price!” against our 50% discount on mugs this Saturday.
It must flag the misleading product claim and missing day. If the offer itself
is incomplete, it must ask for missing details before suggesting a correction.
```

**3. Goal + specialist skills + success criteria** — Name the drafting skill and request independent checks.

```text
Task — Draft a reusable ChatGPT skill for shop staff to check sale signs before
printing. Test “Everything is half price!” against our 50% discount on mugs
this Saturday.

Specialist skills — Use skill-creator to draft the skill.

Review criteria — Does it flag both the misleading product claim and the
missing day? When an offer is incomplete, does it ask for the missing details
before suggesting a correction?
```

In the [three-level tutorial test](#how-do-the-three-usage-levels-compare), level 3 finished **80 seconds faster** than goal only at the median and used **6.6% fewer tokens**. No level won on quality. The highest-scoring individual script came from [a goal alone](benchmarks/levels/11.md).

### What you control

Agent World uses the language of your task for specialist instructions, progress updates and the final answer. You can request a different language for any of them.

For a new goal, a **dedicated planner** takes the first turn by default. It identifies what could go wrong when someone uses the result and gives each risk a test. The coordinator shares the plan and starts the work. For the shop example, the planner might ask a reviewer to try a different offer with a missing date.

Planning costs one extra role turn. An explicit workflow, the three-field review shortcut or a matching active workflow skips that step. You can add any of these instructions in ordinary language.

| Optional direction | Example | What changes |
| --- | --- | --- |
| Success criteria | “Keep the sign under eight words.” | Agent World preserves your test and fills gaps from the goal. |
| Specialist skills | “Use skill-creator for the draft.” | The assigned agent tries the named skill and discloses missing access. |
| Workflow | “Have two people argue opposite sides and a judge decide.” | Your route takes precedence over automatic selection. |
| Pause | “Show me the plan and wait.” | You can change the checks before work begins. |

The [three-field shortcut](#copy-the-review-loop-into-chatgpt) still requests a review loop unless you specify another workflow. A route you supply takes precedence.

### How the planner combines patterns

The planner starts with the simplest route that can meet your goal. A short rewrite can go straight to a writer. Competing options may need a debate. When work depends on earlier results, the planner puts those steps in order. Independent assignments can run in parallel.

For example, two teams need the same lift. Each lead can work out a time window independently. A scheduler needs both windows to resolve the conflict. A missed deadline would cancel the move, so the planner adds a fresh verifier to check the combined timetable.

```mermaid
flowchart LR
    P[Planner] --> A[Room A lead]
    P --> B[Room B lead]
    A --> S[Scheduler]
    B --> S
    S --> V[Independent verifier]
    V -->|Pass| D[Deliver unchanged]
    V -->|First failure| S
    V -->|Failed recheck| U[Report unresolved defects]
```

[Try the schedule prompt](examples/workflows.md#combine-patterns-from-a-goal). All steps share one turn limit. Asking for several separate workflows still starts each with fresh state.

| Responsibility | What it owns |
| --- | --- |
| Planner | The sequence, assignments, handoffs, tests and reasons for adding or skipping checks |
| Coordinator | Dispatch, waiting for prerequisites, resolving conflicts, tracking approvals and delivering the checked result |
| Specialists | Domain methods, evidence and judgments, using the relevant skills |

An independent verifier checks whether the combined result still works. A review loop collects explicit approvals of a particular version. The planner can combine both when the task requires both. A verification pass cannot replace a required vote.

### How Agent World picks skills

**You can leave skill names out.** The planner infers the expertise needed from your goal, audience and materials. It explains what each specialist would check and searches available skills for each part of the job. When the catalog gives only names, it opens plausible candidates, including skills for related work. It records which instructions it read, what applies and why it ruled out other candidates. A skill it could not open stays marked as inaccessible.

When the choice is clear, work proceeds. If different specialties would lead to materially different results and your priority is unclear, Agent World recommends one and asks a focused question. For example, suppose you have time for one review of an illustrated history booklet.

> I’d start with a historical editor because readers disputed some claims. A narrative editor would focus on where the story loses people. Which matters more before printing, checking disputed claims or keeping readers engaged?

You can reply “Our historians already checked the facts. Focus on keeping people reading.” The planner can then brief a narrative editor without asking for a skill name.

The coordinator can also suggest a specialty **during the run** if new evidence reveals a gap. It explains the benefit and extra effort, pauses only the work that depends on your choice, and preserves unaffected results. [See the planning and handoff tests](.docs/done/2026/12/15/workflow-composition.md).

The plan names who will use each skill and why. A writer can use just the pacing guidance from a video skill when its instructions allow that, keeping a script request text-only. When you choose the workflow yourself, the coordinator handles skill selection.

Each agent reports what it used and what changed. Agent World explains when no skill fits or access is missing. It won't install missing skills. If a particular skill is essential, say “Require this skill and stop if it's unavailable.”

**The planner decides when to research.** If the available skills and materials leave a gap, the planner checks whether professional guidance could change a decision or how the work will be judged. If so, it researches the method before briefing the specialist. It skips routine work and methods already covered. The coordinator makes the same decision when you specify a workflow.

> Review these six illustrated stories for ordinary readers. Give me one workable edit plan per story.

For example, a video skill may help with pacing while leaving open how a page turn affects a reveal. The planner can research that question and give the reviewer a concrete test. Would merging two panels give away the answer before the reader sees the clue?

The planner uses generic search terms, keeps private details out of queries and cites the guidance behind its instructions. Your sources still govern the story's facts. You can say “Use only the supplied materials.” If research is unavailable, the planner identifies any guidance based on model judgment alone.

**When specialists disagree**, the coordinator chooses a course of action using your constraints, evidence and success criteria. If an editor cuts a page and an illustrator wants to redraw it, the coordinator decides where the essential visual goes and checks the revised page count. You can still request separate opinions. Required approvals remain in force.

### When does Agent World verify the result?

The planner adds independent verification when an error or a conflict between inputs could materially change the outcome. A routine rewrite can go straight to the writer. A shared schedule with a hard deadline deserves a full check. You can always require verification.

**Once selected, verification covers the whole result.** The team uses one list of checks from start to finish.

1. Specialists record material questions, including ones they believe they have resolved. They keep general rules separate from individual cases. A policy may cover weekend bookings while leaving a particular Saturday reservation in doubt.
2. The coordinator recovers missing questions from the notes before the editor combines the work. Each question keeps its original wording, location, source and failure condition.
3. Once everyone has finished, a fresh verifier checks the exact final version against the goal, all tests and every recorded question. The verifier gets the sources without earlier verdicts and gives evidence for each check.
4. If a check fails or lacks evidence, the responsible owner fixes the problem. The verifier checks the full revised version once. Changes invalidate earlier passes and approvals. If a required check still cannot pass, the team reports **UNVERIFIED** and explains the gaps.

For a concrete example, a specialist questioned how someone received a banknote in an illustrated history. The [earlier review](benchmarks/yuanshi-discovery/README.md) missed an unsupported detail. In a [targeted replay](benchmarks/yuanshi-concerns/README.md), a person restored the exact question and the verifier caught the error. A [separate full run](benchmarks/yuanshi-extraction/README.md) recovered the question automatically. See [what full verification cost](#how-much-verification-is-worthwhile).

### Install or update

If Agent World is already installed, replace its instructions with the [current text](examples/Agent-World.txt) and start a new chat. To try it without installing, paste that text and your goal in one message.

| Where | Setup |
| --- | --- |
| [ChatGPT project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | Paste the same instruction body into **Project settings → Instructions**. |
| [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | If available, open **Plugins → Skills → Add → Create with editor**. Use the name, description and instructions from [SKILL.md](skills/agent-world/SKILL.md). |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | Install the [agent-world folder](skills/agent-world/) and invoke `$agent-world` followed by your task. |

## Choose a workflow

Describe your goal and Agent World will pick or combine patterns. To choose yourself, say `Agent World init` or follow a pattern link below for a **copy-ready prompt**.

| When you want to… | Pattern |
| --- | --- |
| Hand a brief to one specialist | [`direct-handoff`](examples/workflows.md#direct-handoff) |
| Move from intake through design, implementation and review | [`sequential-pipeline`](examples/workflows.md#sequential-pipeline) |
| Get separate QA and security reviews before one verdict | [`multi-agent-fan-out`](examples/workflows.md#multi-agent-fan-out) |
| Combine a researcher’s evidence with an analyst’s interpretation | [`fan-in-collector`](examples/workflows.md#fan-in-collector) |
| Ask a researcher, critic and planner the same question | [`broadcast`](examples/workflows.md#broadcast) |
| Route a request to one of several specialists | [`intent-router`](examples/workflows.md#intent-router) |
| Track an explicit stage through planning, execution and review | [`fsm-state-token`](examples/workflows.md#fsm-state-token) |
| Hear both sides and get a judge’s decision | [`debate-ping-pong-loop`](examples/workflows.md#debate-ping-pong-loop) |
| Split a task into distinct assignments and combine the results | [`orchestrator-worker`](examples/workflows.md#orchestrator-worker) |
| Let each role choose the next speaker | [`free-mention`](examples/workflows.md#free-mention) |

For a [custom workflow](examples/workflows.md#custom-dag), describe the roles, who goes first, allowed handoffs and what counts as finished. You can also [run several workflows in one message](examples/workflows.md#run-three-workflows-in-order).

## When to use independent review

Use independent review when you can give each reviewer the complete draft, source facts and a specific reason to reject it. Return all findings to the same writer. Have the original reviewers check the revised version before anyone approves it.

### Copy the review loop into ChatGPT

To request the original 14-chat benchmark workflow explicitly, select **Agent World** in a new chat and paste these three fields. For the updated lesson, add a separate goal-only starter before those 14 chats.

```text
Task — Write a 14:45 English Agent World tutorial script. Open with a
half-price mug sale. Cover ten workflows, one custom review and three
practice tasks in 14 fresh chats. Include screen actions, narration
and matching captions. Script only.

Specialist skills — openai-docs for accuracy, video-spec-builder for pacing.

Review criteria — Are claims supported? Does the story pay off?
Can beginners follow the steps and recover from mistakes?
```

Change the task, skill names and questions for your project. Each question gets its own reviewer. As in [run 2](benchmarks/three-way/revisions.md), the same writer handles revisions and every reviewer checks each new version. Agent World allows up to two revisions and requires unanimous approval.

This shortcut needs native subagents by default. If a named skill is unavailable, Agent World explains the gap and any substitute. It pauses if you made that skill mandatory.

## Check how the work ran

Look for the initial plan, then compare the final result with its checks. The skill record should say who used which specialist skill and what it changed. A role can report **none** if no skill fits. A web search alone cannot verify a skill load. Treat an agent’s report as self-reported unless you can inspect a separate load record.

For a detailed audit, ask for **native subagents** and a **turn trace**. The parent chat coordinates each role, reuses its thread when supported and waits for all required reports. An objection counts as a report. A missing reply keeps the review open.

Check the [Subagents panel](https://learn.chatgpt.com/docs/agent-configuration/subagents) for actual threads. If delegation is unavailable, Agent World discloses that one model will perform the roles sequentially. If you require native agents, it pauses instead.

In [nine ChatGPT tests before the planner was added](.docs/done/2026/12/15/goal-only.md), a sign rewrite used a direct handoff, a pricing decision used a debate, and a customer announcement went through independent Product and Support reviews. **Reviewer counts varied** for the same reusable skill draft. If you need separate sign-offs, say “Use a separate native reviewer for each criterion. Stop if any vote is missing.” Check the individual verdicts before relying on approval.

On December 12, 2026, GPT-6.2 Sol Medium completed five workflows across four requests in ChatGPT web. The panel showed **16 threads** and the traces reported **19 role turns**. Instant reported no native agents in that session. We verified that the collector waited for both reviewers. Their exact execution overlap remains unverified. The [test record](.docs/done/2026/12/12/native-subagent-workflows.md) includes the initial incomplete run and the follow-up test.

## Pause, resume or check a run

| Ask | Result |
| --- | --- |
| `Pause after the first review.` | Get a copyable checkpoint with the current draft, decisions, pending roles and turns remaining. |
| `Continue.` | Resume pending work. In a new chat, supply the instructions and checkpoint to start fresh threads. |
| `Evaluate this workflow.` | Trace handoffs, blocked paths and turn limits without starting agents or changing the live run. |
| `Reset the run.` | Clear progress and keep the roles. |

Each role reply counts as one turn. The default limit is 16 turns, or 8 for debate and free mention. You can set a different limit. Reaching it never implies approval.

## Reuse an existing workflow

Paste your roles, handoffs, review rules or test cases into chat. Ask Agent World to evaluate the workflow first if you want to check the routes without running it.

Routing and review rely on model judgment. If a release requires exact wording, compare the approved draft with the final text before publishing.

## Benchmark results

**Independent review helped most when a reviewer could point to a specific error.** A dedicated planner helped users who supplied only a goal. Adding more reviewers or more checks produced mixed results across tasks.

These were small Codex experiments with blind AI judges. Scores are means out of 100. Votes count paired preferences. Time and tokens are medians per completed run where repeated, excluding judging. **Tokens** count uncached input plus output across roles. **Time** is elapsed unless marked **active**, which adds up each role’s work even when roles overlap. Compare rows within a study. Fresh judges sometimes rescored earlier drafts, and the tests do not establish how human readers would respond.

### How do the three usage levels compare?

We gave the [same Agent World skill](skills/agent-world/SKILL.md) nine full tutorial rewrites, three per level. Each run used the same 15 prompts, rehearsal evidence and 14:45 timing. Six blind AI judges read the scripts in balanced orders. All nine passed the structural checks. Each level passed all 36 beginner walkthrough checks.

| Request | Mean score /100 | Blind wins | Median elapsed | Median tokens |
| --- | ---: | ---: | ---: | ---: |
| 1. Goal only | 93.33 | 4/12 | 6m 05s | 276,293 |
| 2. Goal + criteria | 93.33 | 7/12 | 6m 00s | 323,917 |
| 3. Goal + skills + criteria | **94.67** | **7/12** | **4m 45s** | **257,944** |

**Level 3 was fastest in every round.** It tied level 2 head-to-head, 3–3. Both beat level 1 by 4–2, with the entire advantage coming from one round. Judges preferred the later script in 14 of 18 comparisons. No level met the threshold for a quality win.

- **Start with a goal** for unfamiliar work. The planner chose the checks, and the best single draft scored 98/100.
- **Add criteria** when a particular mistake matters. In round two, the goal-only script reported that an invitation was short enough. The criteria-led script taught viewers to count the words themselves. Level 2 used 17.2% more tokens than goal only for the same average score.
- **Name the skills** when you know which ones fit and want independent votes. Level 3 saved 21% of elapsed time and 20% of tokens versus level 2. The shortcut also skipped the planner, so the test cannot isolate the effect of naming skills.

These totals include each run’s coordinator and all native subagents. Earlier tutorial tests excluded a shared coordinator. Seven runs exceeded the 260,000-token target with coordination included. [Full results and recommendations](benchmarks/levels/README.md) · [Nine runs](benchmarks/levels/trials.csv) · [Blind reviews](benchmarks/levels/ballots/) · [All benchmark reports](benchmarks/README.md)

### Does independent review improve a draft?

The [three-way tutorial test](benchmarks/three-way/README.md) used the same brief, model, specialist skills and token limits for three full 14:45 scripts per method. Agent World assigned separate reviewers to accuracy, storytelling and beginner usability.

| Method | Blind wins | Time | Tokens |
| --- | ---: | ---: | ---: |
| Single pass | 4/12 | 2m 11s | 48,731 |
| Writer reviews own draft | 5/12 | 3m 20s | 74,641 |
| **Agent World review loop** | **9/12** | 3m 35s | 102,718 |

A draft claimed that *only* beta testers could export files. The source confirmed their access and said nothing about anyone else. The [accuracy reviewer caught the restriction](benchmarks/three-way/revisions.md). The self-reviewed script kept it.

Agent World won **5–1 against a single pass** and **4–2 against self-review**. The second result is less conclusive. Judges agreed on Agent World in one of three pairs and split the other two. Across all methods, judges chose the second script in 15 of 18 votes despite balanced reading orders. [Time and usage by run](benchmarks/three-way/usage.csv)

### What does a dedicated planner add?

The [earlier planner comparison](benchmarks/planner/README.md) used a 14-chat tutorial and prescribed the handoffs for guided review. It tested who should plan a goal-only request. The three-level study above let the current skill choose its own route.

| Instructions | Blind wins | Time | Tokens |
| --- | ---: | ---: | ---: |
| Named skills and criteria with prescribed handoffs | **9/12** | 3m 35s | 102,718 |
| Goal only, coordinator plans | 0/12 | 3m 46s | 182,279 |
| Goal only, dedicated planner | **9/12** | 3m 59s | 132,698 |

The planner beat coordinator-led planning **6–0**, used 27% fewer tokens and took 13 seconds longer. It tied guided review **3–3**. The guided workflow saved 24 seconds and nearly 30,000 tokens per script compared with the dedicated planner.

Skill selection varied during this comparison. After a [separate instruction change](.docs/done/2026/12/15/skill-discovery.md), all three planners assigned both relevant skills. That follow-up measured assignments only.

### What helps when a specialist skill is missing?

In the [six-story Shiqu comparison](benchmarks/shiqu-full/README.md), six judges scored reviews of the same illustrated mysteries, with three runs per method.

| Method | Score | Active time | Tokens |
| --- | ---: | ---: | ---: |
| Original planner | 89.56 | 2m 09s | 59,647 |
| Generated specialist instructions | 86.44 | 2m 15s | 51,851 |
| **Research and reconciliation** | **96.22** | 3m 21s | 96,837 |
| Full verification workflow | 93.22 | 7m 48s | 179,996 |

[Generating instructions alone](benchmarks/shiqu/README.md) showed no consistent gain. In the [separate research study](benchmarks/shiqu-research/README.md), judges found conflicting edits in 11 of 72 story reviews before reconciliation and none afterward. One source attribution still failed an evidence check. [Planning tests](.docs/done/2026/12/15/automatic-research.md) show when the planner researched a method and when it skipped research.

The full workflow used 86% more tokens than research and reconciliation. It sometimes gave less usable advice, such as changing a caption while leaving a confusing image intact. The teams also made different editorial choices, so the three-point gap cannot be attributed to verification alone.

### How much verification is worthwhile?

In the [five-story 《元史》 comparison](benchmarks/yuanshi-lean/README.md), six judges scored one completed review per approach. Selective verification checked the four core criteria and the one question the editor escalated. Full verification covered 73 specialist questions plus 11 more identified by the coordinator.

| Approach | Score | Time | Tokens |
| --- | ---: | ---: | ---: |
| Earlier skill discovery | 91.6 | 5m 32s | 134,533 |
| Selective verification | 94.8 | 4m 51s | 148,459 |
| **Full verification** | **98.0** | 10m 06s | 278,774 |

Five of six judges preferred full verification. It gained **3.2 points** over selective verification at an extra **5m 15s and 130,315 tokens**. Selective verification caught the disputed fact but left two visual transitions unclear. Agent World keeps full coverage when the planner selects verification. The planner can skip verification for routine work.

### Do more detailed instructions or more specialists help?

The [planner experiment](benchmarks/planner-outcomes/README.md) compared 18 reviews across two story sets. All teams reconciled their recommendations and verified the finished review.

| Story set | Planner | Score | Time | Tokens |
| --- | --- | ---: | ---: | ---: |
| 《元史》 · 5 stories | Original, fixed roles | 94.27 | 13m 25s | 191,337 |
| 《元史》 · 5 stories | Detailed instructions, fixed roles | **96.00** | 8m 55s | 160,083 |
| 《元史》 · 5 stories | Detailed instructions, flexible roles | 93.07 | 12m 23s | 232,080 |
| 悬疑 · 6 stories | Original, fixed roles | **93.11** | 7m 09s | 158,613 |
| 悬疑 · 6 stories | Detailed instructions, fixed roles | 92.11 | 8m 15s | 153,373 |
| 悬疑 · 6 stories | Detailed instructions, flexible roles | 92.78 | 14m 30s | 226,240 |

Detailed instructions improved the five-story score by 1.73 points and reduced the six-story score by one point. Allowing the candidate planner to expand the team used 21% and 43% more tokens than the original, with lower average scores on both sets. Before adding a specialist, identify the decision their review could change.

### Should the verifier challenge every question’s assumptions?

The [experimental verifier](benchmarks/premise-check/README.md) explicitly checked whether the sources supported the premise of each specialist question. Fresh judges rescored the original reviews alongside the new ones.

| Story set | Verifier | Score | Time | Tokens |
| --- | --- | ---: | ---: | ---: |
| 《元史》 · 5 stories | Current | 93.33 | 13m 25s | 191,337 |
| 《元史》 · 5 stories | Experimental | **97.07** | 9m 39s | 154,022 |
| 悬疑 · 6 stories | Current | **94.11** | 7m 09s | 158,613 |
| 悬疑 · 6 stories | Experimental | 93.33 | 10m 01s | 186,757 |

The experiment won all six five-story comparisons. It split the six-story votes 3–3, missed an unsupported inference about timing and used 17.7% more tokens. We kept the current verifier.

### Which version produced the strongest tutorial?

The [nine-script verification comparison](benchmarks/verification/README.md) held the sequence of roles constant across all three versions.

| Version | Score | Blind wins | Time | Tokens |
| --- | ---: | ---: | ---: | ---: |
| Earlier dedicated planner | 92.0 | 7/12 | 4m 28s | 91,014 |
| **Current Agent World** | **93.3** | **9/12** | 4m 35s | 101,391 |
| Experimental premise check | 89.3 | 2/12 | 4m 46s | 99,296 |

The current skill beat the experimental verifier **6–0** and tied the earlier planner **3–3**. No version met the predefined threshold for an overall win. The [best individual draft](benchmarks/verification/3b.md) scored **96/100** and won all four of its comparisons. It became the basis for the [edited tutorial](examples/Agent-World-Tutorial-Script.md).
