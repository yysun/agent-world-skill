# Agent World

Run a debate, split a review across specialists, or send a rejected draft back to its writer. Agent World coordinates the roles in one ChatGPT or Codex conversation and gives you the result.

The entire skill is [one Markdown file](skills/agent-world/SKILL.md). It needs no local project, scripts, `world.json`, or separate API key.

## Try it in ChatGPT web

1. Open the [plain-text instructions](https://raw.githubusercontent.com/yysun/agent-world-skill/main/skills/agent-world/SKILL.md). Copy from the `# Agent World` heading to the end.
2. Paste the instructions into a new chat and add the request below in the same message. You can skip `init` when you already have a task.

> Agent World, use native subagents to review this draft. The writer must submit “All customers can export now.” The only confirmed fact is that beta testers can export CSV. Have a reviewer check the claim, send rejected copy back to the writer, and review the revision. A final editor may return only approved copy. Show a short turn trace. If native agents are unavailable, stop.

In our [ChatGPT web test](.docs/done/2026/12/12/native-subagent-workflows.md), the reviewer caught two problems. The draft overstated who had access and omitted the export format. The same writer and reviewer took a second turn. The editor returned **“Beta testers can export CSV.”**

```mermaid
flowchart LR
    W[Writer] -->|Draft| R[Reviewer]
    R -->|Reject with feedback| W
    R -->|Approve current draft| E[Final editor]
    E --> A[Approved copy]
```

### Reuse the skill

| Where | Setup |
| --- | --- |
| [ChatGPT project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | Paste the same instruction body into **Project settings → Instructions**. |
| [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | If available, open **Plugins → Skills → Add → Create with editor**. Use the name, description and instructions from [SKILL.md](skills/agent-world/SKILL.md). |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | Install the [agent-world folder](skills/agent-world/) and invoke `$agent-world` followed by your task. |

## Choose a workflow

Describe your goal and Agent World will pick a pattern. To choose yourself, say `Agent World init` or name a pattern directly.

| When you want to… | Pattern |
| --- | --- |
| Hand a brief to one specialist | `direct-handoff` |
| Move from intake through design, implementation and review | `sequential-pipeline` |
| Get separate QA and security reviews before one verdict | `multi-agent-fan-out` |
| Combine a researcher’s evidence with an analyst’s interpretation | `fan-in-collector` |
| Ask a researcher, critic and planner the same question | `broadcast` |
| Route a request to one of several specialists | `intent-router` |
| Track an explicit stage through planning, execution and review | `fsm-state-token` |
| Hear both sides and get a judge’s decision | `debate-ping-pong-loop` |
| Split a task into distinct assignments and combine the results | `orchestrator-worker` |
| Let each role choose the next speaker | `free-mention` |

For a custom workflow, describe the roles, who goes first, allowed handoffs and what counts as finished. The revision loop above is one example.

## Check how the work ran

Ask for **native subagents** and a **turn trace**. The parent chat coordinates each role, reuses its thread when supported and waits for all required reports. An objection counts as a report. A missing reply keeps the review open.

Check the [Subagents panel](https://learn.chatgpt.com/docs/agent-configuration/subagents) for actual threads. If delegation is unavailable, Agent World discloses that one model will perform the roles sequentially. If you require native agents, it pauses instead.

On December 12, 2026, GPT-6.2 Sol Medium completed five workflows across four requests in ChatGPT web. The panel showed **16 threads** and the traces reported **19 role turns**. Instant reported no native agents in that session. We verified that the collector waited for both reviewers. Their exact execution overlap remains unverified. The [test record](.docs/done/2026/12/12/native-subagent-workflows.md) includes the initial incomplete run and the follow-up test.

## Pause, resume or check a run

| Ask | Result |
| --- | --- |
| `Pause after the first review.` | Get a copyable checkpoint with the current draft, decisions, pending roles and turns remaining. |
| `Continue.` | Resume pending work. In a new chat, supply the instructions and checkpoint to start fresh threads. |
| `Evaluate this workflow.` | Trace handoffs, blocked paths and turn limits without starting agents or changing the live run. |
| `Reset the run.` | Clear progress and keep the roles. |

Each role reply counts as one turn. The default limit is 16 turns, or 8 for debate and free mention. You can set a different limit. Reaching it never implies approval.

## Existing worlds

Paste an existing `world.json`, relevant prompts or test cases into chat. Agent World uses the supplied text and keeps changes in the conversation. The [legacy example](examples/legacy-world/world.example.json), [prompts](examples/legacy-world/prompts/) and [schema](examples/legacy-world/world.schema.json) are optional references.

Studio, the command-line router and automatic disk recovery have been retired. Routing and dry runs rely on model judgment. Use a separate automated check where a release requires deterministic enforcement.
