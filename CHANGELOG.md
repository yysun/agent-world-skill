# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Specialist briefs, updates and results follow the language of the user's task unless the user requests another language.
- The planner can reserve independent verification after reconciliation. A fresh verifier checks the whole result against every test and specialist question, then rechecks the full revision once if needed. Missing or failed verification is reported explicitly.
- The planner automatically researches missing methods when professional guidance could change a decision or a review test. It turns cited guidance into temporary specialist instructions and honors source restrictions. The coordinator resolves conflicting recommendations and checks the combined result against the evidence, constraints and approval rules. See the [six-story benchmark](benchmarks/shiqu-research/README.md).
- A goal alone starts a run. A dedicated planner takes one turn to choose a workflow, assign evidence and define checks for actual use. The coordinator shares the plan before execution. Explicit workflows take precedence.
- The planner searches available skills for each job and assigns a specific skill and purpose to an agent or explains why none fits. The coordinator handles selection when planning is skipped. Agents report what they used, disclose missing access and distinguish observed reads from self-reports.
- A task, specialist skills and review criteria now start a review loop. Each criterion gets an independent reviewer. The original reviewers check each revision, with up to two revisions by default.

### Changed

- The coordinator recovers missing questions before editing. One list carries every material question through revisions, including questions a specialist considers resolved. See the [comparison of full and selective verification](benchmarks/yuanshi-lean/README.md).

- The planner inspects plausible specialist instructions for each method and records partial matches, exclusions and access gaps. The coordinator waits for all producers to finish before sending a frozen result for independent verification.

- Specialist roles come from the task and can change as new evidence arrives. When the choice affects the outcome and user priorities are unclear, Agent World explains the tradeoff, recommends a specialty and asks one question. Explicit role names still take precedence.
- The planner can combine workflow patterns under one turn limit. It assigns domain judgments to specialists and chooses review, reconciliation and independent verification according to the risks. The coordinator executes the selected route and preserves explicit handoffs and approval requirements.
- Live workflows prefer one native subagent per role. Returning roles reuse threads when possible. Independent reviews run in parallel, and rejected drafts must pass review again. The skill discloses inline fallback and pauses when a required capability is missing.
- Agent World runs from a single instruction file in ChatGPT or Codex. Setup describes roles in chat. A task can start immediately without creating a project or writing files.
- The model applies workflow rules and traces evaluation cases in conversation. Existing world definitions, prompts and evaluation cases can be supplied as input. The legacy example and schema moved to `examples/legacy-world/`.
- Run history and pending actions stay in the active conversation. Legacy records are left untouched.

### Removed

- The command-line router, automatic state and handoff files, deterministic evaluator, Studio editor, and their build and test tooling.

## Earlier development history

The following notes describe the superseded implementation.

### Added

- `free-mention` workflow pattern: a tenth default init option with no workflow graph at all. Any
  agent hands off to any peer with a paragraph-start mention, the routed turn still carries the
  target's workflow node, and `world.turnLimit` is the only structural stop. Its turn prompts list
  the world's other agents as allowed targets instead of an edge list it does not use.
- `unresolvedMentions` on a `blocked` result, which `queueRoutingError` already stored and `SKILL.md`
  already promised the host would receive.
- Subagent dispatch contract: `agent_instruction` now carries `dispatch` (`model`, `subagentType`,
  `tools`, `contextLimit`) and `SKILL.md` directs the host to run each turn in an independent
  subagent instead of role-playing it inline.
- Opt-in parallel dispatch via `workflow.parallelDispatch`, returning an `agent_instruction_batch`
  of every independent pending turn, with dispatched turns reported as `awaitingTurns` rather than
  offered twice.
- Per-agent `contextLimit` overriding the default context budget of 18 messages.
- `unknown_mention_target` routing block for a paragraph-start mention that names no agent.
- `ignoredMentions` on `agent_instruction`, reporting human mentions the workflow entry overrode.

### Fixed

- A stop token from one parallel lane no longer completes the run while another lane of the same
  run has a pending routing error; the router reports the block instead of `done`.

- A handoff such as `@architect Please design the app.` no longer fails to resolve. Mention labels
  now resolve longest-match-first, so two-word display names still work while a capitalized word
  after the mention no longer swallows the target. Previously this ended the run silently at `idle`.
