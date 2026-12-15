# Agent World in ChatGPT · A beginner’s guide

**Recording script · English narration and matching English captions · 14:45**

## Follow along

Open the [ChatGPT](https://chatgpt.com/) desktop app and keep this page beside it. If you already have Agent World, skip to [the first example at 02:00](#at-0200). Otherwise, open the [instructions to copy during setup](../../examples/Agent-World.txt) in another tab.

**Check access first.** OpenAI lists eligible Business, Enterprise, Healthcare and Edu users, subject to availability and workspace settings. Its [Build skills guide](https://learn.chatgpt.com/docs/build-skills) lists desktop support for standalone ChatGPT skills. Skills bundled with plugins can also be available on web and mobile. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for workspace access.

Start a **new chat for every example**, including each practice task. Type `@agent`, choose **agent world** under **Skills**, then paste the example’s entire prompt and click **Send**. Pause whenever you need time to try it. You can start with any example. During practice, make your prediction before expanding the prompt.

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
| 00:00–00:12 | Open on two cards, **Draft · Everything is half price!** and **Offer · Half-price mugs on Saturday.** Keep both unmarked. Hold in silence from 00:10 to 00:12. | You run a shop. Would you send this message? What would a shopper expect to get for half price? |
| 00:12–00:23 | Circle **Everything**. Point to **Saturday** on the offer and the empty space after the draft. Overlay **A kettle on Friday?** | “Everything” includes kettles. The draft leaves out the day. On Friday you could disappoint a shopper or give an unplanned discount. |
| 00:23–00:36 | Cut to **Chat 11 · Preview**. Zoom from the selected **agent world** skill to the offer in the request, then highlight the writer and reviewer. | Agent World is a skill, a set of instructions you save in ChatGPT. It lets you give several AI helpers jobs in one chat. |
| 00:36–00:48 | Trace the reply’s five turns. Pause on the rejection. Follow the same writer back to the same reviewer, then the editor. | A workflow says who does what and when. Here the reviewer sent the line back and checked the rewrite before the editor saw it. |
| 00:48–01:00 | Reveal the editor’s **Half-price mugs this Saturday!** beneath the offer. Underline the matching discount, item and day. Show **Draft only**. | “Half-price mugs this Saturday!” I got the checked line without copying drafts between chats. I still compare it with the offer myself. |

<a id="at-0100"></a>

## 01:00 · Set up Agent World once

**First-time setup guide.** The rehearsal used an existing installation. Creating Agent World from this file is still untested. If you see **Skills** directly in the desktop sidebar, open it there. The steps below show the plugin directory where available.

| Time | On screen | English narration |
| --- | --- | --- |
| 01:00–01:10 | Open ChatGPT. In the directory choose **Plugins → Skills → Installed**. Point to **Agent World installed? Jump to 02:00**. | Open Plugins and choose Skills. Look under Installed. Already have Agent World? Skip ahead to the invitation. |
| 01:10–01:21 | Check **Shared with me**, then **Shared by [workspace name]**. If listed, open **… → Install** beside Agent World. Show **Next · 01:48**. | Someone may have shared it with you or your whole workspace. If you find it, choose Install and skip the editor. |
| 01:21–01:34 | Otherwise select **Add → Create with editor**. Label **First-time setup guide**. Copy the card’s name into the name field, then its description into the description field. | If you’re setting it up yourself, choose Add, then Create with editor. Copy the name and description below into the matching fields. |
| 01:34–01:48 | Open **Agent-World.txt**. Choose **Raw** on GitHub. Pause on **# Agent World**. Copy all file text into the instructions field. Follow the editor’s save and installation prompts. | Open the linked file. Pause to read it. If you trust the instructions, copy the entire text into the editor. Follow the prompts to save and install. |
| 01:48–02:00 | Return to **Skills → Installed**. Find Agent World. Show **Missing Skills?** with the access guide and a pointer to the account and workspace. | Check that Agent World appears under Installed. If Skills is missing, check your account and workspace. Ask your administrator about access. |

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
| 02:00–02:12 | Click **New chat**. Point to the model name. Label **Our rehearsal · 6.2 Sol Medium**. Move to the empty message box. | Let’s make a birthday invitation you can check in seconds. Start a new chat. The model you see may differ from ours. |
| 02:12–02:24 | Type `@`, then `agent` to get `@agent`. Click **agent world** under **Skills**. Zoom in on the selection. Show **Saved as agent-world** beside it. | Type the at sign, then the word agent. Click Agent World under Skills. Make sure the skill is selected before you paste anything. |
| 02:24–02:37 | Expand **Copy the invitation prompt**. Copy only the entire text block, including its last line. Paste after the selection. Point to **Saturday**, **3 pm**, **Oak Park**. | A prompt is your message to ChatGPT. Open the invitation prompt below. Copy the whole block and paste it beside the skill. Pause here to try. |
| 02:37–02:48 | Underline **separate native subagent** and **Stop if unavailable**. Show **Don’t send it** above the button. Click **Send**. | That last line asks for separate helpers and says to stop if they’re unavailable. Click Send to request the draft. |
| 02:48–03:01 | Open **Subagents** if available. Point to **Done** beside the organizer and writer. Switch to the reply and trace the details passed to the writer. | ChatGPT calls these helpers subagents. Look for Done beside both. Read the reply to see what the organizer gave the writer. |
| 03:01–03:15 | Enlarge just the invitation. Tick **Saturday · 3 pm · Oak Park** against the prompt. Count the words on the actual draft. Hold on **Under 20 ✓** if it passes. | Would a guest know to meet you in Oak Park on Saturday at three in the afternoon? Count the words. We asked for fewer than twenty. |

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
| 03:15–03:26 | Freeze a copy of the invitation prompt outside the message box. Label **Goal + facts** and underline the occasion, day, time and place. | Start with your goal. Here it’s a birthday invitation. Include the day, time and place so nobody has to guess. |
| 03:26–03:37 | Mark **Helpers** above the organizer and writer. Draw an arrow from organizer to writer. Label the arrow **Steps in order**. | Who can help? Our organizer passes the details to a writer. Put those jobs in the order they need to happen. |
| 03:37–03:48 | Mark **Result** beside **fewer than 20 words**. On a separate **Unsent example** card, change birthday to picnic, Saturday to Sunday and 3 pm to noon. | Give yourself a way to check the answer. For a picnic on Sunday at noon, let’s ask for two sentences. |
| 03:48–04:00 | Show the four blanks filled in with the picnic example below. Underline **two sentences**. Keep the original workflow line beneath the example. Leave it unsent. | Read your version back. Did you change the old word limit too? Keep the last line if you want the same teamwork. |

**Your turn.** Fill in the four blanks with your own details.

> I want to [goal]. Ask [helpers] to work together. Have them [steps in order]. Give me [result].

**Unsent example** — “I want to invite my neighbors to a picnic on Sunday at noon in Oak Park. Ask an organizer and a writer to work together. Have the organizer pass the details to the writer. Give me a two-sentence invitation. Don’t send it.”

To try it yourself, copy the invitation block into a fresh chat with Agent World selected. Replace the birthday request with your version. Keep the final line beginning with `Use direct-handoff` for the same workflow.

<a id="at-0400"></a>

## 04:00 · Chat 02 · Plan a dinner party

**Use this when each step depends on the previous one.** The shopping list depends on the menu.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:00–04:10 | **New chat → `@agent` → agent world**. Set out six plates. Mark two **Vegetarian**. Place one empty serving dish in the middle. | We need one dinner for six, including two vegetarians. Can you write the shopping list before choosing the dish? |
| 04:10–04:21 | Paste the full dinner prompt. Underline **one vegetarian main dish for everyone** and **quantities**. Click **Send**. | The shopper needs a menu first. When each job needs the previous answer, give the helpers a fixed order. |
| 04:21–04:33 | Open **Subagents**. Count five completed roles. In the reply, trace needs → menu → shopping list → review → edited plan. Pause on the curry. | Our planner picked chickpea and spinach curry with rice. If the planner switches dishes, which parts would you have to redo? |
| 04:33–04:45 | Put the menu beside the checked list. Connect **chickpeas** and **spinach** to their quantities. Point to the serving count in the review. | You’d need a fresh list and another check. Find the chickpeas and spinach. Are the amounts enough for all six diners? |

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

**Use this when two risks can be checked separately.** Make sure the final recommendation addresses both.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:45–04:55 | **New chat → `@agent` → agent world**. Place **Museum $36 · Picnic $18 · Travel $10** beneath **Family day · $60 limit**. Add **Rain all day**. | Your family has sixty dollars for a museum visit and a picnic. It’s going to rain all day. |
| 04:55–05:06 | Paste the full day-out prompt. Box the money question and weather question separately. Point to **wait for both**. Click **Send**. | Checking prices doesn’t depend on the forecast. Give each risk its own reviewer and ask for both findings. |
| 05:06–05:18 | Open **Subagents**. Count four completed roles. Show the two findings in the answer. Write **$36 + $18 + $10 = $64** and mark the exposed picnic spot. | We’re four dollars over budget. Even if we cut the cost, we still need a dry place to eat. |
| 05:18–05:30 | Replace **Picnic $18** with **Packed lunch $14**. Show **$36 + $14 + $10 = $60**. Underline two assumptions beneath **Museum**. | Pack lunch for fourteen dollars and we’re at sixty. Can we get seats inside the museum? Are we allowed to bring food? |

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
| 05:30–05:40 | **New chat → `@agent` → agent world**. Show Lake, Coast and City under **$300 maximum · 2 hours maximum**. | Which trip fits our budget and travel time? Give the helper making the recommendation the original numbers. |
| 05:40–05:51 | Paste the full trip prompt. Underline **both the original table and the comparison**. Click **Send**. | Ask for a table and a comparison. Give the last helper both so you can check the recommendation against the numbers. |
| 05:51–06:03 | Open **Subagents**. Check three completed roles. Place the comparison beside the table. Mark **Coast · 3 hours** and **City · $320**. | The coast is cheapest, but three hours is too far. The city is close enough, but it costs twenty dollars too much. |
| 06:03–06:15 | Trace the lake row against each limit. Hold **$280 ≤ $300** and **2 hours ≤ 2 hours** beside the recommendation. | Only the lake works. It costs two hundred and eighty dollars. Exactly two hours counts because that’s our maximum. |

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
| 06:15–06:25 | **New chat → `@agent` → agent world**. Put the family’s exact question on screen. Underline **eight hours on weekdays**. | Before adopting a dog, this family wants different perspectives. Everyone gets the same question about their working day. |
| 06:25–06:36 | Paste the full adoption prompt. Trace the quoted question to **researcher**, **critic** and **planner**. Click **Send**. | Remember the picnic? We split money and weather into separate jobs. Here, we want to see what each helper notices independently. |
| 06:36–06:48 | Open **Subagents**. Check five completed roles. Frame the three views side by side in the answer. Point to one concern in each. | Read across the three answers. Which concerns overlap? Which did only one helper catch? Look for something the family can check. |
| 06:48–07:00 | Zoom in on the final question about care. Highlight **midday** on a Monday to Friday calendar. | Who can reliably care for the dog around lunchtime every weekday? Even if the helpers agree, someone has to confirm that arrangement. |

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
| 07:00–07:10 | **New chat → `@agent` → agent world**. Show **Where is my receipt?** above the three possible specialists. | We picked a writer for our invitation. What if we don’t know who should answer a customer? |
| 07:10–07:21 | Paste the full customer help prompt. Highlight **The download works** and **exactly one specialist**. Click **Send**. | Let one helper choose. Tell it what you’ve already checked. The download works, so there’s no sign we need a repair. |
| 07:21–07:33 | Open **Subagents**. Check two completed roles. Match the explanation in the answer to the single specialist credited with the draft. | Our first helper chose order support. A help writer could work too. Does the explanation fit the problem the customer actually has? |
| 07:33–07:45 | Number the draft’s two sentences. Match the steps to **Orders → select the order → Download receipt**. Hold on **Draft only**. | Follow the two sentences as if you were the customer. Would you open Orders, select your order and choose Download receipt? |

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
| 07:45–07:55 | **New chat → `@agent` → agent world**. Show the raw shopping list. Box the blank entry and the two versions of milk. | A helper could explain how to clean this list and stop there. How would you spot the unfinished job? |
| 07:55–08:06 | Paste the full grocery prompt. Underline **four helpers in order**. Sweep along the four bracketed labels. Click **Send**. | Ask for a label at each step. We want to see the original list, the plan, the cleanup and the review. |
| 08:06–08:18 | Open **Subagents**. Check four completed roles. In the reply, follow **[STATE=INTAKE] → [STATE=PLAN] → [STATE=EXECUTE] → [STATE=REVIEW]**. Stop briefly at the plan. | If the last label says Plan, you’re still waiting for the cleanup. Here we can follow all four steps to the checked list. |
| 08:18–08:30 | Place both lists together. Trace the first **Milk**, **BREAD** and **Apples** to **milk, bread, apples**. Fade duplicates and the blank. | Milk, bread, apples. Each appears once, in the original order. Removing repeats works here because nobody used them to mean “buy two.” |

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
| 08:30–08:40 | **New chat → `@agent` → agent world**. Show **Buy or lease?** beside **We drive a lot**. | Our family drives a lot. Should we buy or lease? I’d like to test the case for buying. |
| 08:40–08:51 | Paste the full car prompt. Draw **Buy → Lease → Buy → Judge** beneath the request. Click **Send**. | With the dog question, we collected independent opinions. In a debate, the first speaker hears the objection and gets to answer. |
| 08:51–09:03 | Open **Subagents**. Check three completed roles. Number the four reported replies. Connect the leasing argument to the buying advocate’s response. | Three helpers gave four replies. Read the middle two together. Did the case for buying address the strongest point for leasing? |
| 09:03–09:15 | Hold on the judge’s two checks. Underline **mileage terms** and put both cost comparisons on the same timeline. | We haven’t supplied real offers. Check the mileage terms, then compare the total cost of each option over the same period. |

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

**Use this when separate pieces have to fit together.** Check the combined schedule for conflicts.

| Time | On screen | English narration |
| --- | --- | --- |
| 09:15–09:25 | **New chat → `@agent` → agent world**. Open an empty weekend calendar. Show two spaces per day beside the four allowed activities. | At the cabin, we want one weekend schedule. Saturday and Sunday can each have their own planner. |
| 09:25–09:36 | Paste the full weekend prompt. Mark each planner’s day. Box **no repeated activities** and **by 3 pm Sunday**. Click **Send**. | Both planners get the same choices. Ask an editor to put the days together and catch anything that turns up twice. |
| 09:36–09:48 | Open **Subagents**. Check four completed roles. Crop out unrelated illustration cards. Place the two days from the final schedule side by side. | We’ll walk and play board games on Saturday, then read and picnic on Sunday. Two activities each day. Any repeats? |
| 09:48–10:00 | Tick the four allowed activities once each. Draw a line at **3 pm Sunday**. Circle **2:30 pm** in the schedule. | Nothing repeats, and we finish half an hour early. That last check is easy to miss when you read each day separately. |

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
| 10:00–10:10 | **New chat → `@agent` → agent world**. Show **6 slow service · 3 cold food**. Keep **No timing records** visible. | Restaurant ratings are down. Six reviews mention slow service and three mention cold food. What should we investigate first? |
| 10:10–10:21 | Paste the full restaurant prompt. Point to **choose who to ask next**, then **within six replies**. Click **Send**. | Dinner had a fixed order. Here, each answer shapes the next question. Let the helpers choose whom to ask next. |
| 10:21–10:33 | Open **Subagents**. Check three completed roles. In the answer, connect each question to its recipient. Show `@critic` only if present. | The coordinator asked the researcher, who asked the critic. Putting a name on its own line is a rule for this exercise. |
| 10:33–10:45 | Mark **3 of 6 replies**. Frame the proposed test. Show **Order → Kitchen → Delivery** without marking a cause. | They used three of six replies. They suggest timing orders, cooking and delivery. The reviews alone can’t tell us what caused the delay. |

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
| 10:45–10:55 | Resume the opening take at **New chat → `@agent` → agent world**. Show **Everything is half price!** against **Half-price mugs on Saturday**. | Back to our shop. What stops the editor from using the first draft, or even an unchecked rewrite? |
| 10:55–11:06 | Paste the full sale prompt. Underline **every draft**, then **APPROVE on the latest draft**. Click **Send**. | Make approval a condition. The reviewer must check the item, discount and day every time the writer changes the line. |
| 11:06–11:18 | Open **Subagents**. Check three completed roles. Trace five turns in the reply. Highlight rejection, the same writer’s revision and the same reviewer’s **APPROVE** before the editor. | Three helpers took five turns. The reviewer rejected the first line. The same writer revised it, and the same reviewer approved the revision. |
| 11:18–11:30 | Stack the approved and final lines, both **Half-price mugs this Saturday!**. Compare word for word. Tick the three facts against the offer. Hold **Unpublished**. | “Half-price mugs this Saturday!” The editor kept every word. Check the offer yourself. Would you still expect half off a kettle? |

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
| 11:30–11:40 | **New chat → `@agent` → agent world**. Show **Accounts first · Guest checkout second** above a blank space marked **Who answers?**. Keep the rest of the request covered. | Try a debate. One helper argues for requiring an account at checkout. Another argues for guest checkout. |
| 11:40–11:51 | Paste the full checkout prompt behind the card. Click the visible **Send** button. Hold only the two positions and the question. **11:46–11:51 · Silent prediction.** | Who should answer the objection before the judge decides? |
| 11:51–12:03 | Reveal **Subagents**. Count three completed roles. Number four replies in the answer. Link the first and third speakers, then underline the point from reply two being addressed. | The helper arguing for accounts comes back. Find the objection in the second reply. Where does the third reply answer it? |
| 12:03–12:15 | Highlight **guest checkout** in the judge’s reply. Underline the actual fact the judge says could reverse the choice. Hold **No sales data** beside it. | Our judge favored guest checkout. With no sales data, that’s a suggestion. Find the fact that would make the judge reconsider. |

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

**Try it first.** What could go wrong with delivery and with privacy?

| Time | On screen | English narration |
| --- | --- | --- |
| 12:15–12:25 | **New chat → `@agent` → agent world**. Show **Email a receipt after checkout** with an empty address field. Place **Delivery** and **Privacy** beneath it. | A shop wants to email receipts. Try two independent reviews, one for delivery and one for customer privacy. |
| 12:25–12:36 | Paste the full receipt review prompt. Point to **Don’t send any email**. Click **Send**. Cover the chat with the task and question. **12:31–12:36 · Silent prediction.** | Name one delivery problem and one privacy problem. |
| 12:36–12:48 | Reveal **Subagents**. Count four completed roles. Frame the two findings in the answer. Mark **Delivery errors** and **Wrong recipient** separately. | A receipt could fail to arrive. Or it could arrive in the wrong inbox. Which of your concerns did the reviewers catch? |
| 12:48–13:00 | Connect each reviewer’s proposed check to the corresponding recommendation in the final answer. Keep **Proposed checks · No email sent** visible. | Find one check for delivery errors and another for the wrong recipient. Both made it into the plan. Nobody sent an email. |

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

**Try it first.** Which claim goes too far? Which detail is missing?

| Time | On screen | English narration |
| --- | --- | --- |
| 13:00–13:10 | **New chat → `@agent` → agent world**. Put **All customers can export now.** beside **Confirmed fact · Beta testers can export CSV files.** Keep both unmarked. | One last review. Compare this draft with the confirmed fact. Beta testers are people trying the feature early. |
| 13:10–13:21 | Paste the full announcement prompt behind the comparison. Click the visible **Send** button. Keep just the two unmarked lines and the question. **13:16–13:21 · Silent prediction.** | What’s wrong with the draft? What’s missing? |
| 13:21–13:33 | Reveal **Subagents**. Count three completed roles. In the five reported turns, show the rejection, the same writer’s revision and the same reviewer’s **APPROVE**. | “All customers” promises too much. The file type is missing. Find the same writer’s correction and the same reviewer’s approval. |
| 13:33–13:45 | Compare the approved and final **Beta testers can export CSV files.** Highlight the audience and file type on both. Hold **Unpublished**. | “Beta testers can export C S V files.” The editor kept that exact wording. Compare both details with the confirmed fact. |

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
| 13:45–13:57 | Reveal the invitation, dinner and museum cards in order. Label **Known writer**, **Steps in order**, **Separate risks**. Trace one arrow on each. | Know who should finish? Hand them the details. Need a menu before shopping? Set the order. Have separate risks? Split the checks. |
| 13:57–14:08 | Show the car debate’s return arrow. Then trace the mugs revision back to **APPROVE** before the editor. | Choose debate when someone should answer an objection. If a draft could mislead customers, require approval after every edit. |
| 14:08–14:20 | Show **Account → Workspace → Plugins → Skills → Installed**. Check the name. Return to a fresh chat and type `@`. Point to the access guide. | Can’t find the skill? Check Installed in the right account and workspace. If Skills is missing, ask your administrator about access. |
| 14:20–14:33 | Use a help card. Show **Helpers unavailable · Stop** and **No panel · Separate helpers unverified**. Demonstrate **New chat → `@agent` → agent world → full prompt** without sending. | If helpers are unavailable, stop. Without the Subagents panel, we can’t verify separate helpers. In a fresh chat, select the skill and retry the full prompt. |
| 14:33–14:45 | Return to a copy of the invitation. Change only **Saturday** to **Sunday**. Hold **Your turn · Sunday · 3 pm · Oak Park · Under 20 words**. Leave unsent. | Try the invitation in your own chat. Change Saturday to Sunday. Did the day change while the time and place stayed right? |

---

## Recording notes

- **One example per chat.** Record all 14 starts, including practice. Click **New chat**, type `@agent`, select **agent world** under **Skills**, confirm the selection, paste the complete example and click **Send**. The intro previews chat 11. Reuse that same take at 10:45. Keep the prompt exercise and closing invitation edits on unsent copies.
- **Keep the task visible.** Show one action at a time. Enlarge the cursor, then the phrase in focus, then the result. Move focus every few seconds as the narration advances. Keep the workflow name from the last prompt line in a small secondary label. Keep the full prompt available beside each chapter.
- **Narration and captions.** Read only the English narration column. Use those words verbatim for English captions, with “C S V” displayed as “CSV.” Preserve interface spelling. Break captions at phrase boundaries, at most two lines at a time. Keep them clear of the text being checked.
- **Give viewers time.** Hold after clicks and on the final result. Label edited waits **Wait shortened**. Leave the first two cards unmarked for inspection, with silence from 00:10 to 00:12. In practice show the click on **Send**, covering any prompt text that gives the answer away. Finish speaking and clear captions by 11:46, 12:31 and 13:16. Hold only the question and relevant facts for five seconds each. Reveal the answer in the next cue.
- **Check the real run.** In the [rehearsal](evidence.md), 14 fresh chats returned answers with 48 roles marked **Done** in total. The model **6.2 Sol Medium**, the displayed skill name, search term and **Subagents** panel describe this account. The [selection guide](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills) documents typing `@` and selecting a skill. It does not establish that a particular model enables helpers.
- **Verify setup separately.** [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) documents the directory, shared installation and editor entry. Walk through first-time setup before recording. Capture the actual save and installation controls, then confirm **Installed**. If you cannot verify a step, label the guidance as untested and avoid showing a simulated success.
- **Separate helpers from replies.** Check completed roles in **Subagents** where available. Use the answer for reported order, handoffs, repeat speakers and decisions. The panel alone cannot establish sequence or simultaneous work. Role names in text alone cannot verify separate helpers. If the panel is missing, label separate helpers unverified. If a run stops early or helpers are unavailable, show where it stopped and leave it incomplete.
- **Match the take.** Show the actual names, decisions and results. Adapt any narration tied to a specific answer while preserving the prompt’s facts. An AI reviewer can compare a draft with supplied facts. The viewer decides whether to use it. Keep potential customer reactions hypothetical. No announcement was published and no receipt was sent.
- **Reference material.** [Agent World workflow definitions](../../skills/agent-world/SKILL.md) · [OpenAI’s skill selection guide](https://learn.chatgpt.com/docs/build-skills#how-chatgpt-and-codex-use-skills) · [Rehearsal evidence](evidence.md)
