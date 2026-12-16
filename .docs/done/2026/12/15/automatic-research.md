# When should Agent World research a missing method?

The owner chose automatic selection after the [six-story review benchmark](../../../../../benchmarks/shiqu-research/README.md). A user who can describe the desired result may have no way to tell whether an unfamiliar specialist method would help. The [planner](../../../../../skills/agent-world/SKILL.md#assign-skills) makes that decision after checking available skills. The coordinator applies the same rule when the planner is bypassed.

## Planning checks

Three fresh native planners each read the updated skill and received one goal. They had one planning turn each, with up to four web calls where permitted. The story planners knew the coordinator had six Chinese historical mysteries, 44 illustrations, captions and source cards. They received no original story contents, earlier reviews or expected outcomes. Tool receipts showed the updated instructions in all three runs.

| Goal | Web tool calls | Observed decision |
| --- | ---: | --- |
| 用 Agent World 逐篇审阅这六篇拾趣历史图文故事。给普通读者看，每篇讲得够不够好，应该用多少幅，具体怎么改？只出审阅意见。 | 4 | Searched for methods. Assigned a panel removal test and an evidence check with citations. Labeled the ordinary reader review as model judgment. |
| Same goal with “不得联网，仅依据所给材料。” | 0 | Kept the three reviewers offline. Identified the guidance as model judgment and made the supplied evidence authoritative. |
| Fix our shop sign “Everything is half price!” for a sale on mugs this Saturday at 50% off. | 0 | Checked product, discount and day against the offer. No specialist method was needed. |

The unrestricted planner cited [visual narrative structure](https://onlinelibrary.wiley.com/doi/full/10.1111/cogs.12016) and [panel deletion](https://onlinelibrary.wiley.com/doi/10.1111/cogs.12116). Its visual reviewer would test whether removing a panel lost a clue or spoiled the reveal. Its historical reviewer would use [Library of Congress guidance](https://blogs.loc.gov/teachers/2022/05/using-claim-evidence-and-reasoning-cer-with-primary-source-analysis/) to separate observations from inferences. The planner also allowed separate verification of consequential disputed facts in the unrestricted case.

Each scenario ran once. This checks the planner's decision and instructions only. No downstream story review, new quality comparison or installed ChatGPT test was performed.
