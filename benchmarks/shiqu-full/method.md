# Replaying 悬疑6篇

## What changed

The [installation text](engine.txt) is the local Agent World body used by all three planners. In the ChatGPT skill editor the instructions matched the local text before saving. After reloading they matched with outer whitespace trimmed. The name, description and supporting files were left alone. The measured roles ran in Codex. The measurements do not describe latency or token consumption in ChatGPT web.

The [protocol](protocol.md) keeps the original goal, source precedence, six Chinese headings, task lengths and two specialist assignments. The [16 hashes](inputs.sha256) match the [original materials](../shiqu/inputs/README.md). Advisors inspected contact sheets rather than full-size images. No production library changes. Historical claims are evaluated against those inputs. General methods research was available only to planners. The same host catalog as before was available without preassigning another skill.

The benchmark compares successive deliverables. A and B are two opinions paired verbatim from the [first experiment](../shiqu/README.md). A used the original planner. B introduced generated specialist guidance. D is the reconciled research treatment from the [second experiment](../shiqu-research/README.md). We excluded the manually supplied skill control. E is the new integrated review. Several things changed together, including the instructions, source choices and number of checks. The comparison does not identify the effect of verification alone.

## Role boundaries

- A fresh [planner](assignment.md) received the catalog and instructions without story content. Each trial had one [text reviewer and one art reviewer](specialist.md) working in isolated sessions. The three available slots handled trials concurrently and queued specialists within a trial, as in the earlier experiment.
- A [coordinator](recovery.md) looked for omissions in the two reports. A separate [editor](editor.md) read the full evidence, made the editorial decisions and identified any new questions. These separate turns make the work measurable. The harness passed the original question lines through without rewriting them.
- The [independent verifier](verifier.md) received a read-only snapshot only after the editor finished. The verifier saw the sources, task, plan's tests and full question list, without editorial decisions. A failure goes back to its owner for repair and full recheck once. No quality retries.
- Six fresh [judges](judge.md) each scored four answers with all original materials. Both judges in a block saw the same answers in opposite orders. Each rated six stories on five dimensions from 1 to 5. Four times the sum gives a score out of 100 per story. Each condition averages 36 story assessments. Judges share a model. These are repeated model ratings, with three production trials per condition. Differences in writing or organization can reveal that some answers were reconciled.

## Accounting

The [role log](roles.csv) uses per-turn token deltas and recorded task duration from Codex. Observed tags indicate that identifying text appeared in tool outputs. The image count records image inputs. Neither is a guarantee that advice was applied correctly. Active time adds role durations without gaps, so it is comparable across separate batches. Elapsed time includes waiting and dispatch from the start of the planner to the end of the last required role. The earlier research answers went through editing in a later batch, making end-to-end elapsed time misleading for D.

Uncached input plus output is the primary usage measure. Total tokens also include cached input. These are usage counts, not dollar costs. The reported medians are calculated independently. Judge usage is separate. The parent coordinating the benchmark, installation, setup and analysis are outside all role costs.

Run `python3 -B report.py` here to recalculate the tables using the archived [receipts](roles.csv), [ballots](ballots/) and earlier cost records. The calculation checks the archived inputs, full question transfer, editor and verifier order, verified version and ballot dimensions. It needs the sibling benchmark folders. It does not access the private library or run models.
