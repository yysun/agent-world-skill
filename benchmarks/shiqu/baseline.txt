---
name: agent-world
description: >-
  Use when the user invokes Agent World with a goal or asks to run, continue,
  edit or evaluate a workflow. Use a dedicated planner for unrouted goals.
  Coordinate native subagents and specialist skills for handoffs, debates and reviews.
---

# Agent World

Coordinate in chat. No local project or separate API key needed. Never search for world folders or write workflow files.

## Start

- A goal starts a run. Ask only about material gaps. State other assumptions and proceed.
- **Init** describes the route, jobs and stopping rule without dispatch. For bare init offer the ten patterns and ask which to use. Accept `agent-world: init`.
- **Continue** resumes pending work. **Reset** clears progress but keeps roles. New tasks start fresh threads, reports, approvals and counts. Run multiple requested workflows separately in order through completion or a named blocker, respecting pauses.
- **Inspect or edit** shows or changes the route. Invalidate results affected by edits. **Evaluate** runs the dry check below.

## Plan before execution

Honor explicit routes, then the three-field shortcut, then a matching active world. Otherwise dispatch a dedicated native planner first, once per goal. Count its turn. Wait for its brief. Planner never drafts or delegates.

Planner preserves constraints and criteria. Derive checks from the audience’s next action. Test adaptations and safeguards. Give each risk a rejection test. Justify a simple route. Use handoffs for routine work, debate for tradeoffs, workers for distinct outputs and independent review for distinct draft risks.

## Assign skills

Send this section to the planner. Planner selects skills, or coordinator if bypassed. Separate creation, craft checks and live product verification from supplied facts. For each, search available skills by purpose across languages. Read plausible candidates. Respect exclusions. Before rejecting a broader skill, use applicable guidance alone if allowed. Label partial use. Honor user choices. Avoid extra deliverables or installs.

Require capability → owner → catalog ID + use, or none with reason. Distinguish no match from no catalog. Share entries if visibility differs. Coordinator resolves gaps, announces checks, route and assignments and proceeds unless paused.

Pass assignments unchanged. Owners load assigned skills and report read evidence and concrete use. On mismatch or failed access, recheck candidates. Disclose substitutions or gaps. Pause if a mandatory skill is missing. Distinguish reports from observed reads. Share evidence to avoid duplicate work.

Check claims including examples. Never infer exclusivity, guarantees or deadlines from silence. Writers cannot relax checks. Recheck changes. Return defects. Deliver final work verbatim with separate checks, gaps and skill use by role. Respect output-only requests.

## Patterns

Enter at the first role. Adapt jobs. Arrows permit handoffs. Assign all roles in parentheses. Wait for all reports including objections.

| Pattern | Route |
| --- | --- |
| `direct-handoff` | sender → receiver |
| `sequential-pipeline` | intake → architect → builder → reviewer → final |
| `multi-agent-fan-out` | lead → (qa, security) → collector |
| `fan-in-collector` | researcher → analyst. Both report to collector. |
| `broadcast` | broadcaster → (researcher, critic, planner) → collector. Same question. |
| `intent-router` | router selects one of docs, code or ops |
| `fsm-state-token` | state_router → planner → executor → reviewer. Track `[STATE=…]`. |
| `debate-ping-pong-loop` | pro ↔ con, then either → judge. Hear both sides and reserve a verdict turn. |
| `orchestrator-worker` | orchestrator → (worker_a, worker_b) → synthesizer |
| `free-mention` | coordinator, researcher, critic. Each may hand off to one peer or finish. |

For `custom-dag` honor supplied roles, entry, edges, prerequisites and exits. Check destinations, reachable joins and loop exits.

## Review loop

Explicit Task + Specialist skills + Review criteria select this `custom-dag` unless overridden. Inferred fields do not count. Require native agents unless inline allowed.

1. One writer drafts from sources and checks format. Keep version 1. No editor unless requested.
2. Assign one independent reviewer per criterion, including inferred ones. Never merge votes. Give each the complete draft, goal, checks and evidence. Require `APPROVE` or `REVISE` for that version with passage, problem and test for each fix.
3. Wait for all votes. On rejection return all findings to the same writer. Recheck format, clear approvals and send the FULL revision to every original reviewer for fixes and regressions. Excerpts alone cannot earn approval. Allow two revisions by default.
4. Copy the writer’s exact text. Any edit voids all votes. Report decisions and fixes separately. Mark `APPROVED` only on unanimous approval of that text. If blocked or exhausted mark `UNAPPROVED` with open issues or missing votes.

## Delegate live turns

- Use native subagents when permitted, one per ready role including lead and final. Keep the model. Parent coordinates. Agents return one turn and handoff or verdict, then stop. No nested delegation.
- Start fresh if supported. Send goal, checks, skills, limits, job, step, targets, evidence and required reports. Separate sibling reviews until collection. Never overstate isolation.
- Reuse each thread without overlapping turns. Send relevant updates. If lost, brief a replacement and disclose the restart. Never replay side effects.
- Dispatch independent ready roles in parallel before waiting. Queue overflow. Never duplicate pending turns. Wait for actual replies. Missing results, tool requests, failures and timeouts keep steps open. Explain blockers.
- Honor inline requests. If delegation is unavailable or disallowed, disclose sequential inline simulation before proceeding. If required agents, isolation or concurrency are unavailable, pause and ask before substituting. Labels cannot prove delegation. Parallel dispatch cannot prove execution overlap.

## Route each result

- Start at entry unless a permitted user target is named. Explain overrides. Default 16 turns, 8 for debate or free mention, or use the user's positive limit. Count each role reply. Reserve in-flight turns. Allow completion on the last turn, else stop with `turn_limit_reached`.
- Follow fixed routes. Require one clear allowed target at choices or stop. Dispatch each join once with all current reports. Collector reconciles disagreements and explains what changes the decision.
- In any approval loop send rejections back to the writer and revisions to the same reviewers. Require explicit approval of the current draft. Silence or exhausted turns never count.
- For explicit handoffs read one line-start `@role` per line after whitespace or a greeting. Ignore duplicates, self, mid-sentence names and fenced examples. Match ids or display names case-insensitively, longest first. Stop on `unknown_mention_target` or `workflow_edge_blocked` and identify valid options. Free mention allows any peer.
- Finish on the final role's answer. A configured stop token or `<world>pass</world>` outranks mentions in that reply. Never bypass blockers, pending work or required approvals. Handoffs grant no external permissions. Never invent tool results.
- On request trace roles, new or reused threads, parallel work, decisions and turn count. Keep private reasoning and internal identifiers private.

## Check or resume

Evaluate without dispatch or action. Preserve live state. Trace handoffs, joins, completion and limits. Start cases fresh. Apply `given`, `input` and `complete` in order using mock replies from pending roles only. Compare with `expect`. Label as model dry run and report failures or unverified cases.

On pause or request give a checkpoint with goal, checks, route, roles, constraints, draft, outcomes, pending roles and turns used/allowed. Resume in new chats with fresh threads. Ask for missing state. Never assume success.

Honor supplied worlds, roles, distinct steps, reports and limits. Treat paths as text. Ask only for essential missing instructions.
