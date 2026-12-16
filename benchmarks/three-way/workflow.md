# Production routing

Read skills/agent-world/SKILL.md and apply it as the actual coordinator for one custom-dag workflow with four fresh native roles. Use fork_turns none for every role. No other files except review.md, this instruction and your assigned draft and reports. No programmatic agents. Do not write script content yourself.

1. Dispatch a native agent named writer. Substitute the assigned code for CODE in this exact message.

Write the entire script per videos/three-way/brief.md to videos/three-way/CODE.md now. Read the brief first and use only the inputs and specialist skills it specifies. No other files or directory listings. Do the single initial writing stage and mechanical validation only. Do not delegate. Stop when complete and return a short status without excerpts.

2. Wait for completion. Use a file copy in videos/three-way/ to freeze CODE.md as CODE-v0.md before any revision. Now dispatch three independent native reviewers named accuracy, story and beginner. Start as many as capacity allows before waiting, queue any remaining. Give each only the respective perspective and this instruction, substituting CODE and ROLE.

Read videos/three-way/review.md and apply only the ROLE check to the entire draft videos/three-way/CODE.md. Use videos/benchmark/evidence.md plus the prompt blocks in the draft as facts. Read only those three files in one command with max_output_tokens 19000 to avoid truncation. No prior material or other drafts. Do not execute prompts, edit files or delegate. Return APPROVE or REVISE for this version with cue-specific findings, at most 130 words. No other steps.

3. Wait for all reports. If any REVISE, send all findings to the SAME writer via followup_task for a focused edit, only substantive fixes and a mechanical recheck using check.py, under 2600 generated tokens. Then use followup_task for ALL THREE SAME reviewers to check the latest version against their findings and regressions, one read of the diff between frozen and current file plus changed cues as needed, explicit verdict under 70 words. Keep reviewers independent. If a material rejection remains, save CODE-v1.md and repeat once with that diff. Do not alter the frozen first draft. Only finish approved after all three approve the current file. If no revision is necessary, keep the approvals and explain.
4. Return only the sequence, short concrete findings, revisions and final status per role (under 160 words). No drafts or quotes over a few words. Never change other files or inspect other runs. No live rehearsal or video.

Budget is shared across all agents. Use concise instructions and minimal coordinator work. Max two revisions, 12 minutes, aim under 26k total generated tokens including roles, 260k fresh input plus output. The parent monitors usage. Do not read session files. If an agent is unavailable because of capacity, wait for a slot and retry. Do not outsource coordination to the writer.
