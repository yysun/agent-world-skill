# Agent World in ChatGPT · A beginner’s guide

**Recording script · English narration and matching English captions · 14:45**

## Follow along

Open [ChatGPT](https://chatgpt.com/) and keep this page beside it. New to Agent World? Start with [the shop’s dilemma](#at-0000) and [set up the skill once](#at-0100). Already installed? Try [the shop sign](#at-0200) for a quick first result, or jump to [the sale announcement](#at-1045) to fix the shop’s message.

Start a **new chat for each of the 15 demonstrations**. The first needs only your goal and facts. The other 14 let you choose how the helpers work. Type `@agent`, choose **agent world** under **Skills**, then open the **Copy** panel below the example. Paste the whole prompt, including any instructions at the end, and click **Send**.

**For the three practice tasks, make your prediction before opening the Copy panel.** Pause as long as you need. Then run the prompt in its own new chat and compare the result with your prediction.

| I want to… | Jump to |
| --- | --- |
| Give a goal and let Agent World plan | [02:00 · Fix the shop sign](#at-0200) |
| Find a specialist | [02:48 · Write an invitation](#at-0248), or [07:00 · Choose the right helper](#at-0700) |
| Make a plan | [04:00 · Plan dinner](#at-0400), or [09:15 · Build a weekend itinerary](#at-0915) |
| Check a plan or compare choices | [04:45 · Review a trip](#at-0445), or [05:30 · Compare destinations](#at-0530) |
| Hear different opinions | [06:15 · Ask about a pet](#at-0615), or [08:30 · Hear a debate](#at-0830) |
| Track progress or fix a draft | [07:45 · Clean a list](#at-0745), or [10:45 · Review an announcement](#at-1045) |
| Let the helpers decide what to investigate | [10:00 · Explore restaurant complaints](#at-1000) |
| Try it myself | [03:37 · Adapt a prompt](#at-0337), [11:30 · Checkout](#at-1130), [12:15 · Email receipts](#at-1215), [13:00 · Export announcement](#at-1300), or [13:45 · Get unstuck](#at-1345) |

<a id="at-0000"></a>

## 00:00 · What is Agent World?

| Time | On screen | English narration |
| --- | --- | --- |
| 00:00–00:12 | Fill the shop window with the draft “Everything is half price!” Set **Offer · Only mugs are half price this Saturday.** beside it. No hints. Hold only these two lines, silent and captionless, **00:09–00:12**. | “Everything is half price!” Only mugs are half price this Saturday. Spot two mistakes in your sign. |
| 00:12–00:23 | Reveal **Friday** over a plate at the register. Point from its full price to **Everything** on the sign. | On Friday a customer brings you a plate. Do you disappoint them or take half off? |
| 00:23–00:36 | Replay chat 11 under **Deliberate test**. Match the rejection to **mugs** and **Saturday** on the offer. Hold the writer’s revision. | We planted that bad line. The reviewer rejected it. The sign promises a discount on everything and leaves out Saturday. Here’s the rewrite. |
| 00:36–00:48 | Zoom out to **agent world** selected in chat 11. Follow the draft to the reviewer’s decision in the reply. | Agent World is a skill, a set of instructions you can save in ChatGPT. It gives AI helpers separate jobs. |
| 00:48–01:00 | Track the corrected words through review to the editor’s copy. End on **Try the review · 10:45**. | The way work moves between helpers is called a workflow. They can pass a draft back and forth in one chat. |

<a id="at-0100"></a>

## 01:00 · Set up Agent World once

**Check access first.** Look for **Plugins → Skills** in the workspace you’ll use. If you can’t find Skills or neither setup route is available, check [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) or ask your workspace administrator.

The [rehearsal](../Agent-World-Tutorial-Rehearsal.md) used an existing installation. The first-time setup steps below follow OpenAI’s guide and still need a walkthrough on a new account.

| Time | On screen | English narration |
| --- | --- | --- |
| 01:00–01:10 | Label **Setup guide · Already installed for rehearsal**. Open **Plugins → Skills** where available. Point to **Installed** and **Already there? Jump to 02:00**. | Our fourteen practice runs used an existing installation. Open Plugins, then Skills. Already installed? Skip to the shop sign. |
| 01:10–01:21 | On a guide card, locate a trusted shared entry in a personal or workspace list. Show **… → Install** if offered, then **Check at 01:48**. | Someone shared Agent World with you? If you trust the source, choose Install from its menu. Skip the editor. |
| 01:21–01:34 | On the editor route, show **Add → Create with editor** where offered. Match the setup card’s name and description to their fields. | No shared copy? Choose Add, then Create with editor. Copy the name, including the hyphen, and the description from the card. |
| 01:34–01:48 | Follow **Agent-World.txt** to the full text, using **Raw** on GitHub. Show **Pause to review**. Illustrate pasting all text into instructions and the available save and install steps. | Open the instructions link. Take time to read the file. If you trust it, paste everything into Instructions. Save and follow any installation prompts. |
| 01:48–02:00 | Show the installed example under **Skills → Installed**. Hold the **Skills in ChatGPT** help link beside **Missing access?** | Check Installed for Agent World. If Skills or setup options are missing, check the guide or ask your workspace administrator. |

### Setup card

- **Name** — `agent-world`
- **Description** — Coordinate AI assistants in ChatGPT to write, review, compare options and revise work when I ask for Agent World.
- **Instructions** — Copy the full contents of [Agent-World.txt](../../examples/Agent-World.txt), beginning with `# Agent World`. If the file opens on GitHub, use **Raw** to see just the text.

Keep this card for setup. The examples below each need only the selected skill and one prompt. OpenAI’s [Build skills guide](https://learn.chatgpt.com/docs/build-skills) describes selecting a skill with `@`. Here, typing `@agent` narrows the choices. Pick the result for the skill you installed. The name may appear as **agent world**.

<a id="at-0200"></a>

## 02:00 · Starter · Let Agent World choose

**Start here if you just want a result.** Give the goal and the facts. Agent World can choose a workflow, assign helpers and decide what to check. You decide whether the result is ready.

| Time | On screen | English narration |
| --- | --- | --- |
| 02:00–02:12 | Label **Starter · Unrehearsed example**. Click **New chat**, type `@agent` in the message box, then choose **agent world** under **Skills**. Hold the selection. | Let’s fix the sign. Click New chat. Type the at sign followed by agent. Under Skills, choose Agent World. |
| 02:12–02:24 | Expand **Copy the goal-only prompt**. Copy and paste the whole block beside the skill. Linger on **Draft only** before clicking **Send**. | Give it the old sign, the real offer and one limit. Draft only. Click Send to ask for the rewrite. |
| 02:24–02:37 | Check the actual reply for a reported plan. Open **Subagents** if available. Show only visible completions or a help card marked **Separate helpers unverified**. | The planner chooses an approach, helpers and checks. Read any plan shown. If Subagents is available, check for completed helpers. |
| 02:37–02:48 | Even without a visible plan or panel, compare any returned draft with **Target example · Half-price mugs this Saturday!** Highlight any mismatch. Confirm draft only. If stopped, hold on the stop and skip grading. | Check your draft. Only mugs? Fifty percent off? This Saturday? Keep it unpublished. You decide whether the words work. |

<details>
<summary>Copy the goal-only prompt</summary>

```text
Rewrite ‘Everything is half price!’ for our shop window. Only mugs are 50% off this Saturday. Draft only.
```

</details>

**Check your result.** A line such as “Half-price mugs this Saturday!” passes. Other wording works too. Reject anything that includes plates, changes the discount or leaves out the day. This new example still needs a ChatGPT rehearsal.

<a id="at-0248"></a>

## 02:48 · Chat 01 · Write a birthday invitation

**Choose a workflow when the steps matter.** From here on, you can borrow a prompt to control who does what. Here an organizer gives the facts to a writer.

| Time | On screen | English narration |
| --- | --- | --- |
| 02:48–03:01 | Start **New chat**, type `@agent` and pick **agent world** under **Skills**. Add **01 · direct-handoff** above **Organizer → Writer**. | Want to choose the steps yourself? Let’s give the party details to an organizer and have a writer turn them into an invitation. |
| 03:01–03:15 | Open **Copy the invitation prompt**. Copy and paste both paragraphs. Point to **Don’t send it** and the stop instruction. Click **Send**. | Copy both paragraphs. The last one asks for separate helpers. Send gives ChatGPT your request. The invitation stays here as a draft. |
| 03:15–03:26 | Open **Subagents**. Find the organizer and writer marked **Done**. Cut to their reported handoff in the reply. If stopped or unconfirmed, show the stop or **Separate helpers unverified** and cut to **Help · 13:45** instead of claiming success. | Names alone can’t prove two helpers worked. If it stops or you can’t confirm both completions, leave the task unfinished. |
| 03:26–03:37 | Hold the invitation under **Saturday · 3 pm · Oak Park**. Match each fact, then show the measured word count against **19 maximum**. | Would your guests arrive at Oak Park on Saturday at three in the afternoon? Count the words. Twenty is one too many. |

<details>
<summary>Copy the invitation prompt</summary>

```text
Write a friendly birthday invitation for Saturday at 3 pm in Oak Park.
Have an organizer give the details to a writer. Show who did what,
then give me the invitation in fewer than 20 words. Don’t send it.

Use direct-handoff with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0337"></a>

### 03:37 · Adapt the invitation

| Time | On screen | English narration |
| --- | --- | --- |
| 03:37–03:48 | On an **Unsent practice card**, swap the birthday request for the supplied picnic paragraph. Enlarge **neighbors**, **Sunday at noon** and **two-sentence invitation**. | Your turn. Invite the neighbors to a Sunday picnic at noon. Keep Oak Park. Ask for two sentences. |
| 03:48–04:00 | Keep the card unsent. Show **Don’t send it** and the unchanged direct-handoff paragraph. Hold **No birthday · Sunday noon · Oak Park · Two sentences**. | Keep the handoff and both safeguards. If you try this later, check for leftover birthday details and count the sentences. |

**Your turn.** Change the first paragraph to fit your task. Keep the last paragraph if you want the same steps. For a different workflow, borrow the last paragraph from the closest example.

> I want to [goal]. Ask [helpers] to work together. Have them [steps in order]. Give me [result].

**Picnic example for the practice card** — Copy both paragraphs together.

> Invite my neighbors to a picnic on Sunday at noon in Oak Park. Have an organizer pass the details to a writer. Show who did what, then give me a two-sentence invitation. Don’t send it.
>
> Use direct-handoff with a separate native subagent for each role. Stop if unavailable.

Check that the invitation says **Sunday at noon in Oak Park**, uses **two sentences**, and leaves out the old birthday details.

<a id="at-0400"></a>

## 04:00 · Chat 02 · Plan a dinner party

**Use this when each step depends on the previous one.** The shopping list depends on the menu.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:00–04:10 | Pin **02 · sequential-pipeline** over **Dinner for six**. Click **New chat**, type `@agent`, then choose **agent world** under **Skills**. | What goes on the shopping list? That depends on the menu. Put these jobs in order. |
| 04:10–04:21 | Copy and paste both dinner paragraphs. Box **two guests** and **one vegetarian main dish for everyone** before clicking **Send**. | Two vegetarians are coming. Let’s choose one main dish everyone can eat. How many servings should the shopper plan for? |
| 04:21–04:33 | Check five **Done** entries in **Subagents**. In the answer, follow the six guests to the curry menu, shopping list and review. | Six. Our planner picked chickpea and spinach curry with rice. The reviewer checked the shopper’s quantities against six servings. |
| 04:33–04:45 | Frame the editor’s menu and list together. Connect **chickpea** in the dish to the quantity on the list. Hold **Serves six**. | Find the chickpeas. Does the amount look right for six? Switch dishes and you’ll need to check the new list again. |

<details>
<summary>Copy the dinner prompt</summary>

```text
Plan dinner for six. Two guests are vegetarian.
Have one helper list our needs, a planner choose one vegetarian main dish
for everyone, and a shopper list ingredients and quantities.
Ask a reviewer to check the list against the dish and serving count.
Have an editor give me the menu and checked list. Show the steps in order.

Use sequential-pipeline with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0445"></a>

## 04:45 · Chat 03 · Check a family day out

**Use this when you want different helpers to check different risks.** Each reviewer gets a separate question.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:45–04:55 | Show **03 · multi-agent-fan-out** beside **$60 limit · Rain all day**. Choose **New chat**, type `@agent` and click **agent world** under **Skills**. | A picnic in the rain sounds miserable. Even with shelter, can we afford it? Split those questions between reviewers. |
| 04:55–05:06 | Copy and paste the complete day trip request. Trace the two assignments to **wait for both**. Click **Send**. | One reviewer checks the budget. Another tackles the weather. Ask the last helper to wait until both reports are in. |
| 05:06–05:18 | Open **Subagents** to confirm four completions. In the findings, show **$36 + $18 + $10 = $64**. Mark **$4 over** and **Shelter unconfirmed**. | Museum tickets, lunch and travel total sixty-four dollars. That’s four over budget, and we haven’t confirmed a dry lunch spot. |
| 05:18–05:30 | Swap **$18** for **$14 packed lunch** on a calculation card. Hold **$60** next to the reply’s food and seating conditions. | Packing lunch for fourteen dollars brings us to sixty. Will the museum let us eat inside? Are there seats? |

<details>
<summary>Copy the day-out prompt</summary>

```text
Check our family day out. Our limit is $60. The museum costs $36,
a picnic costs $18 and travel costs $10. Rain is forecast all day.
Have a lead ask one reviewer to check the money and another to check
the weather plan independently. Have a final helper wait for both.
Show both findings, the original total and how far it is over budget.
Suggest one fix with a sheltered lunch spot and a revised total.
Label any assumptions.

Use multi-agent-fan-out with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0530"></a>

## 05:30 · Chat 04 · Compare three holiday destinations

**Use this when you want a recommendation you can check against the original facts.**

| Time | On screen | English narration |
| --- | --- | --- |
| 05:30–05:40 | Pin **04 · fan-in-collector** and **$300 maximum · 2 hours maximum**. Start **New chat**, type `@agent`, then select **agent world** under **Skills**. | The cheapest trip could take too long. Ask to see the facts behind the recommendation. |
| 05:40–05:51 | Copy and paste both trip paragraphs. Point from **original table** and **comparison** to the final helper. Click **Send**. | Have one helper collect prices and times. Another compares them. Give the final helper both so the choice is easy to check. |
| 05:51–06:03 | Open **Subagents**. Verify three completed roles. Bring up the answer’s table and mark **Coast · 3 hours**, then **City · $320** against the limits. | Check the rejected trips first. The coast takes an extra hour. The city breaks our budget by twenty dollars. |
| 06:03–06:15 | Frame **Lake · $280 · 2 hours**. On a copy labeled **What if?**, lower the budget to **$250**. Keep the time limit visible. | Only the lake fits. Drop the budget to two hundred and fifty dollars and nothing qualifies. The coast still takes too long. |

<details>
<summary>Copy the trip prompt</summary>

```text
Choose a trip costing at most $300 and taking at most two hours to reach.
Lake costs $280 and takes 2 hours. Coast costs $240 and takes 3 hours.
City costs $320 and takes 1 hour.
Have a researcher make a table, then an analyst compare the options.
Give a final helper both the original table and the comparison.
Show me the table and explain the choice in one sentence.

Use fan-in-collector with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0615"></a>

## 06:15 · Chat 05 · Ask three helpers the same question

**Use this when you want different perspectives on one question.** Everyone gets the same wording.

| Time | On screen | English narration |
| --- | --- | --- |
| 06:15–06:25 | Show **05 · broadcast** with **Adopt a dog?** Choose **New chat**, type `@agent` and select **agent world** under **Skills**. | We’re away eight hours every weekday. Before adopting a dog, how could we spot something we’ve overlooked? |
| 06:25–06:36 | Copy and paste the entire dog adoption prompt. Hold the shared question above **Researcher · Critic · Planner**, then click **Send**. | This time we don’t choose the risks in advance. Give three helpers the same question and ask each to answer independently. |
| 06:36–06:48 | Check five completions in **Subagents**, including the host and final helper. Frame three short excerpts side by side from the reply. | Read across the three views. Look for something only one helper mentioned. Then look for a concern that comes up twice. |
| 06:48–07:00 | Isolate the midday recommendation. Hold a blank weekday calendar under **Who can visit at noon?** | We’d start by finding someone reliable for midday visits. Even if all three agree, we still need a name for every weekday. |

<details>
<summary>Copy the adoption prompt</summary>

```text
Have a host send this exact question separately to a researcher,
a critic and a planner.
“We’re away from home for eight hours on weekdays.
What should we check before adopting a dog?”
Ask each to answer independently. Have a final helper wait for all three,
then show their views side by side and give us one thing to check first.

Use broadcast with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0700"></a>

## 07:00 · Chat 06 · Choose one specialist

**Use this when you know the problem and need someone to choose a specialist.**

| Time | On screen | English narration |
| --- | --- | --- |
| 07:00–07:10 | Label **06 · intent-router**. Click **New chat**, type `@agent` and select **agent world** under **Skills**. Overlay “Where is my receipt?” | We knew a writer should finish the invitation. For this customer question, let’s have a helper pick one specialist. |
| 07:10–07:21 | Copy and paste both receipt paragraphs. Frame **The download works** and **exactly one specialist**. Click **Send**. | What do we know? The download works. That clue should help rule out software repair. |
| 07:21–07:33 | Open **Subagents**, confirm two completions and return to the reason given for picking order support. Frame the specialist’s draft. | Our first helper chose order support. A help writer could also make sense. Does the choice fit someone who needs directions? |
| 07:33–07:45 | Number the draft’s two sentences. Underline **Orders**, the order selection and **Download receipt** in sequence. Hold **Unsent**. | Follow those two sentences. Would you know to open Orders, pick your order and choose Download receipt? Leave the reply unsent. |

<details>
<summary>Copy the customer help prompt</summary>

```text
A customer asks, “Where is my receipt?” The download works.
In our shop, open Orders, select the order and choose Download receipt.
Have one helper choose exactly one specialist from help writing,
software repair or order support. Explain the choice, then have only
that specialist draft a two-sentence reply. Don’t send it.

Use intent-router with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0745"></a>

## 07:45 · Chat 07 · Clean up a shopping list

**Use this when you want to see how far a task has progressed.**

| Time | On screen | English narration |
| --- | --- | --- |
| 07:45–07:55 | Show **07 · fsm-state-token** above the original grocery entries with spaces intact. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. | Suppose you take over a shopping list halfway through. Ask for stage labels so you can see where work stopped. |
| 07:55–08:06 | Copy and paste the whole grocery request. Enlarge the four state labels together, then point to both milk entries. Click **Send**. | Here each entry names an item. Seeing milk twice doesn’t mean two cartons. Keep the first mention. |
| 08:06–08:18 | Verify four **Done** entries in **Subagents**. Match **INTAKE → PLAN** to input and instructions, then **EXECUTE → REVIEW** to the cleaned list and check. | Look under each label. Can you find the starting list, the plan, the cleanup and evidence that someone checked it? |
| 08:18–08:30 | Dim the blank and second occurrences in the input. Connect the remaining entries to **milk, bread, apples** in the answer. | Milk, bread, apples. Lowercase, no repeats, same order. If apples come first, someone sorted the list and lost the original order. |

<details>
<summary>Copy the grocery prompt</summary>

```text
Clean this shopping list. Each entry names an item, not a quantity.
“ Milk ”, “BREAD”, “milk”, “ ”, “Apples”, “bread”.
Use four helpers in order. Label their steps [STATE=INTAKE], [STATE=PLAN],
[STATE=EXECUTE] and [STATE=REVIEW]. Remove extra spaces, blanks and repeats.
Use lowercase and keep the first appearance of each item.
Show the four steps and the checked list.

Use fsm-state-token with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0830"></a>

## 08:30 · Chat 08 · Hear both sides of a decision

**Use this when you want an objection and a chance to answer it.**

| Time | On screen | English narration |
| --- | --- | --- |
| 08:30–08:40 | Introduce **08 · debate-ping-pong-loop** and **High mileage · Buy or lease?** Click **New chat**, type `@agent`, then pick **agent world** under **Skills**. | We drive a lot. Should we buy or lease? A debate lets the first speaker answer a challenge. |
| 08:40–08:51 | Copy and paste all of the family car prompt. Show **Buy → Lease → Buy → Judge** above **No invented terms** and click **Send**. | We have no actual offers. Ask the judge for two things to check when we get them. |
| 08:51–09:03 | Count three completed roles in **Subagents**. Number four replies in the answer. Align the leasing argument with the buying advocate’s response. | Three helpers, four replies. The buying advocate spoke twice. Did that second argument really address the strongest objection? |
| 09:03–09:15 | Lift the judge’s two checks onto a comparison card. Leave the cells under **Mileage terms** and **Total cost for the same period** empty. | Our judge wanted the mileage terms and total cost over the same period. We’ll fill those blanks with real offers. |

<details>
<summary>Copy the car debate prompt</summary>

```text
Help us compare buying and leasing a family car. We drive a lot.
One helper argues for buying, another argues for leasing, then the first
answers the strongest objection. Ask a judge to finish with two things
we should check in real offers. Show all four replies in order.
We have no prices or contract terms. Don’t invent any.

Use debate-ping-pong-loop with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0915"></a>

## 09:15 · Chat 09 · Put a weekend plan together

**Use this when different helpers can make different parts of one finished result.**

| Time | On screen | English narration |
| --- | --- | --- |
| 09:15–09:25 | Split a calendar into **Saturday** and **Sunday** under **09 · orchestrator-worker**. Choose **New chat**, type `@agent`, then select **agent world** under **Skills**. | At the lake cabin, each day needs its own plan. Divide the weekend between two planners. |
| 09:25–09:36 | Copy and paste both weekend paragraphs. Point to the four options and **two activities per day**. Click **Send**. | Both planners can choose from the same four activities. What happens if they both choose the walking trail? |
| 09:36–09:48 | Open **Subagents** and check four completed roles. Cut straight to the combined schedule, excluding illustration cards. Mark both Saturday activities. | Ask an editor to combine the days and catch repeats. Our Saturday has a walk and board games. |
| 09:48–10:00 | Hold both days together. Mark Sunday’s two activities, then place **3 pm cutoff** beside the reply’s **2:30 pm**. | Sunday brings reading and a picnic. Four different activities, two each day. We finish at two thirty, half an hour early. |

<details>
<summary>Copy the weekend prompt</summary>

```text
Plan a quiet weekend at a lake cabin. We have books, board games,
a marked walking trail and a picnic area. Choose two activities per day.
Have a coordinator assign Saturday and Sunday to separate planners.
Have an editor combine both plans into one schedule with no repeated
activities. Finish by 3 pm Sunday. Use only the options I listed.

Use orchestrator-worker with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-1000"></a>

## 10:00 · Chat 10 · Investigate restaurant complaints

**Use this when the next question depends on the last answer.**

| Time | On screen | English narration |
| --- | --- | --- |
| 10:00–10:10 | Pin **10 · free-mention** and **Slow service · 6 reviews / Cold food · 3**. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. | Could slow service explain the cold food? We have customer complaints, but no timing records. |
| 10:10–10:21 | Copy and paste the full restaurant prompt. Frame **choose who to ask next**, then **within six replies**. Click **Send**. | When each answer changes the next question, let helpers choose whom to ask. Set a limit of six replies. |
| 10:21–10:33 | Check three completions under **Subagents**. In the answer trace **Coordinator → Researcher → Critic**, showing actual names only where recorded. | Our coordinator asked the researcher, who turned to the critic. Follow the questions in the reply. Where could the delay be? |
| 10:33–10:45 | Hold **3 replies used · 6 allowed**. Frame the proposed check and point to **Order**, **Kitchen**, then **Delivery**. | They stopped after three replies. Their suggestion was to time ordering, kitchen work and delivery separately. Complaints alone can’t locate the delay. |

<details>
<summary>Copy the restaurant prompt</summary>

```text
Our restaurant’s ratings fell. Six reviews mention slow service and
three mention cold food. We have no timing records.
Start with a coordinator. Let the coordinator, researcher and critic
choose who to ask next. To pass a question along, put one teammate’s
actual name on a line by itself, like @critic, then ask one question.
Show who asked whom. Finish within six replies with one thing to check and why.

Use free-mention with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-1045"></a>

## 10:45 · Chat 11 · Fix a misleading announcement

**Use this when a draft needs approval before anyone can use it.**

| Time | On screen | English narration |
| --- | --- | --- |
| 10:45–10:55 | Bring back “Everything is half price!” under **11 · custom-dag · Deliberate test**. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. | Remember that plate on Friday? This time we’ll force a bad first draft to test our review process. |
| 10:55–11:06 | Copy and paste both sale paragraphs. Spotlight the required opening, **on every draft** and **Don’t publish anything**. Click **Send**. | Have the same writer fix each mistake. Require the same reviewer’s approval on the latest draft before the editor takes over. |
| 11:06–11:18 | Open **Subagents** and verify three completions. Show the five reported turns. Trace rejection to the returning writer, then the reviewer’s decision. Check for literal **APPROVE** on the latest draft. If absent, mark **Approval rule unmet** and withhold signoff. | Three helpers took five turns. The reviewer rejected the first sign. Follow the rewrite back to the reviewer. Which line got approval? |
| 11:18–11:30 | Only after verifying approval, stack the approved line and editor’s copy below the offer. Match “Half-price mugs this Saturday!” through the exclamation mark. Hold **Unpublished**. | “Half-price mugs this Saturday!” The editor kept every word. Check the offer yourself. If anyone adds plates, ask for another review. |

<details>
<summary>Copy the sale prompt</summary>

```text
Our only offer is half-price mugs on Saturday.
Have the writer start with “Everything is half price!”
Ask the reviewer to check the item, discount and day on every draft.
Send mistakes back to the same writer, then have the same reviewer recheck.
Only after the reviewer says APPROVE on the latest draft may the editor
return it unchanged. Show each decision and the final line. Don’t publish anything.

Use custom-dag with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-1130"></a>

## 11:30 · Chat 12 · Practice deciding whether shoppers need accounts

**Try it first.** One speaker wants accounts. The other argues for guest checkout. Who should speak third, and why?

| Time | On screen | English narration |
| --- | --- | --- |
| 11:30–11:40 | Keep Copy closed. Show **12 · Require accounts or allow guest checkout?** Click **New chat**, type `@agent`, then pick **agent world** under **Skills**. Hold selection, then place the question card over all text and panels before opening Copy. | Should shoppers need an account? Our first speaker says yes. The second wants guest checkout. |
| 11:40–11:51 | Keep the card up. Crop to controls only, two seconds each. Open Copy and copy all of practice prompt 1, show the paste shortcut, then click **Send**. Show only **Accounts first · Guest checkout second · Who speaks third?** during the silent, captionless hold **11:46–11:51**. | Who gets the third turn? What should they answer? |
| 11:51–12:03 | At 11:51 reveal **debate-ping-pong-loop** and **Let the first answer the objection**. Verify three completions in **Subagents**. Pair turns two and three of four. | Did you bring the account advocate back? Compare their reply with the objection. A good answer tackles the worry about requiring accounts. |
| 12:03–12:15 | Frame the judge’s choice and the reason to reconsider. Set **Sales figures unknown** beside the recommendation. | Our judge preferred guest checkout. Look for a fact that could reverse that choice. We have no sales data to settle it. |

<details>
<summary>Copy practice prompt 1</summary>

```text
Should our shop require an account before checkout? We have no sales data.
Ask one helper to argue for accounts and another to defend guest checkout.
Let the first answer the objection. Have a judge recommend an option
and name one fact that could change the decision. Show all four replies.

Use debate-ping-pong-loop with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-1215"></a>

## 12:15 · Chat 13 · Practice checking email receipts

**Try it first.** Every receipt arrived. What could still go wrong? Think of two ways a customer might be affected.

| Time | On screen | English narration |
| --- | --- | --- |
| 12:15–12:25 | Keep Copy closed. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. Hold selection, then cover all text and panels with **13 · Every receipt arrived** before opening Copy. | Imagine our shop emails a receipt after each purchase. Every message arrives. Can we call that a success? |
| 12:25–12:36 | Keep the card up. Crop to controls only, two seconds each. Open Copy and copy all of practice prompt 2, show the paste shortcut, then click **Send**. Hold only **Every receipt arrived · What could still go wrong?** and two blanks, silent and captionless, **12:31–12:36**. | Think of two ways a customer could still have trouble. |
| 12:36–12:48 | At 12:36 reveal **multi-agent-fan-out** and both assignments. Open **Subagents** and count four completions. Frame the combined result’s two checks under **Delivery** and **Privacy**. | Compare your ideas with the two checks here. Even a receipt that arrives on time could land in someone else’s inbox. |
| 12:48–13:00 | Mark delivery errors and wrong recipients in the recommendation. Hold **Proposed checks · No email sent**. | Does the recommendation cover both delivery errors and privacy? These checks are proposals. Nobody sent an email. |

<details>
<summary>Copy practice prompt 2</summary>

```text
We want to email a receipt after checkout. Don’t send any email.
Have a lead ask two reviewers separately what could go wrong.
One checks delivery and the other checks customer privacy.
Have a final helper wait for both reports and recommend what to do next.
Give me one proposed check for each concern.

Use multi-agent-fan-out with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-1300"></a>

## 13:00 · Chat 14 · Practice checking a revised announcement

**Try it first.** Compare these two lines before opening the prompt. What would you ask the writer to change?

- **Draft** — “All customers can export now.”
- **Confirmed fact** — “Beta testers can export CSV files.”

| Time | On screen | English narration |
| --- | --- | --- |
| 13:00–13:10 | Keep Copy closed. Start **New chat**, type `@agent` and select **agent world** under **Skills**. Hold selection, then cover all text and panels with card 14 before opening Copy. Give the draft and confirmed fact equal weight. | Here’s our shop’s next announcement. Compare what it promises with the one fact we can confirm. |
| 13:10–13:21 | Keep the card up. Crop to controls only, two seconds each. Open Copy and copy all of practice prompt 3, show the paste shortcut, then click **Send**. Hold only the two unmarked lines and **What needs fixing?** in silence without captions **13:16–13:21**. | Like the shop sign, this needs two fixes. Which ones? |
| 13:21–13:33 | At 13:21 reveal **custom-dag** and its two checks. Verify three completions under **Subagents**. In the five reported turns, trace rejection and the same writer’s revision. Show reasons only if recorded. | Did you limit access to beta testers, people trying an early version? Did you name the file type they can download? |
| 13:33–13:45 | Check for the returning reviewer’s literal **APPROVE** on the revision. If absent, mark **Approval unverified**. Compare the editor’s line with the revision. Underline **Beta testers** and **CSV**. Hold **Unpublished**. | “Beta testers can export CSV files.” Did the reviewer approve those exact words? If you can’t verify that, keep it on hold. |

<details>
<summary>Copy practice prompt 3</summary>

```text
The writer must start with “All customers can export now.”
The only confirmed fact is that beta testers can export CSV files.
Have the reviewer check who can export and what file type they get.
If either detail is wrong or missing, ask the same writer to revise,
then have the same reviewer check again. Show the decisions and drafts.
Only after the reviewer says APPROVE on the latest draft may the editor
return it unchanged. Don’t publish it.

Use custom-dag with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-1345"></a>

## 13:45 · Choose a workflow and get unstuck

| Time | On screen | English narration |
| --- | --- | --- |
| 13:45–13:57 | Pair **01 · Known writer** with **06 · Pick a specialist**. Switch to **02 · One step needs another** and **09 · Separate parts**. | Know who should finish? Try the invitation. Need help choosing? Try the receipt question. Follow dinner for dependent steps, the weekend for separate parts. |
| 13:57–14:08 | Show **03 · Different risks** beside **05 · Same question**. Replace with **08 · Challenge an argument** beside **11 · Check every revision**. | Split risks like the rainy picnic. Ask one shared question like the dog adopters. Use debate for objections or review for edits. |
| 14:08–14:20 | Hide account details. Show workspace selection and **Plugins → Skills → Installed**. In a blank chat type `@agent`. Keep **Setup help · 01:00** in view. | Missing the skill? Check you’re in the account and workspace where you installed it. Look under Installed, then search again in chat. |
| 14:20–14:33 | Hold any stop message. Show a recovery card with **New chat → `@agent` → agent world under Skills → Paste full prompt → Send**. Return to **Subagents** or mark **Separate helpers unverified**. | Read any stop message. Retry in a new chat with the skill and full prompt. Still can’t confirm every required helper? Leave it unfinished. |
| 14:33–14:45 | Hold the corrected mug sign beside the invitation. On an unsent copy of the birthday prompt, replace Saturday with Sunday. End on **Sunday · 3 pm · Oak Park · Under 20 words**. | A day matters to shoppers and birthday guests. Try moving the party to Sunday. Can you keep the time, place and word limit? |

---

## Recording notes

- **One example per chat.** Record chat 11 once and preview that footage in the opening. The Friday shopper is hypothetical. For the starter and each of the 14 numbered demonstrations, click **New chat**, type `@agent`, select **agent world** under **Skills**, expand the prompt panel, copy the entire text block including its final paragraph, paste it beside the selection and click **Send**. Keep the picnic rewrite on an unsent copy of chat 01. Use no customer details.
- **Guide the eye.** Cut to each new task with its chat number. Inside each cue, show the listed actions in order. Give each click a moment to register. Enlarge the cursor and the phrase it points to. For numbered chats, show the workflow name from the last paragraph in a small secondary label. Delay it until the reveal for chats 12–14. Keep the full prompt available below the chapter.
- **Voice and captions.** Use the English narration column for both tracks. Caption each spoken phrase as it begins, in one or two short lines clear of the active control. Keep interface labels intact. Say CSV letter by letter and display “CSV.” Leave short gaps for reading after the clicks and hold the final result.
- **Protect the prediction time.** For chats 12–14, put the card in place before expanding the Copy panel. Mask the full prompt, pasted text, workflow name, Subagents panel and reply through the last frame of the pause. Leave the Send button visible for the click. During each five-second hold, show only the question and the facts needed to answer it. Stop speech, clear captions and delay all highlights until the next cue. Reveal at **11:51**, **12:36** and **13:21** respectively. Mark any shortened processing time **Wait shortened**.
- **Setup and access.** Use the [ChatGPT Help Center](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for installation routes and the [ChatGPT Learn guide](https://learn.chatgpt.com/docs/build-skills) for selection. Show setup as a guide until verified on a first-time account. Follow the actual labels and prompts available. Never imply that every account has the same access, model or panel.
- **Check the real run.** In the [December 15, 2026 rehearsal](../Agent-World-Tutorial-Rehearsal.md), 14 fresh chats with the installed skill on **6.2 Sol Medium** produced 14 answers and 48 helpers marked **Done**. Only the 14 numbered chats were rehearsed. The starter is an illustrative target. Record it in its own new chat, confirm the plan and checks, and match narration to the actual take. Use **Subagents** to check separate completions. Use the answer to follow reported turns, handoffs and returning roles. The panel alone cannot establish order or simultaneous work.
- **Match the take.** Show actual results and adjust narration and captions together if a dish, recommendation, label, count or quotation differs. Keep the original facts as the checks. Show any stop or missing helper accurately. If the panel is absent, use a clearly labeled help card and leave separate participation unconfirmed. An AI reviewer can only compare a draft with the facts it has. The viewer decides whether to use the answer.
- **References.** [Agent World workflow definitions](../../skills/agent-world/SKILL.md) · [Full-script benchmark and review notes](../three-way/README.md)
