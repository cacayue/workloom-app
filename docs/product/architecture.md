[Workloom](../../README.md) / Product architecture · [简体中文](architecture.zh-CN.md)

# How Workloom organizes a project

**One project can span many conversations and many releases.** A conversation moves a task forward, a workbench brings in the tools that task needs, and project memory keeps decisions useful for future work. All three belong to the same project.

## Projects and agent teams · In the private build

Ask a question directly. For work on code, the project determines where agents work. Your provider supplies the agent and models, and your permissions set the scope of the request. Separate Git worktrees let agents change the same project in parallel. A new worktree starts from committed content, without the uncommitted edits in your current directory.

![One conversation connects the working scope, optional collaborators and review of the results.](../../assets/diagrams/overview-en.png)

**The lead agent coordinates the work.** It can handle the task directly or delegate within the scope you authorize, collect results, integrate changes, and verify them. You can name teammates or let the lead decide how to divide the work.

**Each teammate has a task of its own.** A member works in a separate conversation. From the original thread, you can inspect the assignment, ask follow-up questions, and examine the evidence. A reviewer can finish a task successfully by finding that a feature failed.

**You decide what to accept.** The lead can adopt a finding, but you decide whether the product meets the release criteria. Changes in a separate worktree aren’t merged automatically.

<details>
<summary>What’s the difference between a role, a skill, and a crew?</summary>

A **preset** describes a role and its execution preferences. A **skill** supplies a reusable method. A **crew** groups roles that often work together. Saving a crew doesn’t start any tasks. The delegated tasks tell you who actually participated.

![The Catalog Review crew contains Requirements Lead and Search Reviewer. This message can use both or just the reviewer.](../../assets/diagrams/roles-en.png)

[Configure a role and choose members for a task →](../guides/presets-and-crews.md)

</details>

<details>
<summary>How can a completed review leave a feature unaccepted?</summary>

![Example: the main agent asks for a read-only page check. A reviewer reports an unexpected book. The developer holds off on changes.](../../assets/diagrams/handoff-en.png)

In the [recorded review](../guides/atlas-review.md), a member finished checking the feature and the lead agreed with the finding. The finding was a defect. The final step in the diagram is a possible decision for the developer; the recording ends with the review.

</details>

[What information can reach a provider?](../trust/data-and-permissions.md)

## Project knowledge and memory · Next

A conversation tells you what happened. Project memory should tell you which decisions still apply. Documents establish requirements. Past work supplies experience and counterexamples. When the team cites a lesson, you should be able to check its source and scope and correct outdated guidance.

## Specialized workbenches · Planned

A requirement moves through several kinds of work. Each workbench should bring the right tools and results to the same task. Consider an interface redesign:

- **Product planning** gives designers and engineers a user goal, business rules, and acceptance criteria.
- **The UI/UX canvas** passes the approved design, interaction details, and annotations to the implementer.
- **The engineering workbench** puts the implementation, tests, and review findings next to the original brief for you to evaluate.
- **Project memory** keeps the decisions and sources worth checking the next time you revisit that feature.

<p align="center">
  <img src="../../assets/diagrams/iteration-en.png" alt="Planned redesign: approve a search design on the canvas, then build and review it in the workbench. You decide whether to accept it. Project memory carries decisions and sources into the next iteration.">
</p>

[Explore the goals for each stage →](../../ROADMAP.md)
