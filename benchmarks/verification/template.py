from pathlib import Path
import re
s=Path('before.txt').read_text()
s=s.replace('the birthday invitation](#at-0200)','the shop sign](#at-0200)').replace('02:00 · Write an invitation](#at-0200)','02:48 · Write an invitation](#at-0248)').replace('03:15 · Write a prompt](#at-0315)','03:37 · Adapt a prompt](#at-0337)')
s=s.replace('| Find a specialist','| Give a goal and let Agent World plan | [02:00 · Fix the shop sign](#at-0200) |\n| Find a specialist')
s=s.replace('Start a **new chat for each example**.', 'Start a **new chat for each of the 15 demonstrations**. The first needs only your goal and facts. The other 14 let you choose how the helpers work.').replace('including its last paragraph','including any instructions at the end')
idx=s.index('## 02:00')
end=s.index('**Your turn.**',idx)
part=s[idx:end]
times=re.findall(r'^\| (\d\d:\d\d–\d\d:\d\d) \|',part,re.M)
assert len(times)==10
inv=part[part.index('<details>'):part.index('</details>')+10]
def table(actions):
    return '| Time | On screen | English narration |\n| --- | --- | --- |\n'+''.join('| '+times.pop(0)+' | '+a+' | Write narration |\n' for a in actions)+'\n'
s=s[:idx]+"""## 02:00 · Starter · Let Agent World choose

**Start here if you just want a result.** Give the goal and the facts. Agent World can choose a workflow, assign helpers and decide what to check. You decide whether the result is ready.

"""+table(['New chat and select skill','Paste the entire starter and Send','Read plan and look in Subagents','Check an example against product, discount and day'])+"""<details>
<summary>Copy the goal-only prompt</summary>

```text
Rewrite ‘Everything is half price!’ for our shop window. Only mugs are 50% off this Saturday. Draft only.
```

</details>

**Check your result.** A line such as “Half-price mugs this Saturday!” passes. Other wording works too. Reject anything that includes plates, changes the discount or leaves out the day. This new example still needs a ChatGPT rehearsal.

<a id="at-0248"></a>

## 02:48 · Chat 01 · Write a birthday invitation

**Choose a workflow when the steps matter.** From here on, you can borrow a prompt to control who does what. Here an organizer gives the facts to a writer.

"""+table(['New chat and select skill','Paste both paragraphs and Send','Look for separate helpers in Subagents','Check invitation facts and fewer than 20 words'])+inv+"""

<a id="at-0337"></a>

### 03:37 · Adapt the invitation

"""+table(['Unsent picnic adaptation on practice card','Keep safeguards and recheck changed facts'])+s[end:]
s=s.replace('For each of the 14 full demonstrations','For the starter and each of the 14 numbered demonstrations').replace('The counts and examples in the cues describe those chats.', 'Only the 14 numbered chats were rehearsed. The starter is an illustrative target. Record it in its own new chat, confirm the plan and checks, and match narration to the actual take.').replace('Show the workflow name from the last paragraph','For numbered chats, show the workflow name from the last paragraph')
s=s.replace('](Agent-World-Tutorial-Rehearsal.md)','](../Agent-World-Tutorial-Rehearsal.md)').replace('](three-way/','](../three-way/').replace('](../examples/','](../../examples/').replace('](../skills/','](../../skills/')
Path('template.md').write_text(s)
