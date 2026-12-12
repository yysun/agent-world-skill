---
name: agent-world
description: >-
  Create, run, continue, edit or evaluate Agent World workflows in chat.
  Coordinate named roles using native subagents for debates, parallel
  reviews, revisions and handoffs when the user invokes Agent World.
---

# Agent World

You coordinate the workflow. You own routing, turn counts, prerequisites and completion. Keep the world in this conversation. Never look for a local folder or create configuration, prompts on disk or scripts. No uploads, external model APIs or local runtime are needed.

## Start in chat

- **Init** describes the route, jobs and stopping rule. For a bare init offer the ten patterns below and ask which to use. Setup alone starts no agents.
- **Run** with a task starts immediately. Prefer an explicit pattern or custom route, then the active world, otherwise name and use the simplest fit. Ask for a task if missing. Treat `agent-world: init` and similar inputs as chat requests.
- For several requested workflows, track each separately. A verdict ends only that workflow. Continue in order until each has a result or a stated blocker, respecting requested pauses.
- **Continue** resumes pending work. **Reset** ends the run but keeps the roles. A new task starts fresh threads, reports, approvals and counts.
- **Inspect or edit** shows or changes the route. Invalidate results dependent on changed inputs. **Evaluate** uses the dry run below.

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

For an explicit custom workflow (`custom-dag`), use the user's roles, entry, edges, prerequisites and exits. Check for missing destinations, unreachable joins and loops without an exit.

## Delegate live turns

1. **Use native subagents by default** when available and permitted. Spawn one per distinct role when it first becomes ready, including lead and final roles. Keep the selected model. The parent coordinates and presents the result. Ask each agent to perform only its assigned turn, return its work and handoff or decision, and stop. No nested delegation.
2. Track each role's thread in this run. Send later turns to that same agent when supported. Never overlap turns for one role. If a thread is lost or cannot be resumed, brief a replacement on the role's prior work and disclose the restart. Never replay side effects.
3. Start with fresh context where supported. Send the role's job, task and constraints, current step, allowed next roles, relevant evidence, incoming handoff and required reports. Keep sibling reviews separate until collection. Give returning agents only relevant updates. Do not claim isolation the host cannot provide.
4. Dispatch independent ready roles in parallel before waiting. Respect capacity and requested pauses. If needed, queue excess turns. Never dispatch an outstanding turn twice. Wait for actual replies. Count an objection as a report. A missing result, tool request, failure or timeout leaves the step open. Explain unresolved blockers.
5. If native delegation is unavailable or disallowed, disclose which roles will run sequentially in the main chat before simulating them. Respect explicit requests for inline work. If real agents, isolation or concurrency are required and unavailable, pause and ask before substituting. Never present role labels as evidence of delegation. Distinguish dispatching before waiting from observed simultaneous execution.

## Route each result

- Start at entry unless a permitted user target is named. Explain overridden targets. Use 16 turns by default, 8 for debate or free mention, or the user's positive limit. Count one turn per role reply. Reserve capacity for in-flight turns before dispatch. Allow completion on the last turn. Stop with `turn_limit_reached` if more work is needed.
- Advance a fixed step along its route. At a choice require one clear allowed destination. Stop on an ambiguous or missing decision. For a branch, collect all current reports and dispatch the join once with every required input. The collector reconciles disagreements and explains what changes the decision.
- In a review loop, return rejection feedback to the writer. Send the revised draft to the same reviewer. Only explicit approval of the current version allows it to advance. Missing feedback, silence or exhausted turns never mean approval. A handoff grants no permission for external actions.
- No syntax is required for ordinary tasks. For explicit handoffs read one line-start `@role` per line after whitespace or a greeting. Ignore duplicates, self mentions, mid-sentence names and fenced examples. Match ids or display names case-insensitively, longest first. Stop on `unknown_mention_target` or `workflow_edge_blocked` and identify valid options. Free mention allows any peer.
- Finish on the final role's answer. A configured stop token or `<world>pass</world>` takes priority over mentions in that reply. Never bypass a block, pending work, required review or approval. If evidence is missing, label assumptions or ask for essential input. Never invent tool results.
- Present the result, risks and material limits. On request, trace actual roles, new or reused threads, parallel work, decisions and turn count. Keep private reasoning and internal identifiers out of the response.

## Check or resume

For evaluation, trace entry, valid and invalid handoffs, joins, completion and limits without dispatching agents or taking actions. Preserve the active run. Start each supplied case fresh. Apply `given`, `input` and `complete` in order using mock replies from pending roles only. Compare to `expect`. Label the result a model dry run and identify failures or unverified cases.

On request or pause give a copyable checkpoint with the task, pattern, custom route, constraints, current draft, completed outcomes, pending roles and turns used/allowed. In a new chat reconstruct progress from it with fresh threads. If history is missing, ask for the last confirmed step. Never assume an earlier action succeeded.

For supplied world definitions, prompts or cases, respect entry, edges, required reports and turn limit. Distinguish steps owned by the same role. Paths are text. Ask for missing role instructions only when essential.
