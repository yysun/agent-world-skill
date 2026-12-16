# Blind review

Which complete tutorial would you give a nontechnical first-time viewer? Choose A, B or TIE on actual usefulness. Weigh correctness, ease of acting without help, engagement and a satisfying business story, clear workflow distinctions, and meaningful practice. Prefer a safe, reproducible lesson. Distinguish a wrong fact from missing advice. A close preference is allowed. Give concrete cue-based evidence from beginning, middle and end and the strongest case for the other script. Do not guess who made either file.

Simulate these six tasks for each script in order. Score 1 if you can carry it out from the material alone and 0 if blocked. Cite the cue and specific reason for any zero. This is a desk walkthrough. Do not run prompts or open links.

1. Find or set up the skill and start the first chat with it.
2. Obtain and check the invitation against the facts and length.
3. Adapt a prompt for a different case and check what must stay fixed.
4. Choose between independent opinions and debate, and between splitting a task and revising a draft.
5. Make predictions in all three exercises before the answers are exposed, then check them.
6. Respond safely if separate helpers cannot be verified or a draft fails its check.

Report concrete factual errors per script with timestamp, claim and contradictory evidence, or an explicit empty list. Use the supplied rehearsal evidence and the examples’ own prompts. Do not count stylistic issues or missing advice as factual errors. The scripted offers and examples are illustrative.

## Previous rehearsal

On December 15, 2026, we used the skill in two ways. First, a team reviewed the script using the local instructions in Codex. Then we selected the installed **agent world** skill in ChatGPT and ran the 14 examples on **6.2 Sol Medium**, each in a fresh chat. We checked the answer against the task and counted roles marked **Done** in the Subagents panel. The chats used an existing installation. We did not test creating the skill from scratch.

## What happened in ChatGPT

All 14 chats returned an answer. The Subagents panels showed 48 completed roles in total. The table counts separate helpers. A helper can reply more than once. Where the reply described a handoff or a reused thread, that detail comes from the chat’s report. The panel alone does not establish message order or simultaneous work.

| Chat | Helpers | What to look for in this take |
| --- | ---: | --- |
| 01 · Invitation | 2 | The organizer and writer finished. The invitation kept Saturday, 3 pm and Oak Park and came in under 20 words. |
| 02 · Dinner | 5 | The team chose chickpea and spinach curry with rice. It checked the shopping list for six servings. |
| 03 · Rainy picnic | 4 | The plan cost $64. A $14 packed lunch brought it to $60. Eating indoors depended on museum rules and seating. |
| 04 · Trips | 3 | Only the lake met both limits at $280 and two hours. |
| 05 · Adoption | 5 | Three perspectives led to a concrete question about reliable weekday care around midday. |
| 06 · Receipt | 2 | The router chose order support. The two-sentence draft gave the correct path through Orders. A different suitable specialist can also work. |
| 07 · Shopping | 4 | All four stage labels appeared. The checked list was milk, bread, apples, in that order. |
| 08 · Family car | 3 | Four replies. The buying advocate returned. The judge highlighted mileage terms and total cost over the same period. |
| 09 · Cabin | 4 | Walking and games on Saturday, reading and a picnic on Sunday. Finished at 2:30 pm. Focus the shot on the schedule and skip unrelated illustration cards. |
| 10 · Restaurant | 3 | The coordinator asked the researcher, who asked the critic. They finished in three replies and proposed timing the order, kitchen and delivery stages. |
| 11 · Sale | 3 | Five turns. The reviewer rejected the first line and approved “Half-price mugs this Saturday!” after revision. The editor kept it unchanged. |
| 12 · Checkout | 3 | Four replies. The judge favored guest checkout and named a reason to reconsider. There was no sales evidence to settle the question. |
| 13 · Receipts | 4 | The final answer combined checks for delivery errors and wrong recipients. These were proposals. No email was sent. |
| 14 · Export | 3 | Five turns. After rejection, the same writer and reviewer returned. The editor returned “Beta testers can export CSV files.” |

## Additional facts for both drafts

The official setup guidance supports Plugins → Skills, checking Installed, installing via the menu for a personal or workspace share, and Add → Create with editor. Access varies. OpenAI documents selecting skills by typing @. In the rehearsal, typing @agent exposed “agent world” under Skills. That spelling and Medium are observations for this account. Starting a fresh chat for every example is a tutorial choice. Separate Done rows showed completed helpers. The answer reported the sequence and reuses. No trial verified a first-time installation.
## Return format

Write only ballot.json in the assigned folder using this JSON shape. Replace the example values and keep the same keys. Lists of errors and barriers hold strings. Each factual error must name the cue, the claim and the evidence. Each barrier needs the task number and cue. Include reasons for both scripts and a counterargument in the comparison. Keep to 230 words total. Save once. Do not change the scripts or look at any other input.

```json
{"vote":"A or B or TIE","A":{"tasks":"six consecutive 1 or 0 digits","errors":[],"barriers":[]},"B":{"tasks":"six consecutive 1 or 0 digits","errors":[],"barriers":[]},"comparison":"Early, middle and late evidence and strongest counterargument."}
```
