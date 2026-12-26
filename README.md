<p align="center">
  <img src="assets/brand/workloom.png" width="72" height="72" alt="">
</p>

<h1 align="center">Workloom</h1>

<p align="center"><strong>A desktop workspace for AI coding agents</strong><br>
Ask directly or bring in a second agent.<br>
Review the evidence in one conversation.</p>
<p align="center">
  <a href="README.zh-CN.md">简体中文</a> ·
  <a href="docs/product/architecture.md">Architecture</a> ·
  <a href="docs/trust/data-and-permissions.md">Permissions</a> ·
  <a href="docs/faq.md">FAQ</a>
</p>

<p align="center"><em>Closed source · In development · No public build</em></p>

## An independent check

A developer asks a second agent to check a catalog filter. The first ten books all match *Design*. What happens on page two?

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/screenshots/report-en.png">
  <img src="assets/demos/atlas-en.gif" width="100%" alt="A developer selects Search Reviewer with read-only access. The reviewer spots a History book on page two. The main agent adopts the finding.">
</picture>

*20-second excerpt · Read-only review of a fictional catalog.* [Screenshots and sample data](docs/guides/atlas-review.md)

The reviewer found **Keeping Time**, a History book, on page two. The main agent checked the brief and agreed. The review was complete, but the filter still failed. No files were changed.

## From question to handoff

- **Choose a workspace.** Ask a question without a project, work in an existing folder or isolate a change in a separate Git worktree.
- **Reuse a role.** Save instructions and model preferences as a [preset](docs/guides/presets-and-crews.md). Choose a whole crew or one reviewer for this message.
- **Decide what to accept.** Check the provider and permissions before sending. Answer questions as they arise, then compare the changes with the original request.

<details>
<summary>See the full workspace: project, conversation and context usage</summary>

![Atlas on the left, the review in the center and conversation insights on the right.](assets/screenshots/insights-en.png)

</details>

[Product direction](ROADMAP.md) · [Data and provider access](docs/trust/data-and-permissions.md)

## Tell us about a handoff

What did you delegate, and what evidence did you need before trusting the result? [Share a fictional example](https://github.com/cacayue/workloom-app/issues/new?template=workflow.yml) or [get help](SUPPORT.md).

**Issues are public.** [Keep sensitive information out of reports.](SECURITY.md)
