# Agent World

Run a team of named roles in a ChatGPT conversation. One [SKILL.md](skills/agent-world/SKILL.md) contains all ten patterns, the handoff rules and the evaluation procedure. Setup and execution happen in chat. No local folder, generated configuration, code execution or separate API account is required.

## Start in ChatGPT web

Open [SKILL.md](skills/agent-world/SKILL.md) and copy from the `# Agent World` heading to the end. Paste it into a chat followed by your task. To reuse the instructions across chats, add them under **Project settings → Instructions** in a [ChatGPT project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

If your workspace has [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), you can also use **Plugins → Skills → Add → Create with editor**. Name it `agent-world` and use the description and instructions in the file. In Codex, install the [agent-world folder](skills/agent-world/) and invoke `$agent-world`.

## Run with native subagents

Ask for [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) explicitly in a supported chat. Availability depends on the host and mode. Try this after supplying the instructions.

> Agent World, use native subagents to debate mandatory registration before checkout. We have no conversion data. Have pro respond to con before the judge rules. Show the turn trace. If native agents are unavailable, stop.

The parent coordinates the run. Each role gets a subagent when its first turn is ready. Pro returns to the same thread for the rebuttal where supported. The judge receives both sides. Independent reviews run concurrently when capacity allows. Each additional agent turn uses model capacity.

If delegation is unavailable, the skill discloses the limitation and runs the roles in sequence in the main chat. If you require native execution, it pauses instead. Check the host’s agent activity to verify delegation. Role names in a transcript alone prove nothing about how the work ran.

In a ChatGPT web trial with these instructions, Instant reported no native agents. GPT-6.2 Sol Medium completed a debate, a two-reviewer workflow and a revision loop. When the first combined request stopped after the debate, we ran the remaining workflows separately and clarified how to track several tasks. A follow-up request completed two workflows in order. Both reviewers were dispatched before waiting. Their exact execution overlap was unverified.

## Work across turns

| Ask | What happens |
| --- | --- |
| `Agent World init` | Choose from ten patterns. The setup stays in the conversation. |
| `Agent World init multi-agent-fan-out` | Define a lead, QA, security and a collector. Wait for the task. |
| `Review our plan to email a receipt after checkout. Pause after QA.` | The lead assigns reviews. QA reports and the run pauses with a checkpoint. |
| `Evaluate this workflow.` | Trace the handoffs and possible failures without advancing the active task. |
| `Continue.` | Complete the remaining reviews and return one combined answer. |
| `Give me a checkpoint.` | Copy the current task, decisions and remaining work into another chat with the same instructions. |
| `Reset the run.` | Clear the active task and its progress. Keep the roles. |

## Existing worlds

You can paste an existing `world.json`, relevant prompts or evaluation cases into chat. The skill uses the content you supply. It does not search your machine, create a `.agent-world/` folder or write changes back. The [legacy example](examples/legacy-world/world.example.json), [prompts](examples/legacy-world/prompts/) and [schema](examples/legacy-world/world.schema.json) are optional reference material outside the skill.

Routing and dry runs rely on model judgment. A dry run cannot serve as a deterministic test gate. Studio, the command-line tools and automatic disk recovery have been retired. Earlier plans and test records under `.docs/` are historical.
