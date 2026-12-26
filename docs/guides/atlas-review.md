[Workloom](../../README.md) / Desktop walkthrough · [简体中文](atlas-review.zh-CN.md)

# Inside an agent review

**The task:** check whether a catalog keeps the reader’s chosen subject when they turn the page. The developer wants a review, not a patch.

This 20-second recording shows one read-only session on the Linux desktop build, with one main agent and one reviewer. The Atlas catalog is fictional. You can check the result yourself without installing anything.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../assets/screenshots/insights-en.png">
  <img src="../../assets/demos/atlas-en.gif" width="100%" alt="The main agent delegates a read-only review of a fictional catalog. The reviewer finds Keeping Time, a History book, on page two. The main agent checks the brief and agrees.">
</picture>

## Read the two inputs

- [Search.md — acceptance criteria](../../examples/atlas/Search.md): every page should respect the selected subject. Changing the subject should reset the page number.
- [Results.md — the actual sample](../../examples/atlas/Results.md): two pages of book titles, with **Design** selected.

## Ask for a separate check

The developer selected **Search Reviewer** from the preset picker, inserted it into the message and chose **Read only**. The role name in this prompt came from the picker. Typing a name alone does not select an agent.

> Does the Design filter hold on page 2? Delegate one read-only check to Search Reviewer and compare the findings with the brief. Use only Search.md and Results.md in Atlas. Return a concise verdict and evidence in plain English text.

The main agent checked the brief and delegated one review. Opening the member task kept both answers in view. The desktop is shown in English; the original progress messages include Chinese.

![Main conversation and reviewer side by side. The reviewer reports Keeping Time under History; the finding is adopted while acceptance remains unconfirmed.](../../assets/screenshots/report-en.png)

## Check the evidence

- **Page 1 passes.** All 10 books match the selected subject, Design.
- **Page 2 fails.** *Letter by Letter* is Design, but *Keeping Time* is History.

The **review** finished successfully. The **filter** failed the acceptance check. The main agent adopted the finding, not a fix. Workloom had no per-turn diff baseline for this review. A separate Git check of the sample after the run showed a clean working tree.

The snapshot cannot tell us why the mismatch occurred or whether changing the subject resets pagination. The next useful check is to change the subject while on page two and observe which page opens. That would be a separate task.

## Where to find the details

The first screenshot shows how two roles can be saved together. Only the Search Reviewer took part in this review, with read-only access. Open the member task for the original instructions and evidence, or Conversation insights for the run summary and usage. Select any image for the full desktop view.

<p align="center">
  <a href="../../assets/screenshots/crew-en.png">
    <picture>
      <source media="(max-width: 640px)" srcset="../../assets/showcase/compact-crew-en.png">
      <img src="../../assets/showcase/feature-crew-en.png" width="32%" alt="Pick a reviewer or a full team. Open the team settings screenshot.">
    </picture>
  </a>
  <a href="../../assets/screenshots/access-en.png">
    <picture>
      <source media="(max-width: 640px)" srcset="../../assets/showcase/compact-access-en.png">
      <img src="../../assets/showcase/feature-access-en.png" width="32%" alt="Set read-only access for this review. Open the permissions menu screenshot.">
    </picture>
  </a>
  <a href="../../assets/screenshots/insights-en.png">
    <picture>
      <source media="(max-width: 640px)" srcset="../../assets/showcase/compact-insights-en.png">
      <img src="../../assets/showcase/feature-insights-en.png" width="32%" alt="Check the reply and token use. Open conversation insights at full size.">
    </picture>
  </a>
</p>

[Watch the 20-second recording](../../assets/demos/atlas-en.gif) · [Configure a reviewer](presets-and-crews.md) · [Understand access](../trust/data-and-permissions.md)
