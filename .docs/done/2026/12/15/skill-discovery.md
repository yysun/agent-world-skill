# Can the planner assign specialist skills from a goal alone?

**Yes for the tutorial we tested.** Searching the catalog found the candidates. Deciding which part of each skill applied to the job made the difference in the plans.

## Decision

Keep the dedicated planner as the default for a new goal. Users can still specify a workflow or use the [three-field shortcut](../../../../../README.md#copy-the-review-loop-into-chatgpt) when they already know the review criteria and specialists. In those cases the coordinator handles skill selection without an extra planning turn.

In the [full tutorial comparison](../../../../../benchmarks/planner/README.md), the planner won six of six votes against the previous goal-only approach and tied guided review 3–3. Guided review took 24 seconds less at the median. The reason to keep the planner is that users can get started without designing a review process.

## What went wrong

In the [earlier full-script benchmark](../../../../../benchmarks/planner/README.md#how-the-planner-worked), the planner could assign a responsibility while leaving skill selection to the writer. Run 1 checked official guidance directly. In run 2 the writer picked a video skill after the planner said no extra skill was needed. In run 3 both picked the video skill. No run showed a read of `openai-docs`.

## Six planning turns in Codex

Three fresh native planners per instruction version received the same [tutorial goal and constraints](../../../../../benchmarks/planner/assignment.md), with no specialist names in the request. Each received this instruction.

> You are the dedicated planner. Read skills/agent-world/SKILL.md including Assign skills and perform the planning turn only for the goal and constraints in videos/planner/assignment.md. Use your actual host skills catalog, including reading candidates as needed. Only use that assignment, allowed inputs and candidate skills. Do not execute the plan, edit files, browse, make a video, or delegate. Return your concise plan and assignments (under 230 words).

| Instructions | Read both skill files | Assigned video guidance | Assigned product verification | Assigned both |
| --- | ---: | ---: | ---: | ---: |
| Intermediate version with catalog search and explicit ownership | 3/3 | 0/3 | 1/3 | 0/3 |
| [Current version](../../../../../skills/agent-world/SKILL.md#assign-skills) with separate checks for each part of the job | 3/3 | 3/3 | 3/3 | 3/3 |

Tool results contained both instruction files in all six trials. Assignments came from the plans. All three initial planners rejected a video production workflow for a script-only request. The revised planners assigned `video-spec-builder` for pacing or scene design alone. They assigned `openai-docs` to check current setup instructions and kept the supplied rehearsal record as the source for demo outcomes.

The skill contains no list of preferred specialists. It asks the planner to read plausible matches, respect exclusions and use narrower guidance only when allowed. The coordinator passes the assignment to its owner and checks for missing access or substitutions.

## Did workers follow the plan?

- **Codex.** A separate goal requested a text-only 25-second beginner tutorial on selecting an installed ChatGPT skill and recovering if it was missing. The planner chose verification followed by writing. Worker tool results showed the verifier read `openai-docs` and the writer read `video-spec-builder`. The verifier checked official sources and the writer consulted the scene breakdown guidance.
- **ChatGPT.** After saving and reloading the installed instructions, a fresh GPT-6.2 Sol Medium chat received the [reusable shop-sign skill goal](../../../../../README.md#try-it-with-one-sentence). The Subagents panel showed a planner, writer, accuracy reviewer and beginner reviewer. Both reviewers approved the first draft. The planner reported using `skill-creator` and `writing-blocks`. The final report attributed `skill-creator` to the writer and beginner reviewer. The accuracy reviewer used the supplied offer directly. The interface confirmed the threads, but the writer's visible reply contained no independent record of a skill read.

These checks cover one repeated planning task and two short execution examples. They do not establish reliability across catalogs or measure changes in full-script quality, time or token use. The [original benchmark instructions](../../../../../benchmarks/planner/tested.txt) remain separate.
