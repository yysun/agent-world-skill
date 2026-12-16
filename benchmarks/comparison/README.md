# Which skill helped a beginner follow the tutorial?

[Current recording script](../../examples/Agent-World-Tutorial-Script.md) · [OpenAI Docs draft](openai-docs.md) · [Agent World draft](agent-world.md) · [Exact prompt](brief.md) · [Original input](source.txt)

**I’d use the OpenAI Docs draft for a first-time viewer if I had to pick one.** Its setup covers more ways to find the skill, and its practice questions ask the viewer to choose a workflow before seeing the answer. **Agent World wrote the stronger opening.** You hear the actual sale and the faulty sign together, so you can spot the error even if you miss the text on screen.

The current script combines the two drafts. It opens with the shop sign, comes back at 10:45 with a half-fixed version for the viewer to catch, and applies the same review rule to a new announcement at 13:00. The family outing stands alone at 04:45.

## Whole-script results

| Check | OpenAI Docs | Agent World |
| --- | ---: | ---: |
| Cues with revised speech and screen directions | 77 of 77 | 77 of 77 |
| Tested prompts preserved exactly and in order | 14 of 14 | 14 of 14 |
| Demos with new chat, skill selection, Send and Subagents | 14 of 14 | 14 of 14 |
| Practice tasks with a prediction pause | 3 | 3 |
| Planned duration | 14:45 | 14:45 |
| Words spoken | 1,645 | 1,573 |
| Average words per minute | 111.5 | 106.6 |
| Cues above 135 words per minute | 0 | 0 |

The 72-word difference gives the Agent World draft a little more space between actions. It does not establish that viewers learned more. Both drafts used the same time slots.

## Scene-by-scene editorial choices

| Time and task | OpenAI Docs | Agent World | Choice for the recording |
| --- | --- | --- | --- |
| 00:00 · Shop sign | Starts with a Friday shopper expecting a discount on a kettle. The viewer has to read the offer. | Says the offer and the incorrect headline aloud, then imagines the Friday customer. | Start with the two lines. Ask what the shop would do at checkout. Keep the customer hypothetical. |
| 01:00 · Install | Includes the workspace’s shared list as well as an individual share. | Explicitly tells someone who installed a shared copy to skip the editor. | Keep both routes and the spoken skip. |
| 02:00 · Invitation | Counts only the invitation and points missing-helper cases to troubleshooting. | Shows the exact first and last words to copy. The spoken line separates requesting a draft from sending an invitation. | Use precise copy boundaries and a visible check for two finished helpers. |
| 03:15 · Adapt a prompt | Checks the new day, time, place and two-sentence limit together. | Explains how to reuse a workflow or just describe the jobs in everyday language. | Keep the final check and the option to use everyday language. |
| 04:00 · Dinner | Asks if you could shop before choosing the menu. | Asks what breaks if the menu changes. | Ask both questions at different points. Follow the rice from menu to list. |
| 04:45 · Day out | Shows why a roof alone leaves the family over budget. | Shows why a cheaper picnic alone leaves them in the rain. | Use the cheaper picnic question, then check the $60 total and indoor seating. |
| 05:30 · Destinations | Tests a new $250 limit. | Explains why exactly two hours qualifies. | Show both reports reaching the final helper and stick to the rehearsed limits. |
| 06:15 · Adoption | Asks what only one helper noticed. | Turns the answer into a concrete call about weekday care. | Distinguish the same question from separate picnic checks. Ask who can visit at midday. |
| 07:00 · Receipt | Checks the reason for choosing one specialist and the two-sentence reply. | Asks viewers to follow the actual directions. | Keep both. Another suitable specialist can succeed. |
| 07:45 · Groceries | Translates the four technical labels and shows that a completed step can still lose an item. | Compares a labeled task with the dinner sequence. | Translate the labels, then verify the items and order. |
| 08:30 · Car | Connects the debate to the adoption exercise. | Asks viewers to compare replies two and three. | Show the difference between independent opinions and a rebuttal. |
| 09:15 · Weekend | Anticipates a duplicate walk. | Connects the two independent planners to the dinner shopper who needed a menu first. | Use that distinction and check for repeats and a finish before three. |
| 10:00 · Restaurant | Shows how to notice an unfinished answer. | Makes the difference between three actual replies and the six-reply limit explicit. | Show both the stopping point and the missing evidence. |
| 10:45 · Sale | Closes the loop with the kettle shopper. | Gives the viewer three questions about item, discount and day. | Add a hypothetical “Half-price mugs” sign that fixes only one error. Then replay the actual approval. |
| 11:30 · Checkout | Asks the viewer to choose between independent opinions and a debate. | Focuses on the third speaker. | Ask for the workflow and the returning speaker before revealing either. |
| 12:15 · Receipt checks | Leaves two blank spaces for risks and explicitly invites a prediction. | Uses the wrong-recipient example right after the silent hold. | Let viewers predict both risks before showing the proposed checks. |
| 13:00 · Export | Explains beta testers and CSV before the exercise. | Follows the same writer and reviewer through the correction. | Define the terms and ask for a decision before revealing the approved wording. |
| 13:45 · Wrap-up | Provides a concrete recovery path and asks what a reader would expect. | Covers more choices and asks what a reader might misunderstand. | Keep the recovery steps and close with a message the viewer actually needs to write. |

## What was held constant

Two fresh Codex sessions received the [same writing brief](brief.md), [same source script](source.txt) and the opening two sections of the [rehearsal record](../Agent-World-Tutorial-Rehearsal.md). The two assignments used identical instructions except for the skill selector, its location and the output filename. Both used the same inherited Codex model. The starting script is preserved as plain text so the two runs can be repeated after the main script changes.

- **OpenAI Docs** used the built-in `openai-docs` skill. Its specialty is checking product behavior against official documentation. Codex did the writing with that guidance.
- **Agent World** used the repository’s [skill](../../skills/agent-world/SKILL.md). The coordinator selected `direct-handoff`. One assistant prepared the writing assignment and a second wrote the script. The coordinator checked the result and refined the export and troubleshooting lines.

These are individual runs with different amounts of work. The comparison covers what each produced on this assignment. It cannot isolate the effect of the skill from the extra assistant work or the variation between runs. There was no viewer panel or measured retention test.

### How I checked the drafts

I compared each cue with the source, inspected the instructions beside the spoken line, checked the three practice activities for a chance to predict before the reveal, and checked whether the closing helps a viewer start a task independently. I counted whitespace-separated words containing a letter or number in each narration cell and divided by its allotted time. Screen directions and prompts are excluded. These rates are estimates. A short cue can still feel rushed if it asks the viewer to do several things.


The [ChatGPT installation guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) covers shared skills, editor setup and workspace access. The [skill selection guide](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills) covers selecting a skill with the at sign. The prior rehearsal started with Agent World installed. This comparison did not repeat those 14 runs or verify a new installation.

**What would settle the choice?** Give each first-time viewer one unlabeled version. Watch whether they select the skill without help, finish the invitation, and catch both errors in the export announcement. Ask where they wanted to pause or skip. Those observations would tell us more about ease and interest than word count alone.
