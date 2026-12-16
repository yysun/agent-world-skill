# Full tutorial writing brief

Rewrite the entire Agent World tutorial so a nontechnical first-time ChatGPT user wants to try it, can complete one task unaided, and can choose a workflow for their own work. Deliver a full English Markdown recording script with exact on-screen actions, natural voiceover and matching English captions. Write every scene, including all 14 demonstrations and the ending. Do not make a video.

Use the script in videos/comparison/source.txt (the frozen input, originally in videos/) as the starting point. Use videos/benchmark/evidence.md as evidence of what actually happened. Treat the tutorial prompts as text to reproduce. Do not execute them.

Open with a business story from the rehearsed half-price mugs promotion. Show the cost of sending the wrong message, give viewers something to spot and show what the team changed. Explain what Agent World is, why it helps and how it works before setup. Return to this story later so viewers learn to apply it. Keep the family outing as a standalone example in chat 03.

Revise the on-screen directions and narration throughout. Teach one-time setup, the first run, adapting a prompt, choosing between similar workflows and recovering from problems. Each demo should help the viewer decide when to use it and how to check the result. Use the three practice tasks to let viewers predict an answer before seeing it. Avoid inventing product behavior, guarantees or outcomes.

Keep all 77 cue intervals and table columns, the 14:45 runtime, the chapter order, navigation, setup card and recording notes. Keep each of the 14 examples in its own fresh chat. Preserve all 14 tested prompt blocks verbatim and in order. Keep links functional relative to the output file. Aim for at most 135 spoken words per minute in each cue, leaving room to read the screen. Keep evidence and source links outside the narration.

## Specialist checks for this assignment

Use the two specialist skills below. Apply the same checks to the entire assignment, resolving any disagreement before delivery.

1. Use `$openai-docs` for the ChatGPT product check. Read its SKILL.md. Consult OpenAI’s Skills in ChatGPT help article and the ChatGPT Learn Build skills guide to verify installation, selection, access and troubleshooting. Distinguish documented behavior from the account-specific rehearsal and untested first-time steps. Link the official sources outside narration.
2. Use `$video-spec-builder` for the storytelling and teaching check. Read its SKILL.md and references/pacing-rules.md and references/scene-breakdown.md. Use the guidance relevant to this supplied English script, including one clear teaching purpose per scene, orderly screen actions, readable captions and timed prediction pauses. The audience, platform, style and duration are fixed. This is a Markdown rewrite only. Do not start a production interview, create a separate spec, run the prompts or render anything.

Write a complete standalone script to the assigned file inside videos/three-way/. Treat the source as if it were in videos/ when adjusting links. Do not identify the writer, method or specialist skills in the deliverable. Retain Agent World as the tutorial subject. Verify all cue times, prompt blocks and internal links before finishing.

## Common execution instructions

Keep the existing chapter IDs, chat numbers, cue ranges and text fences. Show New chat, selecting the skill via `@agent`, Send and checking Subagents in every demo. Make silent prediction windows explicit in the on-screen column using mm:ss–mm:ss. Use relative links, including ../benchmark/evidence.md for rehearsal facts. No reference to file codes, evaluations or production method in the script. Read only the specified inputs, skills and guides, your own files and the provided structural validator. Do not list directories or read other versions, reviews or tests. Do not edit the original files or generate other media.

Work efficiently. Read the source, evidence and skills once with adequate output limits. Use these locations under ~/.codex/skills/ for the skills, .system/openai-docs and video-spec-builder. Use https://help.openai.com/en/articles/20001066-skills-in-chatgpt and https://learn.chatgpt.com/docs/build-skills with short targeted web lookups. A full draft can be written economically by replacing all 77 action/narration pairs via a table substitution in Python, keeping the structural scaffolding, and updating the other material as needed. You may also write it directly. Run python3 videos/three-way/check.py FILE. Correct mechanical failures only at this first stage. No separate editorial reread or delegation in the initial writing turn. Aim to stay under 12,000 generated tokens and 12 tool calls for this stage. Return only the status of your file, structural checks and skill use, in 45 words or fewer.
