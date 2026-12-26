[Workloom](../../README.md) / Product architecture · [简体中文](architecture.zh-CN.md)

# How Workloom organizes a task

## The goal: one project from design to acceptance

Set the goal in a conversation. For interface work, switch to the **UI/UX design canvas** to compare options. When work spans multiple agents, the **engineering workbench** brings together assignments, open decisions, and results to review. **Project memory** gives the next agent a way to check what you decided, why, and when it applies.

<p align="center">
  <img src="../../assets/diagrams/iteration-en.png" alt="Planned redesign: approve a search design on the canvas, then build and review it in the workbench. You decide whether to accept it. Project memory carries decisions and sources into the next iteration.">
</p>

These views are [on the roadmap](../../ROADMAP.md). Approving a design sets the target for development. You still need to check the working product.

## Today's desktop build: start with a conversation

Ask a question directly, or bring in a second agent when you want another opinion. All three steps below start from the same conversation.

### 1. Decide what the agent can work with

![One conversation connects the working scope, optional collaborators and review of the results.](../../assets/diagrams/overview-en.png)

**Project and workspace.** A general conversation needs no project. Choose a project when the agent needs a particular folder. For Git work, a separate worktree can keep one set of changes apart from another. Check the branch and directory before assigning work: a new worktree starts from committed content, not your uncommitted edits.

**Provider and permissions.** The provider connects Workloom to a particular agent and its available models. The permission mode controls what you request for this run. A provider, model and mode that work together on one machine may not be available on another. [What can leave my device?](../trust/data-and-permissions.md)

### 2. Reuse a role without committing to the whole team

A **preset** describes a job and its execution preferences. A **skill** supplies a reusable method for doing part of that job. A **crew** groups presets that you often use together. Saving a crew does not start any agents.

![The Catalog Review crew contains Requirements Lead and Search Reviewer. This message can use both or just the reviewer.](../../assets/diagrams/roles-en.png)

In the Atlas catalog, the requirements lead defines what a reader should see, while the reviewer checks the actual results. When the brief is already clear, you can ask just the reviewer. The saved crew stays intact.

[Set up a role and choose members for one message →](../guides/presets-and-crews.md)

### 3. Follow a handoff and decide what to accept

The **main agent** can answer directly or delegate within the allowed scope. A **member** receives a specific assignment in a separate conversation. Open its task from the original conversation to inspect the question, progress and reply. Selecting a name expresses intent; look for an actual task before assuming it ran.

![Example: the main agent asks for a read-only page check. A reviewer reports an unexpected book. The developer holds off on changes.](../../assets/diagrams/handoff-en.png)

*Example decision path. The recorded review ends with the finding; the final instruction illustrates a possible next step.*

A member can return a result without the main agent adopting it. The main agent can adopt a finding without the product meeting its requirements. The developer decides whether the evidence is enough, whether to ask for another check and whether to authorize a change. Changes in a separate worktree do not merge themselves.

[See a completed review that found a defect](../guides/atlas-review.md) · [Product roadmap](../../ROADMAP.md)
