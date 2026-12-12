# Agent World

Run a team of named roles in a ChatGPT conversation. One [SKILL.md](skills/agent-world/SKILL.md) contains all ten patterns, the handoff rules and the evaluation procedure. Setup and execution happen in chat. No local folder, generated configuration, code execution or separate API account is required.

## Start in ChatGPT web

Open [SKILL.md](skills/agent-world/SKILL.md) and copy from the `# Agent World` heading to the end. Paste it into a chat followed by your task. To reuse the instructions across chats, add them under **Project settings → Instructions** in a [ChatGPT project](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

If your workspace has [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt), you can also use **Plugins → Skills → Add → Create with editor**. Name it `agent-world` and use the description and instructions in the file. In Codex, install the [agent-world folder](skills/agent-world/) and invoke `$agent-world`.

Try one message.

> Agent World, run a debate about whether we should make registration mandatory before checkout. We want fewer abandoned carts, and we have no conversion data yet. Give me the verdict and one experiment that could change it.

The pro and con roles argue the decision. The judge weighs both cases and proposes a test. Without independent agents, the same model performs each role in sequence. Agreement between roles adds no independent evidence.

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
