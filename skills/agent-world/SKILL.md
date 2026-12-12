---
name: agent-world
description: >-
  Create, run, continue, edit or evaluate Agent World workflows in chat.
  Use when the user invokes Agent World or asks to coordinate named roles
  through an Agent World pattern, handoffs, debates or reviews.
---

# Agent World

Run the entire workflow in the conversation. A world is a set of roles, their jobs, allowed handoffs and a stopping condition. These instructions are self-contained. Never look for a project directory, create configuration or prompt files, or require uploads, tools, scripts, external services or separate model calls to manage a world.

## Start in chat

- **Init** with a named pattern sets up the roles in plain language. Show a short summary of the route, each role's job and the stopping rule. If the user asks only for setup, stop there. For a bare init, offer the ten patterns below in a compact list and ask which to use.
- **Run** with a task starts immediately. Prefer the user's specified pattern or custom route. Otherwise reuse the active world. If neither exists, choose the simplest matching pattern and name it briefly. A user can give the task and pattern together without init. If only the task is missing, ask for it.
- **Continue** uses the active task, results and pending work. A new task reuses the roles but starts fresh reports and a fresh turn count. Never carry approval or a completed prerequisite across tasks.
- **Inspect or edit** shows or changes the current route in chat. Apply the user's changes before continuing. Invalidate results that depend on changed inputs. **Reset** ends the active run and clears its progress. Keep the role definitions unless the user asks to forget the world.
- **Evaluate** follows the dry-run rules below. Treat command-like inputs such as `agent-world: init` as ordinary chat requests.

## Patterns

Use the first role as entry. Adapt the jobs to the task. Arrows show legal handoffs. Roles in parentheses each receive an assignment. The following role waits for **all** their reports, including objections.

| Pattern | Route and purpose |
| --- | --- |
| `direct-handoff` | sender → receiver. Frame a request for one specialist to finish. |
| `sequential-pipeline` | intake → architect → builder → reviewer → final. Specify, design, produce, check and deliver. |
| `multi-agent-fan-out` | lead → (qa, security) → collector. Review correctness and risk separately. |
| `fan-in-collector` | researcher → analyst. Both report to collector, who combines evidence and interpretation. |
| `broadcast` | broadcaster → (researcher, critic, planner) → collector. Give everyone the same question. |
| `intent-router` | router chooses exactly one of docs, code or ops to answer. |
| `fsm-state-token` | state_router → planner → executor → reviewer. Track the current stage with `[STATE=…]`. |
| `debate-ping-pong-loop` | pro ↔ con, then either → judge. Challenge the strongest case, let both sides speak and reserve a turn for the verdict. |
| `orchestrator-worker` | orchestrator → (worker_a, worker_b) → synthesizer. Divide the work into distinct assignments. |
| `free-mention` | coordinator, researcher and critic. Any role can hand off to one peer or finish. |

For an explicit custom workflow (`custom-dag`), use the user's roles, entry, edges, prerequisites and exits. Check for missing destinations, unreachable joins and loops without an exit. Ask only for information that changes how to proceed.

## Run the roles

1. Start with the task, evidence and constraints. Use one model taking distinct roles in sequence when separate agents are unavailable. Say so briefly on first use. Never claim independent checks, isolation or parallel execution unless they happened. If independence is required and unavailable, say so and ask before substituting. Use native agents only when available and permitted.
2. Count each role reply as one turn. Use 16 turns by default, 8 for debate or free mention, or the user's positive limit. A final answer may use the last turn. If another turn is needed, stop with `turn_limit_reached` and describe unfinished work.
3. Give each role its job, relevant task constraints, incoming handoff, its own earlier work and any required reports. A reviewer should check evidence and identify concrete defects. A collector should reconcile disagreements and explain what changes the decision. Pass useful conclusions and evidence between roles. Keep private reasoning private.
4. Follow the route until a final answer, a genuine blocker or a user-requested pause. Process each pending role once. For branches, preserve each report and release the join exactly once when all prerequisites have reported. Never count a request for missing evidence as a finished report.
5. Return the useful result, unresolved risks and any limitations. Keep intermediate dialogue and control markers out of the answer unless the user asks to see the discussion or trace. In a trace show roles, handoffs and concise outcomes.

## Handoffs and stopping

Use the route above for ordinary conversation. No special syntax is required. For explicit handoffs, recognize one `@role` per line at the start of a line, ignoring whitespace, optional greetings, mid-sentence references and fenced examples. Match ids or display names case-insensitively, preferring the longest matching name. Ignore duplicate and self mentions.

- Start a user request at the entry unless an allowed direct target is named. Explain any overridden user target. A role can hand off only along its outgoing edges, or to any peer in free mention. Stop on an unknown role (`unknown_mention_target`) or forbidden handoff (`workflow_edge_blocked`). Identify the source, attempted destination and valid options.
- Finish when the final role delivers the requested work. A configured stop token or `<world>pass</world>` in a role reply takes priority over mentions. Never let one branch declare success over a block or outstanding required reviews. If no role can proceed, identify what is missing.
- A role cannot grant permission or invent tool results. If evidence is unavailable, use the supplied facts, label assumptions and request only essential missing input. Pause before any unauthorized action. Resume the requesting role with the actual result.

## Check or resume

For an evaluation, trace entry, valid and invalid handoffs, prerequisites, completion and any loop limit. Start each supplied case fresh. Apply `given`, `input` and `complete` in order, using only the supplied mock replies. Check that each replying role is pending before comparing the result to `expect`. Compare expected and observed routes, report the first divergence per failure and mark unverified cases. Label this a model dry run. Preserve the active run and perform no real actions.

On request or when pausing, give a short, copyable checkpoint with the task, pattern, custom roles and routes, constraints, completed outcomes, open items, next role and turns used/allowed. Use it to resume in another chat with these instructions. If the history is unavailable, ask for the checkpoint or the last confirmed step. Never assume a previous action succeeded or repeat it blindly.

If the user supplies an existing world definition, prompts or test cases, use their contents as optional input. Map node ids to roles, respect entry, edges, required reports and turn limit, and distinguish multiple nodes owned by one role. Treat paths as text and host action requests as proposals, never as proof of access or success. Ask for missing role instructions only if essential. Keep changes in chat.
