# Agent World in ChatGPT · A beginner’s guide

**Recording script · English narration and matching English captions · 14:45**

## Follow along

**Start with what you want done.** Give Agent World the job, the facts and any limits. It can pick a way to work, assign AI helpers and decide what to check. If you need a particular handoff or a second pair of eyes, choose the steps yourself.

Open [ChatGPT](https://chatgpt.com/) and keep this page beside it. New to Agent World? Start with [the shop’s dilemma](#at-0000) and [set up the skill once](#at-0100). Already installed? Try [the shop sign](#at-0200) for a quick first result, or jump to [the review loop](#at-1045) to see the same sign rejected, revised and checked again.

Start a **new chat for each of the 15 demonstrations**. For the starter, give your goal and facts. Chats 01–14 let you choose how the helpers work. Type `@agent`, choose **agent world** under **Skills**, then open the **Copy** panel below the example. Paste the whole prompt, including any instructions at the end, and click **Send**.

**For the three practice tasks, predict first.** Keep both panels closed while you think. After you’ve made your choice, open **Copy**, run the prompt in a fresh chat, then open **Reveal** to compare. If your chat stops or a helper is missing, jump to [troubleshooting](#at-1345).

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
| 00:00–00:12 | Fill the shop window with the draft “Everything is half price!” Set the offer beside it, **Only mugs · 50% off this Saturday**. No highlighting. Silent and captionless 00:09–00:12. | “Everything is half price!” Before you hang that sign, compare it with the offer. What could go wrong? |
| 00:12–00:23 | Show **Imagine it’s Friday**. Slide a plate onto the counter. Point to **Everything** on the sign, then the full price on the plate. | It’s Friday. A customer brings a plate to the counter and points to your sign. Do you give them half off? |
| 00:23–00:36 | Label the Chat 11 replay **Deliberately wrong first draft**. Keep the faulty line beside the offer. Point to the broad promise and the missing day. Hold the verdict until the next cue. | Only mugs qualify, and only this Saturday. We asked for that misleading first draft on purpose. Would a second reader catch both mistakes? |
| 00:36–00:48 | Reveal the rejection in Chat 11. Show **agent world** selected under **Skills**, then the handoff from the reviewer back to the writer. | Yes. Agent World is a ChatGPT skill that coordinates AI helpers. One wrote the sign. Another caught both mistakes before printing. |
| 00:48–01:00 | Match the approved words to the editor’s copy. Hold “Half-price mugs this Saturday!” beside **Watch the review at 10:45**. | The writer tried again. “Half-price mugs this Saturday!” We call those steps a workflow. Give Agent World a goal and it can choose one. |

<a id="at-0100"></a>

## 01:00 · Set up Agent World once

**Check access first.** Look for **Plugins → Skills** in the workspace you’ll use. If you can’t find Skills or neither setup route is available, check [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) or ask your workspace administrator.

The [rehearsal](../benchmarks/Agent-World-Tutorial-Rehearsal.md) used an existing installation. The first-time setup steps below follow OpenAI’s guide and still need a walkthrough on a new account.

| Time | On screen | English narration |
| --- | --- | --- |
| 01:00–01:10 | Cut to **Setup guide · Already installed for rehearsal**. In ChatGPT, open **Plugins → Skills** where available. Mark **Installed already? Jump to 02:00**. | We used an existing installation. For setup, look under Plugins, then Skills. Access can vary by workspace. |
| 01:10–01:21 | Show personal and workspace sharing lists where available. Point to a trusted copy’s **…** menu and **Install** if offered. Lead to **Verify at 01:48**. | If someone shared Agent World, check the source. If you trust it, choose Install where available and skip the editor. |
| 01:21–01:34 | Switch to **Make your own copy**. Point out **Add → Create with editor** if offered. Match both setup card fields to their boxes. | No shared copy? Look for Add, then Create with editor. Copy the name and description from the setup card. Include the hyphen in the name. |
| 01:34–01:48 | Follow the card’s **Agent-World.txt** link. Show **Raw** on GitHub and the starting heading. Demonstrate selecting the whole text and pasting into Instructions. Indicate available save and install prompts. | On GitHub, Raw shows just the text. Pause to read it. If you trust it, paste the whole file into Instructions. Save and follow any prompts. |
| 01:48–02:00 | Go back to **Skills → Installed** and locate Agent World. Keep **Skills in ChatGPT** and the workspace help option in view. | Check Installed for Agent World. If you can’t find Skills or add the skill, open the help guide or ask your workspace administrator. |

### Setup card

- **Name** — `agent-world`
- **Description** — Coordinate AI assistants in ChatGPT to write, review, compare options and revise work when I ask for Agent World.
- **Instructions** — Copy the full contents of [Agent-World.txt](Agent-World.txt), beginning with `# Agent World`. If the file opens on GitHub, use **Raw** to see just the text.

Keep this card for setup. The examples below each need only the selected skill and one prompt. OpenAI’s [Build skills guide](https://learn.chatgpt.com/docs/build-skills) describes selecting a skill with `@`. Here, typing `@agent` narrows the choices. Pick the result for the skill you installed. The name may appear as **agent world**.

<a id="at-0200"></a>

## 02:00 · Starter · Let Agent World choose

**Start here if you just want a result.** Give the goal and the facts. Agent World can choose a workflow, assign helpers and decide what to check. You decide whether the result is ready.

| Time | On screen | English narration |
| --- | --- | --- |
| 02:00–02:12 | Show **Starter · Your goal is enough**. Label the preview **Awaiting ChatGPT rehearsal** until tested. Click **New chat**. Type `@agent` in the message box and pick **agent world** under **Skills**. Rehearse this new example in ChatGPT before filming. | Let’s fix the sign. Click New chat. Type the at sign followed by agent. Choose Agent World under Skills. |
| 02:12–02:24 | Expand **Copy the goal-only prompt**. Copy and paste the complete starter beside the selection. End on **Draft only.** Click **Send**. | “Rewrite ‘Everything is half price!’ for our shop window. Only mugs are fifty percent off this Saturday. Draft only.” Click Send. |
| 02:24–02:37 | At filming, verify the actual plan. Point out the approach, helpers and checks it describes. Open **Subagents** if available and check completed roles. Leave missing evidence unconfirmed. | We didn’t name a single helper. The planner chooses the steps, helpers and checks. Open Subagents if available to see who finished. |
| 02:37–02:48 | Show **Codex example** on a separate card with “THIS SATURDAY” above “50% OFF MUGS ONLY”. Compare the actual chat reply with the offer. Check **Mugs only · 50% · This Saturday · Draft only**. Flag any mismatch. | Check your draft. Mugs only. Half off. This Saturday. Would anyone still expect a discount on that plate? |

<details>
<summary>Copy the goal-only prompt</summary>

```text
Rewrite ‘Everything is half price!’ for our shop window. Only mugs are 50% off this Saturday. Draft only.
```

</details>

**Would a shopper get the right price?** Read the sign as someone carrying a plate on Friday. Could they expect a discount? Then try a mug on Saturday. Would they know how much they’ll save?

In a [Codex walkthrough](../benchmarks/verification/starter.md), the writer drafted these two lines and a separate checker accepted them.

> THIS SATURDAY<br>
> 50% OFF MUGS ONLY

Your wording can differ. Look for all three facts before you use it. This starter still needs a ChatGPT rehearsal.

<a id="at-0248"></a>

## 02:48 · Chat 01 · Write a birthday invitation

**Choose a workflow when the steps matter.** Here an organizer passes the facts to a writer. The last paragraph asks for a separate AI helper for each job. ChatGPT calls these helpers *subagents*. Copy the whole prompt to keep that instruction.

| Time | On screen | English narration |
| --- | --- | --- |
| 02:48–03:01 | Cut to **01 · Birthday**. Click **New chat**, type `@agent`, then pick **agent world** under **Skills**. Reveal **Organizer → Writer**. | Want to choose the steps yourself? Here’s the first of ten options. Start a new chat each time and select the skill again. |
| 03:01–03:15 | Open **Copy the invitation prompt**. Paste both paragraphs. Mark **Don’t send it**, **separate native subagent** and **Stop if unavailable**. Click **Send**. | Paste both paragraphs. The last asks for separate helpers and says to stop if they’re unavailable. Send starts the draft. Nobody gets invited. |
| 03:15–03:26 | Open **Subagents**. Check **Done** for organizer and writer. Point to the reported handoff in the reply. Hold **Stopped or missing a helper? 14:20**. | Two helpers finished. Names in the answer alone can’t confirm that. Follow the organizer’s details into the writer’s invitation. |
| 03:26–03:37 | Isolate the unsent invitation. Mark the birthday, **Saturday**, **3 pm** and **Oak Park**. Count the words against **19 or fewer**. | Saturday at three in the afternoon, Oak Park. Count just the invitation. Would twenty words pass? That’s one too many. |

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
| 03:37–03:48 | On an **Unsent** copy of the birthday prompt outside chat, replace paragraph one with the picnic paragraph below. Keep the park, change the day, time and length. | Change just the first paragraph. Invite your neighbors to a picnic on Sunday at noon in Oak Park. Ask for two sentences. |
| 03:48–04:00 | Show the full picnic card with **Don’t send it** and the original final paragraph intact. Cross out old birthday facts on a separate checklist. Leave unsent. | Keep “Don’t send it.” Leave the handoff and stop rule in place. Check for two sentences and remove any leftover birthday details. |

**Your turn.** Use an unsent copy of the birthday prompt. Replace just the first paragraph. Keep the handoff and the instruction to stop if separate helpers are unavailable. For a different workflow, start from the closest complete example so the jobs and steps still match.

**Picnic example.** Compare your edited request with these two paragraphs.

> Invite my neighbors to a picnic on Sunday at noon in Oak Park. Have an organizer pass the details to a writer. Show who did what, then give me a two-sentence invitation. Don’t send it.
>
> Use direct-handoff with a separate native subagent for each role. Stop if unavailable.

Before you send anything, check that the request says **Sunday at noon in Oak Park**, asks for **two sentences**, and keeps **Don’t send it**. If you try it later, use a new chat and verify the invitation against those same facts.

<a id="at-0400"></a>

## 04:00 · Chat 02 · Plan a dinner party

**Use this when each step depends on the previous one.** The shopping list depends on the menu.

| Time | On screen | English narration |
| --- | --- | --- |
| 04:00–04:10 | Cut to a shopping list with **Dinner for six** at the top. Click **New chat**, enter `@agent` and choose **agent world** under **Skills**. | What goes on the shopping list? First we need a menu. Choose a sequence when one answer shapes the next. |
| 04:10–04:21 | Paste the complete dinner request. Link **Two guests are vegetarian** to **one vegetarian main dish for everyone**. Click **Send**. | Two guests are vegetarian. We want one dinner everyone can eat. Have the shopper wait until the planner picks the dish. |
| 04:21–04:33 | Check five **Done** entries in **Subagents**. In the reply, trace the guest needs to the curry, the shopping list, the serving check and the edited plan. | Our menu was chickpea and spinach curry with rice. Follow that choice into the list. Where did the reviewer check portions? |
| 04:33–04:45 | Align the menu and checked list. Connect chickpeas to their quantity and point back to **six**. | Find the chickpeas. Is there enough for six? If you switch to pasta, ask for a new list and check the quantities again. |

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
| 04:45–04:55 | Set out **$60 family outing · All-day rain**. Click **New chat**, type `@agent`, then choose **agent world** under **Skills**. | A picnic can fit our budget and still leave us soaked. Give each risk its own reviewer. |
| 04:55–05:06 | Paste the whole day-out request. Mark the money and weather assignments, then **wait for both**. Click **Send**. | Ask one helper to check prices and another to check shelter. We need both reports before we settle on lunch. |
| 05:06–05:18 | In **Subagents**, check four **Done** entries. Return to the findings. Add **$36 + $18 + $10 = $64**. Mark **Rain all day · Shelter unknown**. | Thirty-six for the museum, eighteen for lunch and ten for travel. Four dollars over budget. Where can we eat out of the rain? |
| 05:18–05:30 | Swap in **$14 packed lunch** on a calculation card. Hold **$36 + $14 + $10 = $60** next to the reply’s conditions for indoor lunch. | Packing a fourteen-dollar lunch gets us down to sixty. Before you rely on the museum, check that it allows outside food and has seats. |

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
| 05:30–05:40 | Pin the limits **$300 maximum · 2 hours maximum**. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. | A cheap trip can take too long. Ask to see the numbers behind the recommendation. |
| 05:40–05:51 | Paste the full trip request. Draw arrows from **original table** and **comparison** to **final helper**. Click **Send**. | Ask a researcher for a table and an analyst for a comparison. Give the final helper both, so it can check the choice. |
| 05:51–06:03 | Open **Subagents** for three **Done** marks. In the answer’s table, compare **Coast · 3 hours** and **City · $320** with the pinned limits. | Check the trips we ruled out. The coast takes an extra hour. The city costs twenty dollars too much. |
| 06:03–06:15 | Point to **Lake · $280 · 2 hours**. Try **What if we had $250?** on an overlay. Keep all three times visible as the lake drops out. | Only the lake fits. Cut the budget to two hundred and fifty dollars. The coast still takes too long, so we’re out of options. |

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
| 06:15–06:25 | Show **Eight hours away each weekday** beside an adoption question. Click **New chat**, type `@agent` and select **agent world** under **Skills**. | Thinking of adopting a dog? What could we be missing while we’re away for eight hours each weekday? |
| 06:25–06:36 | Paste the whole adoption prompt. Point from the host’s quoted question to the researcher, critic and planner. Click **Send**. | With the rainy picnic, we picked the risks. Here the host sends three helpers exactly the same question. Each answers independently. |
| 06:36–06:48 | In **Subagents**, check five **Done** marks including the host and final helper. Follow one point in each of the reply’s three views. | Read the three answers side by side. Did anyone spot something the others missed? Which concern would you put first? |
| 06:48–07:00 | Frame the suggested first check. Add a weekday calendar with **Noon · Who can visit?** and five empty spaces. | Our answer raised a practical question. Who can reliably visit at midday every weekday? You still need to ask someone and confirm. |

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
| 07:00–07:10 | Put “Where is my receipt?” above the message box. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. | For the invitation, we picked the writer. Here a shopper needs a receipt. Who should handle that question? |
| 07:10–07:21 | Paste the whole customer help request. Pair **The download works** with the three options. Mark **exactly one** and click **Send**. | Tell the helper what works. The customer needs directions. Have just one specialist write a reply and leave it unsent. |
| 07:21–07:33 | Check two **Done** marks in **Subagents**. Find the selection and explanation in the answer before showing the draft. | Our helper chose order support. A help writer could also make sense. Does the reason match the customer’s problem? |
| 07:33–07:45 | Number the draft’s two sentences. Match **Orders**, **select the order** and **Download receipt** to the supplied shop instructions. Mark **Unsent**. | Can you follow the reply from Orders to the right order and then Download receipt? Check that it takes exactly two sentences. |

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
| 07:45–07:55 | Display the uncleaned list with the spaces intact. Click **New chat**, type `@agent` and select **agent world** under **Skills**. | Picking up someone else’s list? Ask for progress labels so you can see what’s been cleaned and checked. |
| 07:55–08:06 | Paste the full grocery request. Point to the two versions of milk, then the four requested labels. Click **Send**. | Are we buying two cartons? Here, repeated names are mistakes. Tell the helpers which copy to keep and how to label each step. |
| 08:06–08:18 | Open **Subagents** to check four **Done** marks. Match each label to its work in the reply. Show `[STATE=INTAKE]`, `[STATE=PLAN]`, `[STATE=EXECUTE]` and `[STATE=REVIEW]`. | Find the original list, the plan, the cleanup and the review. Under review, look for evidence that someone checked the order. |
| 08:18–08:30 | Dim extra spaces, the blank entry and later copies. Draw lines from the first occurrences to **milk, bread, apples** in the checked answer. | Milk, bread, apples. Each appears once, all lowercase. If apples come first, the order is wrong. Compare it with the original. |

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
| 08:30–08:40 | Show a family car beside **High mileage · Buy or lease?** Click **New chat**, type `@agent` and choose **agent world** under **Skills**. | Buy or lease a car? With the dog, we wanted independent opinions. Now we want someone to answer an objection. |
| 08:40–08:51 | Paste the entire debate request. Trace **buy → lease → buyer replies → judge**. Mark the missing prices and terms. Click **Send**. | Give the buyer another turn to answer the strongest objection. Leave prices blank. Ask the judge what to check in actual offers. |
| 08:51–09:03 | Open **Subagents** to check three **Done** marks. Number four replies in the answer. Pair the leasing argument with the buyer’s return. | Three helpers, four replies. Read the second and third together. Did the buyer tackle the objection, or just make the same pitch again? |
| 09:03–09:15 | Move the judge’s two checks onto an empty comparison sheet. Set the same period for both offers and leave all values blank. | Our judge flagged mileage terms and total costs. Compare both costs over the same period. You’ll need the real offers to do that. |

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
| 09:15–09:25 | Put two empty calendar columns under **Lake cabin**. Click **New chat**, type `@agent` and select **agent world** under **Skills**. | At the cabin, we need two days of plans. We can give each day to a different helper. |
| 09:25–09:36 | Paste the complete weekend request. Point from each planner to the shared list of four choices. Mark **two activities per day**. Click **Send**. | Each planner gets two picks from the same four activities. What happens if both want us to walk the trail? |
| 09:36–09:48 | Check four **Done** marks in **Subagents**. Frame only the combined schedule, excluding illustration cards. Mark Saturday’s walk and games. | Have one editor combine the days and catch repeats. In our schedule, we’re walking and playing board games on Saturday. |
| 09:48–10:00 | Check Sunday’s reading and picnic against Saturday. Tick all four options once and compare **2:30 pm** with the Sunday cutoff of **3 pm**. | Sunday gives us reading and a picnic. Four different activities, two each day. We finish at two thirty, half an hour early. |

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
| 10:00–10:10 | Put **Slow service · 6 reviews** and **Cold food · 3 reviews** together. Click **New chat**, type `@agent` and select **agent world** under **Skills**. | Our restaurant ratings fell. Six reviews mention slow service. Three mention cold food. Are those problems connected? |
| 10:10–10:21 | Paste the entire restaurant request. Highlight “on a line by itself,” then the inline example `@critic`. Mark one question and the six-reply limit. Click **Send**. | Each helper can pick who goes next. Ask for one name on its own line, then one question. Six replies maximum. |
| 10:21–10:33 | Check three **Done** marks in **Subagents**. Follow the reported questions in the reply from coordinator to researcher to critic. Only show actual mentions if present. | In our answer, the coordinator asked the researcher, who asked the critic. Follow their questions. What information was missing? |
| 10:33–10:45 | Show **3 replies out of 6 allowed**. Connect the proposed timing check to **Order → Kitchen → Delivery** and leave the times empty. | In three replies they proposed timing each stage, from order to kitchen to delivery. We need those records to locate any delay. |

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
| 10:45–10:55 | Bring back the Friday shopper. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. Pair the true offer with **Deliberately wrong first draft**. | Remember that plate? This time we’ll deliberately start with the wrong sign and require approval before the editor can finish. |
| 10:55–11:06 | Paste the full sale request. Trace the return to the same writer and reviewer. Mark **latest draft** and **Don’t publish anything**. Click **Send**. | Give the reviewer the real offer. Every correction goes back to the same reviewer. The editor must wait for approval. |
| 11:06–11:18 | Check three **Done** marks in **Subagents**. In the five reported turns, trace rejection to the same writer’s revision. Look for the same reviewer’s **APPROVE** on that revision. If missing, hold the draft. | Three helpers took five turns. The reviewer rejected the first sign. Follow the rewrite back to the reviewer. Which line got approval? |
| 11:18–11:30 | If approved, align the revision with the editor’s “Half-price mugs this Saturday!” Check every word against the offer. Hold **Unpublished**. If approval is missing, show **Stop**. | “Half-price mugs this Saturday!” The editor must keep the approved words. If anything changes, get another review. Without approval, stop. |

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
| 11:30–11:40 | Keep Copy closed. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. Show only the two checkout positions on a prediction card. | Your turn. Keep both panels closed. One speaker wants shoppers to create accounts. Another argues for guest checkout. |
| 11:40–11:51 | Cover the prompt, workflow, pasted text, Subagents and reply before opening Copy. Show the Paste shortcut, then click **Send**. Hold **Accounts → Guest checkout → Who speaks third?** with no speech or captions **11:46–11:51**. | Who gets the next turn, and why? |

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

<details>
<summary>Reveal the answer and recording cues · 11:51</summary>

| Time | On screen | English narration |
| --- | --- | --- |
| 11:51–12:03 | At 11:51 uncover the full prompt. Mark **Let the first answer the objection**. Check three **Done** marks in **Subagents**. Link replies two and three in the four-part answer. | Bring back the speaker for accounts. Find the objection from the guest checkout speaker. Does the next reply answer it directly? |
| 12:03–12:15 | Point to the fourth reply. Mark the judge’s choice, then the fact that could change it. Keep **No sales figures supplied** visible. | Our judge favored guest checkout. Find one fact that might change that choice. Without sales data, we can’t say which approach sells more. |

</details>

<a id="at-1215"></a>

## 12:15 · Chat 13 · Practice checking email receipts

**Try it first.** Imagine the shop has sent every receipt. What could still go wrong? Think of two risks and a check for each.

| Time | On screen | English narration |
| --- | --- | --- |
| 12:15–12:25 | Keep Copy closed. Click **New chat**, type `@agent` and choose **agent world** under **Skills**. Show **Imagine the shop sent every receipt**. | Imagine the shop sent a receipt after every purchase. Does that mean every customer got what they needed? |
| 12:25–12:36 | Cover the prompt, workflow, pasted text, Subagents and reply before opening Copy. Show the Paste shortcut, then click **Send**. Hold **Receipts sent · What could still go wrong?** with no speech or captions **12:31–12:36**. | Think of two risks. How could you check each one? |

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

<details>
<summary>Reveal the answer and recording cues · 12:36</summary>

| Time | On screen | English narration |
| --- | --- | --- |
| 12:36–12:48 | At 12:36 reveal the full prompt and mark **delivery** and **privacy**. Check four **Done** marks in **Subagents**. Find both concerns in the combined reply. Add **Example · Two copies** separately. | Imagine getting the same receipt twice. Now imagine getting someone else’s receipt. One reviewer checks delivery. The other checks privacy. |
| 12:48–13:00 | In the reply, mark a proposed check for delivery and one for privacy. Label the two examples separately. Hold **Planning only · No email sent**. | For example, check for one receipt per order and match each address to the buyer. These are proposals. No email went out. |

</details>

<a id="at-1300"></a>

## 13:00 · Chat 14 · Practice checking an announcement

**Try it first.** Compare the draft with the confirmed fact. Would you approve it or return it to the writer? Why?

- **Draft** — “All customers can export now.”
- **Confirmed fact** — “Beta testers can export CSV files.”

| Time | On screen | English narration |
| --- | --- | --- |
| 13:00–13:10 | Keep Copy shut. Click **New chat**, type `@agent` and select **agent world** under **Skills**. Show the exact draft and confirmed fact above in matching type with no emphasis. | Beta testers try an early version. Exporting means saving data as a file. Compare the announcement with the confirmed fact. |
| 13:10–13:21 | Cover the prompt, workflow, pasted text, Subagents and reply before opening Copy. Show the Paste shortcut, then click **Send**. Hold both unmarked lines and **Approve or return? Why?** with no speech or captions **13:16–13:21**. | Would you approve the draft or send it back? Why? |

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

<details>
<summary>Reveal the answer and recording cues · 13:21</summary>

| Time | On screen | English narration |
| --- | --- | --- |
| 13:21–13:33 | At 13:21 reveal the prompt. Check three **Done** marks in **Subagents**. Trace rejection to the same writer’s revision. Match **Beta testers** and **CSV** to the confirmed fact. | Send it back. We know beta testers can export CSV files. We don’t know who else can. Check both details. |
| 13:33–13:45 | In the five reported turns, check for the same reviewer’s **APPROVE** on the latest draft. Compare it with the editor’s exact line. If missing or changed, hold for review. Keep unpublished. | “Beta testers can export CSV files.” Did the reviewer approve those exact words? If you can’t verify that, keep it on hold. |

</details>

<a id="at-1345"></a>

## 13:45 · Choose a workflow and get unstuck

| Time | On screen | English narration |
| --- | --- | --- |
| 13:45–13:57 | Show **Goal alone · 02:00**. Pair **01 · Known writer** with **06 · Pick a specialist**, then **02 · Steps in order** with **09 · Divide the weekend**. | Start with your goal. Name the writer or let a helper choose. Dinner needs a menu first. Weekend plans can split by day. |
| 13:57–14:08 | Pair **03 · Separate risks** with **05 · One shared question**. Switch to **08 · Answer an objection** and **11 · Check the revision**. | Give reviewers different risks or the same question. For a challenge, try the car debate. For approval, borrow the sale prompt. |
| 14:08–14:20 | Hide identifying details. Point to account and workspace, then **Plugins → Skills → Installed**. Show the `@agent` search again. Link back to **01:00 · Setup**. | Missing the skill? Check your account and workspace. Find Agent World under Installed, then type the at sign and agent again. |
| 14:20–14:33 | Display a single help card. **Missed text? New chat → @agent → agent world under Skills → paste full prompt → Send. Required helper unavailable? Stop. No Subagents panel? Participation unverified.** Hold the card for reading. | Missed a paragraph? Retry in a new chat with the full prompt. Required helper unavailable? Stop. No panel? You can’t confirm who helped. |
| 14:33–14:45 | Return to the corrected mug sign. On an unsent invitation card, switch Saturday to Sunday. Hold **Sunday · 3 pm · Oak Park · 19 words or fewer**. | One wrong day can cost a sale or leave guests waiting in an empty park. Change the birthday to Sunday. What stays the same? |

---

## Recording notes

- **One example per chat.** Record chat 11 once and preview that footage in the opening. The Friday shopper is hypothetical. The starter asks for a usable sign directly. Chat 11 deliberately plants a faulty first draft to show how a review works. For the starter and each of the 14 numbered demonstrations, click **New chat**, type `@agent`, select **agent world** under **Skills**, expand the prompt panel, copy the entire text block including its final paragraph, paste it beside the selection and click **Send**. Keep the picnic rewrite on a separate unsent copy of the Chat 01 prompt. Use no customer details.
- **Guide the eye.** Cut to each new task with its chat number. Inside each cue, show the listed actions in order. Give each click a moment to register. Enlarge the cursor and the phrase it points to. For numbered chats, show the workflow name in a small secondary label. Delay it until the reveal for chats 12–14. Keep the full prompt available below the chapter.
- **Voice and captions.** Use the English narration column for both tracks. Caption each spoken phrase as it begins, in one or two short lines clear of the active control. Keep interface labels intact. Say CSV letter by letter and display “CSV.” Leave short gaps for reading after the clicks and hold the final result.
- **Protect the prediction time.** For chats 12–14, put the card in place before expanding the Copy panel. Mask the full prompt, pasted text, workflow name, Subagents panel and reply through the last frame of the pause. Show the Paste command or keyboard shortcut and the Send button. Keep the text hidden. During each five-second hold, show only the question and the facts needed to answer it. Stop speech, clear captions and delay all highlights until the next cue. Reveal at **11:51**, **12:36** and **13:21** respectively. Mark any shortened processing time **Wait shortened**.
- **Setup and access.** Use the [ChatGPT Help Center](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) for installation routes and the [ChatGPT Learn guide](https://learn.chatgpt.com/docs/build-skills) for selection. Show setup as a guide until verified on a first-time account. Follow the actual labels and prompts available. Never imply that every account has the same access, model or panel.
- **Check the real run.** In the [December 15, 2026 rehearsal](../benchmarks/Agent-World-Tutorial-Rehearsal.md), 14 fresh chats with the installed skill on **6.2 Sol Medium** produced 14 answers and 48 helpers marked **Done**. Only the 14 numbered chats were rehearsed in ChatGPT. The starter example comes from a separate Codex walkthrough. Record it in its own new chat, confirm the plan and checks, and match narration to the actual take. Use **Subagents** to check separate completions. Use the answer to follow reported turns, handoffs and returning roles. The panel alone cannot establish order or simultaneous work.
- **Match the take.** Show actual results and adjust narration and captions together if a dish, recommendation, label, count or quotation differs. Keep the original facts as the checks. Show any stop or missing helper accurately. If the take lacks the required approval on the latest draft, show the hold and explain what is missing instead of narrating a pass. For the starter, distinguish checking the sign yourself from confirming who worked. For a numbered prompt, stop if separate helpers are unavailable. If the panel is absent, use a clearly labeled help card and leave separate participation unconfirmed. An AI reviewer can only compare a draft with the facts it has. The viewer decides whether to use the answer.
- **References.** [Agent World workflow definitions](../skills/agent-world/SKILL.md) · [Full-script benchmark and review notes](../benchmarks/three-way/README.md) · [Goal-first tutorial comparison](../benchmarks/verification/README.md)
