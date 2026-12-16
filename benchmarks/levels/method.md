# How the three request formats were tested

The question was what happens when a user supplies different amounts of guidance to the same engine. The [protocol](protocol.md) preceded production. The previous [verification study](../verification/method.md) varied engines on a fixed route. Here the engine stayed constant and could take different routes. Historical scripts and ratings are excluded.

## The inputs

The project [skill](../../skills/agent-world/SKILL.md) at f12ef54 was copied without changes into every isolated working folder. Its SHA-256 was `9d49665536f6c574a63582d621c5218970b9b237e917b95b1fe9e45848494f69`. The scripts teach the current product, including a goal-only example. That example appears in every condition regardless of how the writing team was briefed.

| Level | What the coordinator received |
| --- | --- |
| [1 · Goal](receipts/level1.txt) | The tutorial task |
| [2 · Goal and criteria](receipts/level2.txt) | The same task plus the three review questions about evidence, story payoff and beginner use |
| [3 · Goal, skills and criteria](receipts/level3.txt) | The same task and questions plus openai-docs for accuracy and video-spec-builder for pacing |

Every team also got the [recording requirements](../verification/goal.md) without the old directory-specific line, [rehearsal record](../verification/evidence.md), [timed template](../verification/template.md) and [build tool](../verification/build.py). The common inputs fix 15 prompts, 77 timed cues, caption rules and four silent windows. This is a controlled rewrite, so even level 1 has a detailed production brief. The level 3 request uses the explicit three-field shortcut. Its effects include how the review is run and whether a separate planner is needed. There is no condition varying skill names alone.

Production used the existing Codex subscription. Each fresh CLI coordinator managed native subagents within one trial. Three coordinators could run at once. As a slot opened the next trial started, in order 11, 12, 13, 22, 23, 21, 33, 31, 32. The first digit is the block and the second is the level. Coordination, planning, writing, reviews, revisions and final checks all count. No model API bill was calculated. The closed evidence set allowed method adaptation from local skills but excluded web research, live installations and rehearsals.

## What the files establish

- [Role records](roles.csv) capture model, effort, timestamps and token deltas per native turn. A follow-up on the same thread gets only the change since its previous turn. The coordinator row includes time waiting for workers. Elapsed time spans earliest start to last result. Active seconds add overlapping durations including coordinator waits, so use elapsed time to estimate how long a user waited. Cache reuse varies. Net tokens equal fresh input plus all output. Total adds cached input. Output already contains any reasoning tokens.
- [Receipts](receipts/) contain the completed public role reports, including approvals, objections and recorded limitations. Machine paths and thread identifiers are generalized. Reported decisions are distinct from observed text. The headers column records skill text markers in tool responses, including candidate reads. It cannot prove correct application. A file can also be read partially without emitting a recognizable header.
- [Checks](checks.csv) preserve SHA-256 hashes of first and final scripts. The [original validator](../verification/validate.py) checks rendered tables, unchanged prompts and times, rewritten cells, required navigation and silent intervals. The [expanded speech estimate](../verification/speech.py) also expands abbreviations and some numbers. It is a sensitivity check. Neither validator measures a human reading aloud.
- [Ballots](ballots/) preserve judge outputs and the three SHA-256 hashes each judge received in X, Y, Z order. Each blind session saw only the common goal and constraints, rehearsal evidence, anonymous copies and [rubric](ballots/rubric.txt). No process records, assignment labels, previous drafts or costs were supplied. Opposite reading orders per block place each level twice in each position. Multiple pair comparisons by one judge are correlated.
- [Scores](scores.csv) give five equally weighted ratings per submission per judge. The sum times four yields the 100-point score. Each level has three scripts, six ratings, 36 walkthrough checks and 12 paired judgments. Pair preferences can distinguish scripts with equal numeric scores. The [match table](matches.csv) shows the first level’s points per block out of two. Two 1–1 splits and one 2–0 win do not meet the two-block threshold.

## Recalculate

With Python 3 and markdown-it-py, run `python3 -B benchmarks/levels/report.py` from the project root. This uses the archived role data and ballots, rechecks each submitted script and produces the comparison tables without requesting any model work. The private CLI session logs are excluded.

The remaining scripts document the live study. [run.py](run.py) builds the prompts and dispatches the production or judging jobs. [freeze.py](freeze.py) preserves outputs. [meter.py](meter.py) extracts metering from matching local sessions. [collect.py](collect.py) captures receipts and checks the anonymous copies. Use a new study folder for any new experiment to preserve the existing submissions.
