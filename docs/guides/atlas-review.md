[Workloom](../../README.md) / Desktop walkthrough · [简体中文](atlas-review.zh-CN.md)

# A review that caught a defect

**The review finished. The filter failed.** One reviewer spotted a book from the wrong subject on page two. The lead agent checked the original brief and agreed. No files were changed.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../assets/screenshots/insights-en.png">
  <img src="../../assets/demos/atlas-en.gif" width="100%" alt="The main agent delegates a read-only review of a fictional catalog. The reviewer finds Keeping Time, a History book, on page two. The main agent checks the brief and agrees.">
</picture>

This 20-second clip shows a real read-only session in the Linux development build. One lead agent and one reviewer checked Atlas, a fictional catalog. [Open the recording](../../assets/demos/atlas-en.gif)

## Check the finding yourself

The [acceptance criteria](../../examples/atlas/Search.md) say the selected subject must hold on every page. In the [two-page sample](../../examples/atlas/Results.md), all ten books on page one match *Design*. On page two, *Keeping Time* belongs to *History*.

The sample shows a mismatch. It can’t tell us what caused it or whether changing the subject resets the page number.

<details>
<summary>Read both agents’ original replies</summary>

The lead’s conversation is on the left and the reviewer’s task is on the right. Both identify the same book. Some progress messages are in Chinese.

![Main conversation and reviewer side by side. The reviewer reports Keeping Time under History; the finding is adopted while acceptance remains unconfirmed.](../../assets/screenshots/report-en.png)

</details>

<details>
<summary>See the original request and how the handoff worked</summary>

The developer chose [Search Reviewer](presets-and-crews.md) from the preset picker, inserted it into the message, and set [read-only access](../trust/data-and-permissions.md) for this request.

> Does the Design filter hold on page 2? Delegate one read-only check to Search Reviewer and compare the findings with the brief. Use only Search.md and Results.md in Atlas. Return a concise verdict and evidence in plain English text.

The recording ends with the review. The final instruction in this diagram, “Keep the change on hold,” illustrates a possible next step. It wasn’t part of the recorded exchange.

![Example: the main agent asks for a read-only page check. A reviewer reports an unexpected book. The developer holds off on changes.](../../assets/diagrams/handoff-en.png)

Workloom couldn’t show a before-and-after comparison for this turn. A separate Git check afterward showed a clean working tree in the sample project.

</details>
