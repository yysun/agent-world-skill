# What the extraction test measured

The [skill text](engine.txt) asks specialists to capture a question, its location, the source to consult and a failure condition while the problem is fresh. The [planner](plan.md) passed the instruction to each of the five reviewers. They wrote their first impressions before reading their source notes, as in the previous benchmark. See the [timestamps](reader-order.csv).

The five reports contain 73 marked questions. The [pre-merge assignment](recover.txt) put the coordinator's search for omissions in its own metered native turn. It returned [11 additional questions](recovered.md). The coordinator received no previous answers, verdicts or examples of the missed issue. The [collection script](extract.py) copied each question line to the [handoff](concerns.md) in source order, with section headings. No person selected, edited or supplied questions. The script is benchmark instrumentation. The skill instructs the host to perform the same transfer in chat.

| Reviewer | IDs | Questions |
| --- | --- | ---: |
| [王著刺阿合马](roles/1.md) | A01–A20 | 20 |
| [耶律楚材救汴梁](roles/2.md) | B01–B11 | 11 |
| [哈剌哈孙定宫变](roles/3.md) | C01–C10 | 10 |
| [张养浩赈关中](roles/4.md) | D01–D18 | 18 |
| [郭守敬开通惠河](roles/5.md) | E01–E14 | 14 |
| [Omissions](recovered.md) | R01–R11 | 11 |

## Previously missed issue

The [earlier replay](../yuanshi-concerns/README.md) needed an extra question about who issued the specific banknote a customer used. Two checks address different parts of this problem.

1. **Old report with no markers.** A separate fresh agent read the old fourth report, goal, skill and historical excerpt without the earlier review, scores or checks. In [its output](legacy.md), Z03 asks how vouchers relate to stamped notes. Z04 distinguishes the treasury's stock from how someone obtained a note. Z10 explicitly asks whether the treasury issued this particular customer's note and rejects certainty based on the caption alone.
2. **New production run.** D05 separates the customer's old note from treasury stock. D06 asks both how the two instruments relate and when this person received the means to buy rice. Its failure condition includes unsupported steps in the exchange and the unexplained origin of the note. The specialist explicitly proposed removing the unsupported origin in panel 17. This is an example of two related questions sharing one ID despite the instruction to split them.

ID coverage measures transfer. It cannot prove the model recognized every issue or gave every check a correct answer.

## Scope and timing

The [protocol](protocol.md) uses the last complete [production run](../yuanshi-discovery/README.md) as baseline. Its subsequent corrected review reused the reports and had no comparable end-to-end cost. Both paired answers were judged afresh. Four judges each read the five source sets and two anonymous full reviews, with each ordering used twice. Scores sum five equal 1–5 dimensions per story and multiply by four, then average across stories and judges. These are repeated same-model evaluations of one paired run.

Production counts the native planner, five story owners, coordinator checks, editor, verifier and any repairs. It excludes setup, parent orchestration and judging. The separate [old-report probe](legacy-usage.csv) used 15,561 uncached input plus output tokens in 87.6 seconds. It overlapped planning and briefly occupied one of the three available seats when the first reviewers started. The production wall clock includes any resulting queue delay. Counts do not represent billed cost.

## Reproduction

The [planner assignment](planner.md), [reviewer template](worker.md), [coordinator instructions](recover.txt), [editor assignment](editor.md), [verifier instructions](verifier.md) and [legacy probe](legacy-prompt.md) record the role boundaries. The reviewer template substitutes each story number. The verifier received the actual digest.

From this directory run `python3 -B -m unittest` and `python3 -B report.py`. The checks reconstruct the exact handoff from five reports plus the omissions, require ID coverage, compare frozen hashes, verify the editor finished before the verifier started, check anonymous read order, validate panel counts and regenerate the quality and token tables. The original stories and paintings stay outside this folder. Their [hashes](inputs.sha256) match the last benchmark.
