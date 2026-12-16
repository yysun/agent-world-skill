# Agent World benchmarks

Start with the [three usage levels](levels/README.md) for the latest comparison of quality, elapsed time and token use. To try the examples yourself, open the [beginner tutorial](../examples/Agent-World-Tutorial-Script.md).

## Tutorial experiments

| Question | Evidence |
| --- | --- |
| How much should I specify in my request? | [Goal, criteria and specialist skills](levels/README.md) |
| Should a verifier challenge each assumption? | [Nine scripts with a fixed sequence of roles](verification/README.md) |
| Who should plan a goal-only request? | [Dedicated planner](planner/README.md) and [earlier goal-only test](goal-only/README.md) |
| When is independent review worth the cost? | [Single pass, self-review and Agent World](three-way/README.md) |
| How did the testing start? | [OpenAI Docs comparison](comparison/README.md) and [one matched pair](benchmark/README.md) |
| Which steps were observed in ChatGPT? | [Rehearsal of the 14 numbered chats](Agent-World-Tutorial-Rehearsal.md) |

## Illustrated story reviews

| Question | Evidence |
| --- | --- |
| Can the planner supply missing expertise? | [Generated instructions](shiqu/README.md), [research and reconciliation](shiqu-research/README.md) and [full verification](shiqu-full/README.md) |
| What changed as the workflow evolved? | [Independent verification](yuanshi/README.md), [workflow composition](yuanshi-refactor/README.md) and [skill discovery](yuanshi-discovery/README.md) |
| How should the editor preserve specialist questions? | [Targeted replay](yuanshi-concerns/README.md), [automatic extraction](yuanshi-extraction/README.md) and [selective versus exhaustive checks](yuanshi-lean/README.md) |
| Did improvements hold across both story sets? | [Planner assignments](planner-outcomes/README.md) and [checking assumptions](premise-check/README.md) |

The reports preserve the inputs, judgments and versions used in each experiment. Older quoted prompts retain their original paths. For a replay, find former tutorial study folders under `benchmarks/` and the current script under `examples/`. The [installed skill instructions](../skills/agent-world/SKILL.md) define the default behavior.
