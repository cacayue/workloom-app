[Workloom](../../README.md) / Desktop walkthrough · [简体中文](atlas-review.zh-CN.md)

# A second look at page two

**The task:** check whether a catalog keeps the reader’s chosen subject when they turn the page. The developer wants a review, not a patch.

This is one read-only session on the Linux desktop build, with one main agent and one reviewer. The Atlas catalog is fictional. You can check the result yourself without installing anything.

## Read the two inputs

- [Search.md — acceptance criteria](../../examples/atlas/Search.md): every page should respect the selected subject. Changing the subject should reset the page number.
- [Results.md — the actual sample](../../examples/atlas/Results.md): two pages of book titles, with **Design** selected.

## Ask for a separate check

The developer selected **Search Reviewer** from the preset picker, inserted it into the message and chose **Read only**. The role name in this prompt came from the picker. Typing a name alone does not select an agent.

> Does the Design filter hold on page 2? Delegate one read-only check to Search Reviewer and compare the findings with the brief. Use only Search.md and Results.md in Atlas. Return a concise verdict and evidence in plain English text.

The main agent checked the brief and delegated one review. Opening the member task kept both answers in view. The desktop is shown in English; the original progress messages include Chinese.

![Main conversation and reviewer side by side. The reviewer reports Keeping Time under History; the finding is adopted while acceptance remains unconfirmed.](../../assets/screenshots/report-en.png)

## Check the evidence

| Selected subject: Design | What the sample contains | Verdict |
| --- | --- | --- |
| Page 1 | 10 of 10 books match | Pass |
| Page 2 | *Keeping Time* is History. *Letter by Letter* is Design. | Fail |

The **review** finished successfully. The **filter** failed the acceptance check. The main agent adopted the finding, not a fix. Workloom had no per-turn diff baseline for this review. A separate Git check of the sample after the run showed a clean working tree.

The snapshot cannot tell us why the mismatch occurred or whether changing the subject resets pagination. The next useful check is to change the subject while on page two and observe which page opens. That would be a separate task.

## Return to the original conversation

Open the member task to inspect its instructions and reply. Use **Conversation insights** for the run summary and available usage information. These screenshots show two views of the same session.

![Workloom in dark mode with the Atlas project, main conversation, two completed steps and Conversation insights.](../../assets/screenshots/insights-en.png)

[Watch the 20-second recording](../../assets/demos/atlas-en.gif) · [Configure a reviewer](presets-and-crews.md) · [Understand access](../trust/data-and-permissions.md)
