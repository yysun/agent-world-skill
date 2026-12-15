# Agent World

**Tell Agent World what you want to accomplish. A goal is enough.** The planner chooses a workflow, defines success criteria and assigns specialist skills to each agent as needed. Agent World coordinates the work in one ChatGPT or Codex conversation.

The entire skill is [one Markdown file](skills/agent-world/SKILL.md). It runs in chat without a local project, scripts or a separate API key.

[Read the beginner tutorial](videos/Agent-World-Tutorial-Script.md) · [Try more workflow prompts](examples/workflows.md) · [Get the instruction file](examples/Agent-World.txt)

[When is independent review worth the extra time and tokens?](#when-to-use-independent-review)

## Try it with one sentence

In a new ChatGPT chat, type `@` and select **Agent World**. Paste this goal.

```text
Fix our shop sign “Everything is half price!” for a sale on mugs this Saturday at 50% off.
```

A good plan checks the product, discount and day before handing the rewrite to one specialist. A sign that passes all three checks reads **“Half-price mugs this Saturday!”** Three facts to check need only one rewrite.

Now try a different goal in a fresh chat.

```text
Draft a reusable ChatGPT skill for shop staff to catch misleading sale signs before printing, using “Everything is half price!” and our half-price mug sale this Saturday as the example.
```

Here the staff need a repeatable procedure. It should catch both the exaggerated claim and the missing day, work for a different offer and tell staff what to do when facts are missing. Watch for the plan before work starts and the checks against the result at the end.

### What you control

For a new goal, a **dedicated planner** takes the first turn by default. It identifies what could go wrong when someone uses the result and gives each risk a test. The coordinator shares the plan and starts the work. For the shop example, the planner might ask a reviewer to try a different offer with a missing date.

Planning costs one extra role turn. An explicit workflow, the three-field review shortcut or a matching active workflow skips that step. You can add any of these instructions in ordinary language.

| Optional direction | Example | What changes |
| --- | --- | --- |
| Success criteria | “Keep the sign under eight words.” | Agent World preserves your test and fills gaps from the goal. |
| Specialist skills | “Use skill-creator for the draft.” | The assigned agent tries the named skill and discloses missing access. |
| Workflow | “Have two people argue opposite sides and a judge decide.” | Your route takes precedence over automatic selection. |
| Pause | “Show me the plan and wait.” | You can change the checks before work begins. |

A routine task can use one handoff. A decision between competing proposals can use a debate. A draft with distinct risks may need independent review and revision. The writer cannot weaken the checks to pass. The [original three-field shortcut](#copy-the-review-loop-into-chatgpt) still requests that review loop unless you specify another workflow.

### How Agent World picks skills

**You can leave skill names out.** The planner looks at each job separately, searches the skills available in your session by what they do and reads likely matches. For the shop example, a writer might use `skill-creator` to define when the new skill should run. The accuracy reviewer can check the discount and date directly against your offer.

The plan names who will use each skill and why. A writer can use just the pacing guidance from a video skill when its instructions allow that, keeping a script request text-only. When you choose the workflow yourself, the coordinator handles skill selection.

Each agent reports what it used and what changed. Agent World explains when no skill fits or access is missing. It won't install missing skills. If a particular skill is essential, say “Require this skill and stop if it's unavailable.”

### Install or update

If Agent World is already installed, replace its instructions with the [current text](examples/Agent-World.txt) and start a new chat. To try it without installing, paste that text and your goal in one message.

| Where | Setup |
| --- | --- |
| [ChatGPT project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | Paste the same instruction body into **Project settings → Instructions**. |
| [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | If available, open **Plugins → Skills → Add → Create with editor**. Use the name, description and instructions from [SKILL.md](skills/agent-world/SKILL.md). |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | Install the [agent-world folder](skills/agent-world/) and invoke `$agent-world` followed by your task. |

## Choose a workflow

Describe your goal and Agent World will pick a pattern. To choose yourself, say `Agent World init` or follow a pattern link below for a **copy-ready prompt**.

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

**Use Agent World when a mistake would be costly and you can give reviewers distinct checks.** For a customer announcement, one reviewer can check every promise against the release notes while another reads it as a first-time customer. For a routine rewrite you can verify at a glance, a single pass is faster.

To get the most from a review loop, give each reviewer the **complete draft**, the source facts and a specific reason to reject it. Send all findings back to the same writer. Have the original reviewers check the revised version before anyone approves it.

### What the tutorial benchmark showed

This benchmark tested a specified review loop with named skills. It did not measure automatic workflow selection from a goal alone.

The results support the hypothesis that **independent reviewers can catch errors a writer misses during self-review**. In one trial, the draft said *only* beta testers could export files. The evidence confirmed beta testers had access but said nothing about other users. The Agent World reviewer caught the unsupported restriction and verified the correction. The self-reviewed script kept it.

We rewrote the full 14-minute, 45-second tutorial three times per method in Codex, using the same brief, model, specialist skills and token limits. The Agent World workflow assigned separate reviewers to accuracy, storytelling and beginner usability.

| Method | Blind votes won | Median time | Output tokens | Uncached input + output | Total tokens including cache |
| --- | ---: | ---: | ---: | ---: | ---: |
| Single pass | 4/12 | 2m 11s | 7,243 | 48,731 | 487,054 |
| Writer reviews own draft | 5/12 | 3m 20s | 10,064 | 74,641 | 1,113,983 |
| Agent World review loop | **9/12** | 3m 35s | 10,759 | 102,718 | 1,588,042 |

Compared with self-review, Agent World took **about 15 seconds longer** and used **38% more uncached input and output tokens combined**. Token counts are medians per run across all participating roles. Actual usage depends on the task and how much context is cached.

Agent World won **5–1 against a single pass** and **4–2 against self-review**. Its advantage over self-review remains uncertain. Two blind AI judges read each pair in opposite orders. They agreed on Agent World over self-review in one of three trials and split the other two. Across all comparisons, judges picked the second script 15 times in 18 votes.

[Full benchmark and nine scripts](videos/three-way/README.md) · [Review decisions and revisions](videos/three-way/revisions.md) · [Measured time and tokens](videos/three-way/usage.csv)

### What a dedicated planner changed

In a [follow-up test on the same tutorial](videos/planner/README.md), the planner won all six blind votes against the earlier goal-only approach and tied the guided workflow 3–3. It preserved safeguards when viewers adapted an example. Median time was 3m 59s, compared with 3m 46s for the earlier goal-only version and 3m 35s for guided review. Median uncached input plus output fell 27% versus the earlier goal-only version but remained 29% above guided review.

The planner chose roles and checks in every run, but specialist selection varied. The test covered three runs per method on one tutorial, and the planner instructions addressed a known problem in that tutorial.

We then tested skill selection separately. All three planners found both relevant skills, yet none assigned both until we separated pacing from video production and current setup checks from supplied facts. With those distinctions, **3 of 3 planners assigned both skills** without the user naming them. This [focused test](.docs/done/2026/12/15/skill-discovery.md) measured assignments only. The full-script scores, time and token counts above predate that change.

### Copy the review loop into ChatGPT

To request the benchmark workflow explicitly, select **Agent World** in a new chat and paste these three fields.

```text
Task — Write a 14:45 English Agent World tutorial script. Open with a
half-price mug sale. Cover ten workflows, one custom review and three
practice tasks in 14 fresh chats. Include screen actions, narration
and matching captions. Script only.

Specialist skills — openai-docs for accuracy, video-spec-builder for pacing.

Review criteria — Are claims supported? Does the story pay off?
Can beginners follow the steps and recover from mistakes?
```

Change the task, skill names and questions for your project. Each question gets its own reviewer. As in [run 2](videos/three-way/revisions.md), the same writer handles revisions and every reviewer checks each new version. Agent World allows up to two revisions and requires unanimous approval.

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
