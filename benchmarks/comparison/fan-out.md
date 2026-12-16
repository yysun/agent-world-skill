# Agent World in ChatGPT · A beginner’s guide

**Recording script · English narration and matching English captions · 14 minutes 45 seconds**

## Follow along

Open [ChatGPT](https://chatgpt.com/) and keep this page beside it. For the sale review, jump to [chat 11 at 10:45](#at-1045). If you already have Agent World, skip to [the first example at 02:00](#at-0200). Otherwise, open the [instructions to copy during setup](../../examples/Agent-World.txt) in another tab.

Start a **new chat for every example**, including each practice task. Type `@agent`, choose **agent world** under **Skills**, then paste the example’s entire prompt and click **Send**. Pause whenever you need time to try it. You can start with any example.

| I want to… | Jump to |
| --- | --- |
| Find a specialist | [02:00 · Write an invitation](#at-0200), or [07:00 · Choose the right helper](#at-0700) |
| Make a plan | [04:00 · Plan dinner](#at-0400), or [09:15 · Build a weekend itinerary](#at-0915) |
| Check a plan or compare choices | [04:45 · Review a trip](#at-0445), or [05:30 · Compare destinations](#at-0530) |
| Hear different opinions | [06:15 · Ask about a pet](#at-0615), or [08:30 · Hear a debate](#at-0830) |
| Track progress or fix a draft | [07:45 · Clean a list](#at-0745), or [10:45 · Review an announcement](#at-1045) |
| Let the helpers decide what to investigate | [10:00 · Explore restaurant complaints](#at-1000) |
| Try it myself | [03:15 · Write a prompt](#at-0315), [11:30 · Practice](#at-1130), or [13:45 · Get unstuck](#at-1345) |

<a id="at-0000"></a>

## 00:00 · What is Agent World?

| Time | On screen | English narration |
| --- | --- | --- |
| 00:00–00:12 | Show a kettle at the till. Put **Draft ad** “Everything is half price!” beside **Actual offer** “Saturday • mugs only” and **50% off**. Hold both still for three silent seconds. | A shopper brings a kettle to the till and expects half off. Here’s the ad. What did we promise? |
| 00:12–00:23 | Circle “Everything.” Keep both cards. Add **Example · $40 kettle → $20 at half price → $20 less revenue**. | Only mugs qualify. Honor that ad on a forty-dollar kettle and the shop takes in twenty dollars less. |
| 00:23–00:36 | Preview chat 11. Frame the selected **agent world** skill, the offer and the draft together. Point to the request for a review. | Before that ad goes out, let’s get a second pair of eyes. Agent World is a ChatGPT skill that gives AI helpers separate jobs. |
| 00:36–00:48 | In the answer, trace the writer’s line to the reviewer’s rejection and back to the writer. Keep the offer pinned above them. | I give them the facts once. A reviewer spots the mistake, the writer tries again, and the reviewer checks the new line. |
| 00:48–01:00 | Show the approved line **Half-price mugs this Saturday!** beside the original. Point to “mugs” and “Saturday.” Add **Try this at 10:45**. | “Half-price mugs this Saturday!” Now the shopper knows exactly what’s on sale and when. At ten forty-five, we’ll check the approval together. |

<a id="at-0100"></a>

## 01:00 · Set up Agent World once

| Time | On screen | English narration |
| --- | --- | --- |
| 01:00–01:10 | In ChatGPT on the web, click **Plugins → Skills → Installed**. Show **Already installed → 02:00**. Keep the access guide link visible. | Open Plugins, then Skills. Check Installed first. If Agent World is there, skip to the invitation at two minutes. |
| 01:10–01:21 | Click **Shared with me**. On Agent World, open **… → Install** if available. Show **Installed from here → 01:48** and **No copy → keep watching**. | Next, look under Shared with me. Found it? Open the three dots, choose Install, then jump to one minute forty-eight. |
| 01:21–01:34 | For a new copy, click **Add → Create with editor**. Show the setup card beside the editor. Copy **agent-world** into **Name**, then the full description into **Description**. | If you need your own copy, choose Add, then Create with editor. Copy the name, including the hyphen, and the description from the card below. |
| 01:34–01:48 | Click the card’s **Agent-World.txt** link. On GitHub, choose **Raw**. Show the first line, select all and copy. Return to the editor. Paste into **Instructions**, save and follow any install prompt. | Open the instructions file. On GitHub, click Raw. Read the file, select all and copy. Back in the editor, paste into Instructions, save and follow any installation prompt. |
| 01:48–02:00 | Return to **Skills → Installed**. Show **Saved as `agent-world` → choose “agent world” in chat**. Point to the access guide below the card. | Check Installed again. In chat, look for the name with a space. Missing Skills? Check the access guide or ask your workspace administrator. |

### Setup card

- **Name** — `agent-world`
- **Description** — Coordinate AI assistants in ChatGPT to write, review, compare options and revise work when I ask for Agent World.
- **Instructions** — Copy the full contents of [Agent-World.txt](../../examples/Agent-World.txt), beginning with `# Agent World`. If the file opens on GitHub, use **Raw** to see just the text.

The rehearsal used an existing installation. The setup steps still need a first-time walkthrough. Keep this card for setup. The examples below each need only the selected skill and one prompt. See [OpenAI’s guide to installing skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for access and installation options.

<a id="at-0200"></a>

## 02:00 · Chat 01 · Write a birthday invitation

**Use this when you know who should finish the task.** One helper gathers the details and a writer turns them into an invitation.

| Time | On screen | English narration |
| --- | --- | --- |
| 02:00–02:12 | Click **New chat**. Point to the model picker. Label **6.2 Sol Medium · used in rehearsal**. Leave the blank message box in view. | Let’s write a birthday invitation. Click New chat. I’m using Medium here. Your model choices may look different. |
| 02:12–02:24 | Click inside the message box. Type `@agent` one character at a time. Find **Skills** in the results. Click **agent world**. Hold on the selection. | Type the at sign, then the word agent, with no space. Under Skills, click Agent World. Leave that selection in place. |
| 02:24–02:37 | Expand **Copy the invitation prompt** below. Select from “Write a friendly” through “Stop if unavailable.” Copy. Click after **agent world** in ChatGPT and paste. Show both ends. | A prompt is your message to ChatGPT. Open the invitation prompt below. Copy through “Stop if unavailable.” Paste after the selected skill. Pause if needed. |
| 02:37–02:48 | Point to the separate roles on the last line, then “Don’t send it.” Click **Send** once. Hold on the submitted task. | That last line asks for separate AI helpers. Click Send to give ChatGPT the task. The invitation stays a draft. |
| 02:48–03:01 | Open **Subagents**. Find the organizer and writer and check **Done** beside both. In the answer, point to the reported handoff. Link to **14:08** for problems. | ChatGPT calls these helpers subagents. Open Subagents and look for Done beside both names. The answer describes what the organizer passed to the writer. |
| 03:01–03:15 | Isolate the invitation from the explanation. Highlight **Saturday**, **3 pm** and **Oak Park**. Count only the invitation’s words. Show **19 words maximum**. | Before sharing, check the invitation yourself. Saturday, three in the afternoon, Oak Park. Count just the invitation. Nineteen words or fewer? Then it fits. |

<details>
<summary>Copy the invitation prompt</summary>

```text
Write a friendly birthday invitation for Saturday at 3 pm in Oak Park.
Have an organizer give the details to a writer. Show who did what,
then give me the invitation in fewer than 20 words. Don’t send it.

Use direct-handoff with a separate native subagent for each role. Stop if unavailable.
```

</details>

<a id="at-0315"></a>

## 03:15 · Write a prompt of your own

| Time | On screen | English narration |
| --- | --- | --- |
| 03:15–03:26 | Copy the invitation prompt onto a writing card outside ChatGPT. Underline the occasion, day, time and location in sentence one. | Make this yours. Suppose you’re inviting neighbors to a picnic. Which facts will they need before they can say yes? |
| 03:26–03:37 | Edit the card to **Neighborhood picnic · Sunday · noon · Oak Park**. Trace **Organizer checks details → Writer uses them**. | Change the occasion, day and time. Keep Oak Park. Ask the organizer to check those details before the writer starts. |
| 03:37–03:48 | Replace “fewer than 20 words” with “two sentences” on the card. Keep “Don’t send it.” Show a check box for each sentence. | What would you like back? Let’s ask for two sentences. Keep the instruction to leave it as a draft. |
| 03:48–04:00 | Show the fill-in card and completed example below. Indicate the workflow name in the original prompt. Stay on the card without submitting another task. | A workflow is how the helpers work together. Our examples name one on the last line. In your own prompt, you can describe the steps. |

**Your turn.** Fill in the four blanks with your own details.

> I want to [goal]. Ask [helpers] to work together. Have them [steps in order]. Give me [result].

**Example** — “I want to invite my neighbors to a picnic on Sunday at noon in Oak Park. Ask an organizer to check the details, then have a writer turn them into a two-sentence invitation. Don’t send it.”

<a id="at-0400"></a>

## 04:00 · Chat 02 · Plan a dinner party

**Use this when each step depends on the previous one.** The shopping list depends on the menu.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:00–04:10 | Click **New chat**. Type `@agent` and select **agent world** under **Skills**. Show six plates. Mark two **Vegetarian**. | Six people are coming to dinner. Two are vegetarian. Can we cook one main dish for everyone? |
| 04:10–04:21 | Paste the full dinner prompt. Underline “one vegetarian main dish” and “quantities.” Click **Send**. | Start with the menu. If the planner changes the dish, the shopper needs a different list. That tells us which job comes first. |
| 04:21–04:33 | Open **Subagents**. Check five roles. Beside the answer, trace **Needs → Dish → Shopping list → Review → Menu and list**. | Use a sequence when each step needs the last result. Here the planner picked chickpea and spinach curry with rice. |
| 04:33–04:45 | Point from chickpeas in the menu to their quantity on the list. Find the reviewer’s serving count and scan the other ingredients. | Find the chickpeas on the list. Did the reviewer check quantities for all six diners? Would both vegetarian guests eat every ingredient? |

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

**Use this when you want different people to check different risks.** Each reviewer gets a separate question.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:45–04:55 | Click **New chat**. Type `@agent` and select **agent world**. Show **Family outing · $60 limit** over **Museum $36 · Picnic $18 · Travel $10 · Rain all day**. | Now plan a family day out. With sixty dollars and rain all day, what could spoil our picnic? |
| 04:55–05:06 | Paste the full day-out prompt. Point to “money” and “weather plan” separately, then “wait for both.” Click **Send**. | These are separate checks. One helper adds up costs. Another considers the weather. Ask for both findings before choosing a fix. |
| 05:06–05:18 | Open **Subagents**. Check four roles. Locate both findings in the answer. Show **$36 + $18 + $10 = $64** next to the forecast. | We’re four dollars over budget. There’s a second problem, too. A cheaper picnic still leaves us eating outside in the rain. |
| 05:18–05:30 | Change the lunch to **$14 packed lunch**. Show **$36 + $14 + $10 = $60**. Underline the conditions for eating inside. | A fourteen-dollar packed lunch brings us to sixty. Before counting on the museum, check whether it allows outside food and has indoor seating. |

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
| 05:30–05:40 | Click **New chat**. Type `@agent` and select **agent world**. Pin **$300 maximum · Two hours maximum** above the lake, coast and city options. | Which trip meets both limits? I want to see the numbers behind the recommendation so I can check it myself. |
| 05:40–05:51 | Paste the full trip prompt. Highlight “both the original table and the comparison.” Click **Send**. | Give the last helper both the researcher’s table and the analyst’s explanation of what those numbers mean. |
| 05:51–06:03 | Open **Subagents**. Check three roles. Show the comparison beside the original figures. Mark **Coast · 3 hours** and **City · $320**. | Follow the explanation back to the table. The coast is cheapest, but takes three hours. The city is close, but costs twenty dollars too much. |
| 06:03–06:15 | Highlight **Lake · $280 · 2 hours**. Change the budget only on a side card to **$250**. Briefly hold before crossing out the lake. | The lake qualifies at two hundred eighty dollars and exactly two hours. Drop the budget to two hundred fifty and none of these trips fits. |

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

## 06:15 · Chat 05 · Ask three people the same question

**Use this when you want different perspectives on one question.** Everyone gets the same wording.

| Time | On screen | English narration |
| --- | --- | --- |
| 06:15–06:25 | Click **New chat**. Type `@agent` and select **agent world**. Show the family’s single question about adopting a dog. | We’re away eight hours every weekday. Before adopting a dog, I’d like three different perspectives on that one concern. |
| 06:25–06:36 | Paste the full adoption prompt. Frame the quoted question once above **Researcher · Critic · Planner**. Click **Send**. | For the outing, each reviewer got a different job. Here the host gives all three helpers exactly the same question. |
| 06:36–06:48 | Open **Subagents**. Check five roles. Return to the answer and line up the three views under the question. Mark the most practical concern. | Read across the three answers. What might we have overlooked? Our team wanted to know who could reliably care for the dog around midday. |
| 06:48–07:00 | Hold on **Who can come by at lunchtime every weekday?** Place Monday through Friday beneath the question with empty spaces for names. | Turn that concern into a check. Can you put someone’s name against every weekday and confirm they’ll actually be there? |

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

## 07:00 · Chat 06 · Find the right person to help

**Use this when you know the problem and need someone to choose a specialist.**

| Time | On screen | English narration |
| --- | --- | --- |
| 07:00–07:10 | Click **New chat**. Type `@agent` and select **agent world**. Show the customer’s question, “Where is my receipt?” | For the invitation, we knew we needed a writer. This customer needs help, but who should answer? |
| 07:10–07:21 | Paste the full customer help prompt. Underline “The download works.” Point to the three choices and click **Send**. | Give the first helper a clue. The download works. Ask it to choose just one specialist and explain why. |
| 07:21–07:33 | Open **Subagents**. Check two roles. Point to the choice in the answer and the specialist who drafted the reply. | Ours picked order support because the customer needs directions. A help writer could work too. Does the explanation fit the problem? |
| 07:33–07:45 | Compare the draft with **Orders → Select the order → Download receipt**. Count two sentences. Keep the message in ChatGPT. | Follow the draft as a customer would. Open Orders, select the order, then choose Download receipt. Are all three steps there in two sentences? |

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

**Use this when you need the answer to show which steps the team completed.**

| Time | On screen | English narration |
| --- | --- | --- |
| 07:45–07:55 | Click **New chat**. Type `@agent` and select **agent world**. Show the raw grocery entries with the blank and repeated items intact. | Dinner needed steps in order. With this messy shopping list, I also want to see where the team stopped. |
| 07:55–08:06 | Paste the full grocery prompt. Underline each of the four bracketed labels. Click **Send**. | Ask for a label at every stage. First the original entries, then the plan, the cleanup and the review. |
| 08:06–08:18 | Open **Subagents**. Check four roles. In the answer, point to **INTAKE**, **PLAN**, **EXECUTE** and **REVIEW** in order. Stop on the last label. | Look for all four labels in the answer. If you only see the plan, you still need the cleaned list and the check. |
| 08:18–08:30 | Show the original beside **milk, bread, apples**. Link each lowercase item to its first appearance. Cross out the blank and repeats on the overlay. | Milk, bread, apples. Each appears once, in its original order. We can drop repeats because the shopper told us they don’t mean extra quantities. |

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
| 08:30–08:40 | Click **New chat**. Type `@agent` and select **agent world**. Put **Buy** and **Lease** beside **We drive a lot**. | Should we buy or lease a family car? We drive a lot. What’s the strongest objection to buying? |
| 08:40–08:51 | Paste the full car debate prompt. Trace **Buy → Lease → Buy responds → Judge**. Click **Send**. | Choose a debate when you want someone to answer an objection. Give the buying side another turn after the leasing argument. |
| 08:51–09:03 | Open **Subagents**. Check three roles. Number the four replies in the answer. Connect the strongest objection in reply two to the response in reply three. | Three helpers, four replies. The buying advocate came back. Did that reply tackle the objection, or just repeat the case for buying? |
| 09:03–09:15 | Frame the judge’s two checks. Show blank columns for real offers beside **Mileage terms** and **Total cost over the same period**. | We have no quotes yet. Look up the mileage terms and compare the total cost of each offer over the same period. |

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

**Use this when different people can make different parts of one finished result.**

| Time | On screen | English narration |
| --- | --- | --- |
| 09:15–09:25 | Click **New chat**. Type `@agent` and select **agent world**. Show two empty columns for Saturday and Sunday at a lake cabin. | Here’s a different reason to divide the work. We need two parts of one weekend schedule, one day from each planner. |
| 09:25–09:36 | Paste the full weekend prompt. Highlight the available activities, two slots per day and Sunday’s deadline. Click **Send**. | Give both planners the same list of activities. Ask an editor to put their days together and catch any repeats. |
| 09:36–09:48 | Open **Subagents**. Check four roles. Frame the schedule in the answer, skipping unrelated illustration cards. Follow each day’s two entries. | Read both days together. We got a walk and board games on Saturday, then reading and a picnic on Sunday. |
| 09:48–10:00 | Tick the four activities against the original list. Compare **Sunday · 2:30 pm** with **Deadline · 3 pm**. | Two activities each day, no repeats, all available at the cabin. We finish at two thirty on Sunday, half an hour early. |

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
| 10:00–10:10 | Click **New chat**. Type `@agent` and select **agent world**. Show **6 reviews mention slow service · 3 mention cold food · No timing records**. | A restaurant’s ratings fell. Guests mention slow service and cold food. We don’t know where the delay starts. |
| 10:10–10:21 | Paste the full restaurant prompt. Highlight “choose who to ask next” and “within six replies.” Click **Send**. | If the next question depends on what you learn, let the helpers choose whom to ask. Give them a limit of six replies. |
| 10:21–10:33 | Open **Subagents**. Check three roles. In the answer, follow **Coordinator → Researcher → Critic**. Show the actual name on its own line only if visible. | Follow the questions in the answer. Our coordinator asked the researcher, who turned to the critic. They finished in three replies. |
| 10:33–10:45 | Point to the proposed timing check. Show **Take order → Kitchen → Deliver food** with blank times. Keep the absence of records visible. | Time each stage, from taking the order through cooking and delivery. That gives the manager something to measure before blaming the kitchen. |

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

**Use this when every rewrite needs a fresh check before you share it.**

| Time | On screen | English narration |
| --- | --- | --- |
| 10:45–10:55 | Click **New chat**. Type `@agent` and select **agent world**. Bring back the kettle, “Everything is half price!” and **Saturday • mugs only • 50% off**. | Back at the till, does the kettle qualify? No. Let’s catch the mistake before anyone sees that ad. |
| 10:55–11:06 | Paste the full sale prompt. Mark “item, discount and day” and “on the latest draft.” Click **Send**. | Give the reviewer the actual offer. Every time the writer changes the line, ask the same reviewer to check it again. |
| 11:06–11:18 | Open **Subagents**. Check three roles. Trace turns one through four in the answer. Show the rejection, the writer’s revision and the reviewer’s **APPROVE** on that revision. | The reviewer rejected “Everything.” The same writer tried “Half-price mugs this Saturday!” Find the second review. Which exact words got approved? |
| 11:18–11:30 | Align the approved draft with the editor’s fifth turn. Check each word and the punctuation. Frame **Half-price mugs this Saturday!** beside the offer. Keep it unpublished. | Half price, mugs, Saturday. All three facts match. The editor kept the approved wording exactly. If a word changes, have it checked again. |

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

**Try it first.** Which speaker should get a second chance to speak?

| Time | On screen | English narration |
| --- | --- | --- |
| 11:30–11:40 | Click **New chat**. Type `@agent` and select **agent world**. Show **Require an account?** and **Allow guest checkout?** Add **No sales data**. Keep directions hidden. | Your turn. Our shop is considering mandatory accounts. Someone makes the case for accounts, then someone argues for guest checkout. |
| 11:40–11:51 | Paste the full checkout prompt and click **Send**. Mask speaker instructions and the answer. Show only the two positions and the question. Hold in silence from **11:47**. | Who should speak again to answer the objection? Make your pick. |
| 11:51–12:03 | Reveal the answer now. Open **Subagents**. Check three roles. Highlight replies one and three in the four replies, then point back to the objection in reply two. | The person arguing for accounts returns. A debate lets them respond directly. Where did they answer the case for guest checkout? |
| 12:03–12:15 | Frame the judge’s choice and the fact that could change it. Leave **No sales data** visible. | Our judge favored guest checkout. We have no sales figures. Find the evidence the judge would need to change that recommendation. |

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

**Try it first.** What are two ways this could go wrong?

| Time | On screen | English narration |
| --- | --- | --- |
| 12:15–12:25 | Click **New chat**. Type `@agent` and select **agent world**. Show a plain card with **Purchase complete → Email a receipt**. Omit personal details and risk labels. | Now the shop wants to email receipts after checkout. Picture what happens between a customer paying and someone opening the message. |
| 12:25–12:36 | Paste the full receipt review prompt and click **Send**. Mask assignments, risk labels and the answer. Keep the plain card still. Hold in silence from **12:32**. | What could go wrong? Think of two different ways this could fail. |
| 12:36–12:48 | Reveal both concerns. Open **Subagents**. Check four roles. In the answer, point to the proposed delivery check and the proposed check for a wrong recipient. | A receipt might never arrive. It might also arrive in someone else’s inbox. Give each risk its own reviewer, as we did for the outing. |
| 12:48–13:00 | Follow both reports into the final recommendation. Mark the two checks **Proposed** and add **No email sent**. | Find a proposed check for each problem in the final answer. Nobody sent an email here. The shop still needs to try those checks. |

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

**Try it first.** Can you spot the two things the first draft gets wrong?

| Time | On screen | English narration |
| --- | --- | --- |
| 13:00–13:10 | Click **New chat**. Type `@agent` and select **agent world**. Show two plain lines of equal weight, “All customers can export now.” and “Beta testers can export CSV files.” No highlights. | Last challenge. Compare this announcement with the confirmed fact underneath. Beta testers are people trying an early version. |
| 13:10–13:21 | Paste the full announcement prompt and click **Send**. Mask review instructions and the answer. Keep the two lines unmarked. Hold in silence from **13:17**. | What does the draft get wrong? What does it leave out? |
| 13:21–13:33 | Reveal **All customers → Beta testers** and the missing **CSV**. Open **Subagents**. Check three roles. In the answer follow rejection, revision by the same writer and the same reviewer’s second decision. | It promises access to everyone and omits the file type. As with the mugs, find the reviewer’s approval for the revised line. |
| 13:33–13:45 | Align **APPROVE** and the revised text with the editor’s fifth turn, **Beta testers can export CSV files.** Compare word for word. Leave the announcement unpublished. | “Beta testers can export C S V files.” That matches the facts. Check that the editor returned the very same sentence the reviewer approved. |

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
| 13:45–13:57 | Show choices **Know the writer → 01 · Need a specialist chosen → 06 · Ordered steps → 02 · Labeled progress → 07**. | Know who should finish? Name them. Unsure? Ask a helper to choose. If one step depends on another, spell out the order. |
| 13:57–14:08 | Show **Separate risks → 03 · Same question → 05 · Two sides → 08 · Check every revision → 11**. End on the corrected ad. | Separate risks need separate checks. Want an objection answered? Try a debate. For a public promise, review every revision. |
| 14:08–14:20 | Show the account and workspace names with identifiers masked. Open **Plugins → Skills → Installed**. Point to **agent-world** and the setup link at **01:00**. | Can’t find Agent World? Check your account and workspace, then look under Installed. If it’s missing there, revisit setup. |
| 14:20–14:33 | Use a help card. Show **Read the stop reason → New chat → `@agent` → agent world → paste full prompt → Send → Subagents**. Mark any unconfirmed work **Unverified**. | If it stops, read the reason. Retry in a fresh chat with the skill and full prompt. Without Subagents, leave the helpers’ work unverified. |
| 14:33–14:45 | Return to **Chat 11 · Copy the sale prompt**. Show a practice card with **Saturday • half-price mugs → Friday • half-price notebooks**. Keep **Don’t publish anything** visible. | Try the sale prompt in a new chat. Change the offer to half-price notebooks on Friday. Can you find approval for the exact final line? |

---

## Recording notes

- **One example per chat.** Show **New chat**, type `@agent`, select **agent world** under **Skills**, paste the full prompt and click **Send** for each of the 14 chats. The introduction previews chat 11. The writing exercise edits a copy of the invitation prompt without sending another request.
- **Illustrate the stakes.** The shopper and $40 kettle are hypothetical. Honoring the ad would bring in $20 less than a full-price sale. The rehearsal measured neither a transaction nor a profit impact.
- **Keep the task visible.** Show one action at a time. Enlarge the cursor, the sentence being discussed and the result. Put the workflow name from the last prompt line in a small secondary label. Read only the narration column aloud. Caption the spoken words in English, spelling out interface labels exactly and rendering “C S V” as “CSV.”
- **Give viewers time.** Hold briefly after each click and on each final result. Trim waiting time with a visible “Wait shortened” label. For chats 12–14, keep the prompt body, workflow label, answer and all hints out of the shot until the reveal. Show the paste action and Send with a crop around the skill and controls. Leave four full seconds of silence at the end of each prediction cue. Reveal at 11:51, 12:36 and 13:21 respectively. Keep the full prompt available beside each chapter.
- **Check the real run.** All 14 prompts completed in [separate rehearsal chats](../Agent-World-Tutorial-Rehearsal.md) using the installed skill on 6.2 Sol Medium. Verify the one-time installation paths before recording them. Show Medium as the model used in rehearsal. Avoid promising that switching models will fix a failed run. For each recording, compare the Subagents panel with the work shown in the answer. Check the separate roles marked **Done** in the panel. Use the answer for reported handoffs, turns and returning helpers. The panel alone cannot establish message order, simultaneous work or thread reuse. If a helper is unavailable or a run stops early, show what happened and avoid presenting it as complete.
- **Match the take.** Show actual labels, decisions and outputs. Use fixed facts for checks and allow different recommendations. Update any wording that depends on a specific reply. An AI reviewer compares the result with the facts supplied in the prompt. The viewer still decides whether to use the result.
- **Reference material.** [Agent World workflow definitions](../../skills/agent-world/SKILL.md) · [OpenAI’s skill selection guide](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills)
