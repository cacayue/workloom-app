[Workloom](../../README.md) / Product architecture · [简体中文](architecture.zh-CN.md)

# Who builds the feature? Who accepts it?

**You set the goal and the acceptance criteria.** The lead agent coordinates work within the scope you authorize. Teammates return changes or review findings. You decide whether the result is ready.

## How agents work together today

<p align="center">
  <img src="../../assets/diagrams/overview-en.png" alt="Example team task: you set the goal and permissions. The lead delegates implementation and independent review, then integrates and verifies the results. You accept the work or request changes.">
</p>

Ask a simple question directly. For a team task, [choose the members](../guides/presets-and-crews.md) or let the lead delegate. Each member has a separate conversation you can open from the original task to ask questions or inspect evidence.

**A completed review doesn’t mean the feature passed.** In the [20-second demo](../guides/atlas-review.md), a reviewer spots a filtering error on page two. The lead checks the finding against the brief.

## Three revisions later, which design does everyone use?

**Planned workflow.** Imagine redesigning a search page. First agree on what users need to do and how you’ll check it. Keep the discussion in the same conversation and open a workbench when you need to compare designs or try the result.

<p align="center">
  <img src="../../assets/diagrams/iteration-en.png" alt="Planned redesign: approve a search design on the canvas, build and review it in the workbench, then try the result. Project memory carries decisions and sources into the next iteration.">
</p>

- **The UI/UX canvas** gives the implementer and reviewer your approved version, interaction details, and annotations.
- **The engineering workbench** puts the running interface, code changes, tests, and review findings alongside the original brief for you to check.
- **Project memory** lets the next person or agent trace a decision to its source and check which constraints still apply.

[Explore the roadmap](../../ROADMAP.md) · [Data and permissions](../trust/data-and-permissions.md)
