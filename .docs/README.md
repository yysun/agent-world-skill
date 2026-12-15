# Agent World project records

The [skill instructions](../skills/agent-world/SKILL.md) define current behavior. See the [usage guide](../README.md) for setup and examples.

## Decisions and test evidence

- [Automatic skill selection](done/2026/12/15/skill-discovery.md) covers the current planner, six planning trials and two execution checks.
- [Dedicated planner benchmark](../videos/planner/README.md) compares the three approaches on full tutorial scripts before the skill selection change.
- [Goal-only ChatGPT trials](done/2026/12/15/goal-only.md) document the failures that motivated clearer review and approval rules.
- [Native subagent tests](done/2026/12/12/native-subagent-workflows.md) cover dispatch, handoffs and thread reuse.

The former runtime, Studio and their test procedures are historical. The instruction-only skill supersedes those requirements and plans.
