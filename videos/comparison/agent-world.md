# Agent World in ChatGPT · A beginner’s guide

**Recording script · English narration and matching English captions · 14 minutes 45 seconds**

## Follow along

Open [ChatGPT](https://chatgpt.com/) and keep this page beside it. If you already have Agent World, skip to [the first example at 02:00](#at-0200). Otherwise, open the [instructions to copy during setup](../../examples/Agent-World.txt) in another tab.

Start a **new chat for every example**, including each practice task. Type `@agent`, choose **agent world** under **Skills**, then paste the example’s entire prompt and click **Send**. For chats 12–14, make your prediction before opening the prompt. Pause whenever you need time. You can start with any example.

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
| 00:00–00:12 | Preview chat 11. Label the two lines **Actual offer** and **Draft**. Show “Half-price mugs on Saturday only” above “Everything is half price!” Leave both unmarked for three seconds. | Your shop sells mugs at half price on Saturday. The sign says, “Everything is half price!” What’s wrong? |
| 00:12–00:23 | Underline **Everything** and point to the missing day. Add a thought bubble labeled **Imagine a shopper** beside a full-price kettle. | Imagine someone bringing a kettle to the till on Friday. You’d have to explain why they owe twice what they expected. |
| 00:23–00:36 | Remove the bubble. Show the reviewer’s rejection from chat 11, then replace the draft with the revision. Highlight **mugs** and **this Saturday**. | The discount was right. The reviewer caught two mistakes. Only mugs qualify, and the day was missing. The writer tried again. “Half-price mugs this Saturday!” |
| 00:36–00:48 | Pull back to the ChatGPT message with **agent world** selected. Find the writer, reviewer and editor in the prompt. | I used Agent World, a skill you can save in ChatGPT. It lets you give several AI helpers different jobs in one chat. |
| 00:48–01:00 | Trace the revised line to the reviewer’s **APPROVE**, then to the editor’s identical copy. Hold the offer above it. Add **Try it at 10:45**. | I told the reviewer what to check. The writer fixed the line and the reviewer checked again. I didn’t have to pass drafts around. |

<a id="at-0100"></a>

## 01:00 · Set up Agent World once

| Time | On screen | English narration |
| --- | --- | --- |
| 01:00–01:10 | In ChatGPT on the web, open **Plugins → Skills → Installed**. Display **Already here? Jump to 02:00** beside the list. | That sequence of jobs is a workflow. Open Plugins, then Skills. If Agent World is installed, skip to the invitation. |
| 01:10–01:21 | Switch to **Shared with me**. On a shared Agent World entry, open **… → Install**. Point to **After installing, jump to 01:48**. | Someone shared the skill with you? Find it under Shared with me. Open its menu, choose Install and skip the editor. |
| 01:21–01:34 | For manual setup, open **Add → Create with editor**. Show the setup card below alongside the form. Copy the name and description into the matching fields. | To create it yourself, choose Add, then Create with editor. Copy the name, including the hyphen, and the description from the setup card. |
| 01:34–01:48 | Open **Agent-World.txt** from the card. On GitHub choose **Raw**. Review the text, select all, copy and paste into **Instructions**. Save and follow any installation prompt. | Open the instructions file. If you see Raw, click it to get just the text. Read it, then copy everything into Instructions and save. |
| 01:48–02:00 | Return to **Skills → Installed**. Find Agent World. Point to the access guide just below the setup card. | Look for Agent World under Installed. If you can’t see Skills at all, check the access guide or ask your workspace administrator. |

### Setup card

- **Name** — `agent-world`
- **Description** — Coordinate AI assistants in ChatGPT to write, review, compare options and revise work when I ask for Agent World.
- **Instructions** — Copy the full contents of [Agent-World.txt](../../examples/Agent-World.txt), beginning with `# Agent World`. If the file opens on GitHub, use **Raw** to see just the text.

Keep this card for setup. The examples below each need only the selected skill and one prompt. See [OpenAI’s guide to installing skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for access and installation options.

<a id="at-0200"></a>

## 02:00 · Chat 01 · Write a birthday invitation

**Use this when you know who should finish the task.** One helper gathers the details and a writer turns them into an invitation.

| Time | On screen | English narration |
| --- | --- | --- |
| 02:00–02:12 | Click **New chat**. Open the model picker. Show **6.2 Sol Medium** if available, then return to the empty message box. | Let’s write a birthday invitation. Click New chat. I’m using the Medium model we tried with these examples. Your menu may differ. |
| 02:12–02:24 | Click the message box and type `@agent`. Pause on **Skills**, select **agent world** and zoom in on the selected name. | Type the at sign and the word agent together. Under Skills, select Agent World. Here it shows up as two words. |
| 02:24–02:37 | Expand **Copy the invitation prompt** below. Select from “Write a friendly” through “Stop if unavailable.” Copy, paste beside the skill and pause. | A prompt is your message to ChatGPT. Open the invitation prompt below. Copy the whole thing, including the last line, and paste it here. |
| 02:37–02:48 | Underline “separate native subagent” and “Don’t send it.” Click **Send** once. Keep the submitted prompt in view. | That last line asks for separate helpers, called subagents. Click Send to ask for a draft. We’ll decide whether to share it. |
| 02:48–03:01 | Open **Subagents**. Locate the organizer and writer. Point to **Done** beside each completed role, then show the account of their work in the answer. | Look under Subagents for two jobs marked Done. Then read the answer. What details did the organizer give the writer? |
| 03:01–03:15 | Hold the invitation under the first sentence of the prompt. Match **Saturday**, **3 pm**, **Oak Park** and count its words. Display **19 words or fewer**. | Would a guest know to meet you in Oak Park on Saturday at three? Count the words, too. Twenty is one too many. |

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
| 03:15–03:26 | In a copy of the invitation on a writing card, replace **birthday** with **neighbors’ picnic**. Keep ChatGPT on the completed answer. | Now make this yours. Say you’re inviting neighbors to a picnic. Start with what you want them to know. |
| 03:26–03:37 | On the card, replace **Saturday at 3 pm** with **Sunday at noon**. Keep Oak Park. Draw **organizer → writer** below the facts. | Change the day and time. Keep the organizer first so the writer gets the new details before drafting. |
| 03:37–03:48 | Replace **fewer than 20 words** with **two sentences**. Underline **Don’t send it** and leave the final workflow line intact. | You can change the test, too. Ask for two sentences. Keep the instruction to leave the draft with you. |
| 03:48–04:00 | Show the four blanks below, then the filled example. Point back to the last line of the tested prompt. Leave this exercise unsent. | Starting from scratch? Describe the jobs and their order in everyday language. When adapting these examples, keep the last line to reuse the workflow. |

**Your turn.** Fill in the four blanks with your own details.

> I want to [goal]. Ask [helpers] to work together. Have them [steps in order]. Give me [result].

**Example** — “Invite my neighbors to a picnic on Sunday at noon in Oak Park. Ask an organizer to check the details, then have a writer turn them into a two-sentence invitation. Don’t send it.”

<a id="at-0400"></a>

## 04:00 · Chat 02 · Plan a dinner party

**Use this when each step depends on the previous one.** The shopping list depends on the menu.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:00–04:10 | **New chat → `@agent` → agent world**. Show **6 guests · 2 vegetarian** above a blank menu and shopping list. | Six people are coming to dinner. Two are vegetarian. Can we cook one dish for everyone? |
| 04:10–04:21 | Paste the dinner prompt. Underline “one vegetarian main dish for everyone” and “quantities.” Click **Send**. | Tell the planner everyone will share the same dish. The shopper needs that decision before working out how much to buy. |
| 04:21–04:33 | Open **Subagents** and count five completed roles. In the answer, follow **needs → menu → groceries → review → final list**. | We got chickpea and spinach curry with rice. If we changed the menu now, which parts of this answer would need updating? |
| 04:33–04:45 | Point from **rice** in the menu to its quantity on the list. Find the review for six servings. Scan the remaining ingredients. | The list and the serving check would both need another pass. Find the rice. Is there enough for six? Is every ingredient vegetarian? |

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
| 04:45–04:55 | **New chat → `@agent` → agent world**. Show **Museum $36 · Picnic $18 · Travel $10** over **$60 limit · Rain all day**. | A family has sixty dollars for a museum trip and a picnic. The forecast says rain all day. |
| 04:55–05:06 | Paste the day-out prompt. Mark **money** and **weather** separately. Point to “wait for both.” Click **Send**. | One reviewer can check the cost without waiting for the weather report. Ask a second reviewer about lunch in the rain. |
| 05:06–05:18 | Open **Subagents**. Find the two reviewers. Match each finding in the answer to **$36 + $18 + $10 = $64** or **Outdoor lunch in rain**. | We’re four dollars over budget. A cheaper picnic would fix the arithmetic. Where would we eat it in the rain? |
| 05:18–05:30 | Show the combined recommendation with **$36 + $10 + $14 = $60**. Leave **Outside food allowed? Seats available?** unchecked. | A fourteen-dollar packed lunch brings us to sixty. Before counting on the museum, check that it allows outside food and has indoor seats. |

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
| 05:30–05:40 | **New chat → `@agent` → agent world**. Display both trip limits above the three destinations. | Suppose you can spend three hundred dollars and travel two hours. Which of these three trips fits both limits? |
| 05:40–05:51 | Paste the trip prompt. Mark **original table** and **comparison**. Click **Send**. Keep the input numbers visible. | Ask for the figures and the recommendation together. That way you can check even a very convincing explanation. |
| 05:51–06:03 | Open **Subagents**. In the answer, match each table row to the input. Circle **Coast · 3 hours** and **City · $320**. | The coast costs the least, but takes three hours. The city is close enough, but costs twenty dollars too much. |
| 06:03–06:15 | Box **Lake · $280 · 2 hours**. Trace each figure to its limit. Hold on the one-sentence choice. | The lake fits. Two hours is exactly the limit. If the recommendation says otherwise, you know which number to question. |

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
| 06:15–06:25 | **New chat → `@agent` → agent world**. Center the exact quoted adoption question on one card. | We’re away eight hours every weekday. Before adopting a dog, what might we be overlooking? |
| 06:25–06:36 | Paste the adoption prompt. Draw three arrows from the identical question to **researcher**, **critic** and **planner**. Click **Send**. | When you don’t know which risks to ask about, give different helpers the same question. |
| 06:36–06:48 | Open **Subagents**. Find the host, three respondents and final helper. In the side-by-side views, underline one point from each. | Read across all three answers. What did one helper notice that the others missed? Where do their concerns overlap? |
| 06:48–07:00 | Show the priority in the answer. Put **Who can reliably come by at midday every weekday?** underneath as a question for the family. | Our first check was lunchtime care. Can someone reliably come every weekday? That takes a conversation with a real person. |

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
| 07:00–07:10 | **New chat → `@agent` → agent world**. Place **Where is my receipt?** above the three specialist options. | With the invitation, we knew we needed a writer. Here we have a customer question. Who should handle it? |
| 07:10–07:21 | Paste the customer help prompt. Highlight “The download works” and the three steps supplied by the shop. Click **Send**. | Include what you’ve already checked. The receipt downloads just fine. The customer needs to find it. |
| 07:21–07:33 | Open **Subagents**. Locate the two roles. Point to the explanation for choosing order support, then the single specialist’s draft. | Our first helper chose order support. A help writer could work, too. Look for a reason that fits the problem. |
| 07:33–07:45 | Count two sentences in the draft. Trace the instructions against **Orders → Select the order → Download receipt**. Leave the message unsent. | Try following the two sentences. Can you go straight to Orders, pick the right order and choose Download receipt? |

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
| 07:45–07:55 | **New chat → `@agent` → agent world**. Show the six original entries in quotes so the spaces remain visible. | Look at this shopping list. Does milk appear twice because we need two cartons, or did somebody repeat it? |
| 07:55–08:06 | Paste the grocery prompt. Underline “not a quantity.” Box the four bracketed labels as a group. Click **Send**. | Tell the team those are repeats. Ask for a label on each step so you can see where the cleanup got to. |
| 08:06–08:18 | Open **Subagents**. In the response, trace **INTAKE → PLAN → EXECUTE → REVIEW**. Pause on the plan, then reveal the checked list. | Like dinner, this job has an order. Here we also want a record. A plan alone would leave the list untouched. |
| 08:18–08:30 | Line up the first milk, bread and apples entries with **milk, bread, apples**. Cross out only later repeats and the blank. | Read the first appearance of each item. Milk, bread, apples. Check the order before you check the spelling and spaces. |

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
| 08:30–08:40 | **New chat → `@agent` → agent world**. Place **Buy** beside **Lease**, with **We drive a lot** above both. | Should a family that drives a lot buy or lease? This time I want the two sides to challenge each other. |
| 08:40–08:51 | Paste the car prompt. Point to “answers the strongest objection” and “Don’t invent any.” Click **Send**. | Independent opinions are useful for spotting concerns. To test an argument, let the first speaker hear the objection and respond. |
| 08:51–09:03 | Open **Subagents**. Count three completed roles. Number the replies in the answer **1 Buy · 2 Lease · 3 Buy · 4 Judge**. | Three helpers gave four replies. Read the second and third together. Did the buying advocate actually answer the case for leasing? |
| 09:03–09:15 | Highlight the judge’s two checks. Put blank fields for mileage terms and total cost over the same period beside each option. | We need real offers. Check the mileage terms and compare the total cost over the same period. Leave unknown prices blank. |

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
| 09:15–09:25 | **New chat → `@agent` → agent world**. Show blank Saturday and Sunday columns and the four available activities. | At a lake cabin, we have four things to do and two days to fill. How would you split the work? |
| 09:25–09:36 | Paste the weekend prompt. Mark Saturday and Sunday separately, then frame the shared list of allowed activities. Click **Send**. | The dinner shopper needed a menu first. Here each planner can take a whole day, using the same four choices. |
| 09:36–09:48 | Open **Subagents**. Find the two planners and editor. Crop to the combined schedule, skipping unrelated image cards. Point to each activity once. | Our editor put walking and games on Saturday, reading and a picnic on Sunday. Count two activities each day. |
| 09:48–10:00 | Match each activity to one item on the original list. Circle **Sunday · 2:30 pm** beside **Deadline · 3 pm**. | Check across the two columns for repeats. Then check the last activity. We finished half an hour before the deadline. |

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
| 10:00–10:10 | **New chat → `@agent` → agent world**. Show **6 reviews mention slow service · 3 mention cold food · No timing records**. | Guests mention slow service and cold food. Is dinner sitting in the kitchen? We don’t have any timings yet. |
| 10:10–10:21 | Paste the restaurant prompt. Underline “choose who to ask next” and “within six replies.” Click **Send**. | When you don’t know the next question yet, let the helpers choose whom to ask. Give them a stopping point. |
| 10:21–10:33 | Open **Subagents**. In the answer, follow the reported questions from coordinator to researcher to critic. Point to a standalone name only if shown. | Our coordinator asked the researcher, who turned to the critic. They finished in three replies. Six was the limit. |
| 10:33–10:45 | Put the suggestion beside **Time the order · kitchen · delivery**. Mark it **Proposed check**. Keep the missing records visible. | Time each stage from taking the order to serving the meal. That could locate a delay. The reviews alone can’t tell us where. |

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

**Use this when a change could undo a correction.** Have the reviewer check the latest draft before you decide whether to share it.

| Time | On screen | English narration |
| --- | --- | --- |
| 10:45–10:55 | **New chat → `@agent` → agent world**. Bring back the opening offer and “Everything is half price!” Mark **Item · Discount · Day**. | Back to our shop. How do we keep a bad sale announcement from slipping through after an edit? |
| 10:55–11:06 | Paste the sale prompt. Underline “on every draft,” “latest draft” and “unchanged.” Click **Send**. | Give the reviewer three checks. Which item? How much off? Which day? Require a fresh decision whenever the writer changes a word. |
| 11:06–11:18 | Open **Subagents**. Count three roles. Trace five turns in the answer. Number **draft → rejection → revision → APPROVE → editor**. | The reviewer rejected “Everything is half price!” The writer tried again. Find the approval after the rewrite. That’s the decision that counts. |
| 11:18–11:30 | Align the approved revision and editor’s copy. Highlight identical wording and punctuation. Check **mugs**, **half-price** and **this Saturday** against the offer. | “Half-price mugs this Saturday!” The editor copied it exactly. Check it yourself against the offer before you put it in the window. |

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

**Try it first.** One speaker favors accounts. A second favors guest checkout. Who should the judge hear from next?

| Time | On screen | English narration |
| --- | --- | --- |
| 11:30–11:40 | **New chat → `@agent` → agent world**. Keep prompt 1 closed. Show **1 Require accounts · 2 Allow guest checkout · 3 ? · 4 Judge**. | The first speaker wants accounts. The second defends guest checkout. Who should speak third to test the first argument? |
| 11:40–11:51 | Hold **Pause and predict** in silence for three seconds. Then open prompt 1, paste it and click **Send**. | The first speaker gets another turn. Now run the checkout prompt and look for their reply. |
| 11:51–12:03 | Open **Subagents**. Match the three helpers to the four replies in the answer. Compare the objection with the next reply. | Read the objection aloud. Now read the answer to it. Could the first speaker have said exactly that without hearing the objection? |
| 12:03–12:15 | Show the judge’s choice and the stated reason to reconsider. Keep **No sales data** in view. | Our judge favored guest checkout. Yours might disagree. Without sales figures, look for a fact that could change the decision. |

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

**Try it first.** Would a receipt that always arrives still worry you?

| Time | On screen | English narration |
| --- | --- | --- |
| 12:15–12:25 | **New chat → `@agent` → agent world**. Keep prompt 2 closed. Show a blank sample receipt above **Every email arrived. What could still go wrong?** | Your shop emails a receipt after each purchase. Every message arrives. Can you think of a reason to worry? |
| 12:25–12:36 | Hold the question silently for three seconds. Then expand prompt 2, paste it, point to “Don’t send any email” and click **Send**. | A receipt could reach the wrong person. Try the second prompt. We’re asking for checks only. |
| 12:36–12:48 | Open **Subagents**. Find the two reviewers. Place their proposed checks under **Delivery** and **Customer privacy**. | Which check would catch delivery errors? Which would catch a receipt going to the wrong customer? Find one of each. |
| 12:48–13:00 | Trace both proposals into the last helper’s recommendation. Show **Proposed checks · No email sent** and leave both boxes empty. | If the final answer covers only delivery, it missed half the job. Both checks still need to be tried. |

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

**Try it first.** We’ve confirmed CSV export for beta testers. The draft says “All customers can export now.” What needs fixing?

| Time | On screen | English narration |
| --- | --- | --- |
| 13:00–13:10 | **New chat → `@agent` → agent world**. Keep prompt 3 closed. Show two plain lines in equal type. **Confirmed** CSV export for beta testers. **Draft** “All customers can export now.” | Remember the mugs? Compare this announcement with the confirmed fact. What does the draft get wrong? What does it leave out? |
| 13:10–13:21 | Hold both lines unmarked for three silent seconds. Then expand prompt 3, paste it and click **Send**. | We know beta testers have access. The draft overpromises and leaves out the file type. |
| 13:21–13:33 | Open **Subagents**. Locate three roles. Number the five turns in the answer, tracing the same writer and reviewer through the rewrite and second decision. | Find the rejection. Did the same writer fix both problems? Did the same reviewer check that version before the editor took over? |
| 13:33–13:45 | Align the revision, **APPROVE** and editor’s line. Highlight **Beta testers** and **CSV files** on both copies. | “Beta testers can export C S V files.” That’s the exact line our editor returned. Compare every word with the approved draft. |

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
| 13:45–13:57 | Show **Know who? → Invitation** and **Need someone to choose? → Receipt**. Then show dinner’s chain of steps beside the two receipt checks. | Know who should finish? Name them. Unsure? Ask for a specialist. Does one job need another’s result? Put them in order. Split independent checks. |
| 13:57–14:08 | Show **Opinions → Adoption · Objections → Checkout · Approval after edits → Sale**. Hold on the sale’s three checks. | Want different views? Ask everyone the same question. Want a challenge? Try a debate. For a public promise, review every revision. |
| 14:08–14:20 | Show the account and workspace selector, obscuring personal details. Check **Plugins → Skills → Installed**. Return to a new chat and type `@agent`. | Can’t find Agent World? Check you’re in the account and workspace where you installed it. Look under Installed, then type the at sign and agent. |
| 14:20–14:33 | Show a troubleshooting card for a missing role or early stop. Point to **New chat → Medium if available → `@agent` → agent world → full prompt** and **Subagents**. | If a helper stops, check why. Try Medium in a fresh chat. Without the Subagents panel, you can’t verify who finished. |
| 14:33–14:45 | Return to the sale beside the invitation. Replace the three sale checks with **Day · Time · Place**. Hold **Choose one task · Change the facts · Check the result**. | Pick one message you need to write today. What could someone misunderstand? Put those facts in the prompt, then check them in the result. |

---

## Recording notes

- **One example per chat.** Record 14 fresh chats. Each time, click **New chat**, type `@agent`, select **agent world** under **Skills**, paste the complete corresponding block and click **Send**. Record chat 11 once and preview that footage at 00:00. The writing card at 03:15 stays off the message box.
- **Picture and captions.** Enlarge the cursor and frame one action at a time. Keep the relevant facts beside the result. Once the prompt appears, show its workflow name in a small secondary label. Read only the English narration column. Use it verbatim for English captions, splitting at natural pauses. Display spoken “C S V” as “CSV.” Keep captions clear of the controls and quoted text.
- **Timing.** Hold on clicks and final results. Mark any cut through waiting time **Wait shortened**. Keep each complete prompt available below its chapter. In practice, keep the blocks closed, the workflow label hidden and the answer off screen through the silent prediction hold. In chat 14 show the two source lines without emphasis. Reveal highlights and instructions only after the pause.
- **Evidence.** On December 15, 2026, the [rehearsal](../Agent-World-Tutorial-Rehearsal.md) used the installed skill on **6.2 Sol Medium**. Fourteen fresh chats returned answers. The Subagents panels showed 48 roles marked **Done** in total. The answers reported handoffs, turn order and returning helpers. The panels confirm separate roles but cannot establish order or simultaneous work. Creating and installing the skill from scratch still needs a first-time walkthrough. Check those screens before recording setup.
- **Match the take.** Compare the panel with each answer. Show any unavailable helper or early stop and where it occurred. If you retry, label the retry. Use the actual wording, output and role names from the take. Adjust narration and captions together if a recommendation differs. Keep the kettle example hypothetical. Check any proposed action yourself before using it.
- **Reference material.** [Agent World workflow definitions](../../skills/agent-world/SKILL.md) · [OpenAI’s skill selection guide](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills)
