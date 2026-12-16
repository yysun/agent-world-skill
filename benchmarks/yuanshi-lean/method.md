# How to audit this comparison

The [protocol](protocol.md) was set before dispatch. The [new skill](engine.txt) ran with native Codex agents and the same model, reasoning effort, production budget, three concurrent seats and 5,500-character editorial limit. Hashes for all five books, captions, source excerpts and 104 paintings [match both prior runs](inputs.sha256). The benchmark did not change the story files or install anything in the ChatGPT app.

## Production

1. A [fresh planner](planner.md) received the [same Chinese goal](../yuanshi/goal.txt). Its [plan](plan.md) chose one reviewer per story, one editor and a fresh verifier, with a conditional repair. It assigned the Shiqu skill's rules on distinguishing the original, saved panels and proposed changes. The planner, reviewers and editor read the relevant skill text. The selection of a local specialist in this run is another variable that could affect the comparison.
2. Each [reviewer](worker.md) first viewed the captions and paintings, [recorded an impression](reader-order.csv) and then consulted the source notes. Reports are preserved for [王著](roles/1.md), [耶律楚材](roles/2.md), [哈剌哈孙](roles/3.md), [张养浩](roles/4.md) and [郭守敬](roles/5.md). No previous verdict or example of a missed issue appeared in the assignments.
3. The [editor](editor.md) screened the reports during reconciliation. This removed a separate turn for finding omissions. The [routing script](route.py) used only IDs selected by the editor, preserved the exact lines and rejected references to missing questions. These scripts measure the standalone instructions. The skill works without the scripts.
4. The [verifier](verifier.md) received the frozen result, [required tests](check.md), selected questions and sources. The planner required a basic check on each story, including original numbering, arithmetic and one high-risk transition. This is why all five contact sheets remained in scope. The verifier did not have to document a line-by-line answer for each settled concern.

## Independent quality judging

The judges had separate fresh threads, full original materials, three unlabeled answers and the [same editorial rubric](judge.md). [All six orders](blind.py) were used so every answer appeared twice in every position. Judges used the same five criteria for all three answers. Five scores from 1 to 5 sum to a maximum of 25 per story. Multiply by four, then average over the five stories and six judges. The [votes](votes.csv) report higher and tied scores without a forced preference. The prior two answers were rescored here. Earlier published scores used different pairings and cannot be combined with the new panel.

Production costs come from timestamped [role receipts](roles.csv) and the two archived production logs. Elapsed time includes queueing, handoffs and repairs from planner start through the last required role. Summed role seconds count parallel work separately. The totals exclude setup, parent orchestration, a small routing simulation and the six judges. Token counts describe usage, not charges.

## Routing controls

A separate simulated evaluation with the same skill skipped a spacing check after a calendar date had been confirmed. It escalated conflicting refund advice, an unsupported meal entitlement and a billing-unit change with its dependent totals. It discarded a premature verdict and retained an explicitly required check even when no other items were flagged. This exercise tested interpretation of the rule only.

## Recalculate the results

From this directory run `python3 -B -m unittest` and `python3 -B report.py`. The report checks the input manifests, archived answer hashes, role timing, full answer reads, ballot order, targeted questions and verification record. It rebuilds the cost and score tables and checks the arithmetic in the [transcribed edits](edits.csv) against the five headings. It does not rerun agents or read the private story library.

In [usage.csv](usage.csv), `fresh` counts uncached input, `net` adds generated output and `total` also includes cached input. Stage rows are subsets of production. Their durations exclude gaps between stages. The [handoffs](handoffs.csv) show when the matching full texts appeared in tool outputs. A read establishes access, not how strongly an agent relied on the text.