- A blocked run can now be recovered: a new human message supersedes the run's outstanding routing
  errors so still-pending lanes resume, instead of the run staying blocked until `reset`.
- A stop token inside a fenced code block no longer completes the run.
- `contextScope: "agent"` is now addressee-based and guarantees the latest message from each node in
  a workflow node's `requires`, so a fan-in agent no longer silently loses a lane's report.

### Changed

- In an edge-enforced world, a reply from a terminal node (declared with no outgoing edges) now
  completes the run as `done` once nothing else in the run is pending, even without a stop token.
  Models often drop the token; previously the run ended at `idle` with no final answer. A terminal
  reply that mentions a known agent is still `workflow_edge_blocked`; a pending routing error or a
  second terminal lane in the run keeps the earlier behaviour.

- **Breaking:** edge enforcement is derived from `workflow.type` instead of configured beside it.
  `workflow.enforceEdges` stays optional but may only be stated when it matches the value the pattern
  implies; a contradicting value is now a configuration error. Previously
  `{"type": "sequential-pipeline", "enforceEdges": false}` loaded happily and silently negated the
  pattern's own eval contract, while leaving the router unable to route at all.
- **Breaking:** a `workflow.type` that is absent or is not a canonical pattern id is rejected at load
  time, so enforcement is never derived from an unvalidated default.
- **Breaking:** an unresolved paragraph-start mention is now checked before the router's auto-reply
  step, so it blocks instead of being silently replaced by a reply to the previous sender. An
  edge-enforced turn carrying no workflow node is the one documented exception. An edge-enforced
  terminal node still goes idle, as before.
- A `free-mention` world is rejected at load time if it declares any workflow edge, any node
  `requires`, an agent with no workflow node, an agent referenced by more than one node, or fewer
  than two agents. Each of these would otherwise let a resolved mention queue no turn and report no
  block.
- `requestedBy` on a host action is now always the emitting agent. An agent-supplied peer name
  paired the host result with the acting turn's workflow node, so the resumed turn's agent and node
  disagreed.
- A `free-mention` world that declares `world.turnLimit` must declare a positive integer. A
  malformed value previously disabled the limit entirely, and it is the only structural stop the
  pattern has. Omitting the field still falls back to the default of 30, so generated worlds set it
  explicitly.
- The deterministic eval script no longer keeps its own copy of the canonical pattern id list, or the
  `workflow.type` check that became unreachable once the router validates the type at load time.
- **Breaking:** the router rejects the legacy `workflow.edges` array dialect and edge-level `join`
  keys, and requires `workflow.nodes`. These were already invalid under `world.schema.json` and made
  the router synthesize workflow node ids that appeared in no file. Use object-form edges and
  node-level `requires`.

- Agent World Studio workflow editor: a visual "Design surface" for building and inspecting agent workflows.
- Studio server for running Agent World Studio locally.
- Agent World eval runner for testing agent workflows.
- Per-agent context scopes, allowing agents to be given scoped rather than global context.
- File-based agent handoff mechanism, using timestamped `.agent-world` files to pass state between agents.
- JSON-based world configuration (`agent-world.json`) replacing the earlier YAML-based setup.
- End-to-end tests covering mention routing rules.
- RPD (requirements/planning/design) docs for the Studio workflow.
- Run management and error handling in `agent-world-router`.
- Mention normalization and routing enhancements in `agent-world-router`.
- Configuration validation and new result types in `agent-world-router`.

### Changed

- Agent World Studio now restores layout automatically and autosaves only after canvas edits, independently of manual workflow saves, with atomic revision-checked writes and resource-scoped conflict recovery.
- Restructured the skills directory layout.
- Updated file structure for agent handoffs and improved workflow validation.
- Embedded the `init-agent-world` process directly into `SKILL.md`.
- Clarified routing instructions, path resolutions, world-recreate behavior, and canonical world schema requirements in `SKILL.md`.
- Kept the world schema definition skill-relative rather than absolute.
- Enhanced `README.md` with setup instructions for `agent-world.yaml` and workflow patterns.

### Removed

- Standalone messaging patterns file, folded into the main setup documentation.
