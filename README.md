<h1 align="center">
  <a href="assets/screenshots/insights-en.png">
    <picture>
      <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/showcase/compact-en-dark.png">
      <source media="(max-width: 640px)" srcset="assets/showcase/compact-en-light.png">
      <source media="(prefers-color-scheme: dark)" srcset="assets/showcase/workloom-en-dark.png">
      <img src="assets/showcase/workloom-en-light.png" width="100%" alt="Workloom · Lead your AI team from design to delivery. Open the desktop workspace at full size.">
    </picture>
  </a>
</h1>

<p align="center">
  <a href="README.zh-CN.md">中文</a> ·
  <a href="ROADMAP.md">Roadmap</a> ·
  <a href="docs/product/architecture.md">How&nbsp;it&nbsp;works</a> ·
  <a href="docs/guides/atlas-review.md">Demo</a>
</p>

**Workloom is a desktop workspace for solo developers.** We’re building it so you can lead an AI team that knows your product across releases. You set the direction, choose the design, and decide what ships.

## Our vision for Workloom

After three design revisions, which one did the coding agent get? When a new teammate revisits that feature months later, will it know why you chose that design?

We want the brief, the design, the code, and the evidence that it works to stay together. You shouldn’t have to piece together the history from old chats every time you switch tools or agents.

<p align="center">
  <a href="docs/product/architecture.md">
    <picture>
      <source media="(max-width: 640px) and (prefers-color-scheme: dark)" srcset="assets/showcase/platform-small-en-dark.png">
      <source media="(max-width: 640px)" srcset="assets/showcase/platform-small-en-light.png">
      <source media="(prefers-color-scheme: dark)" srcset="assets/showcase/platform-en-dark.png">
      <img src="assets/showcase/platform-en-light.png" width="100%" alt="The vision: define a release in product planning, compare designs on a UI/UX canvas, build and verify in the engineering workbench, and keep the reasons behind decisions in project memory.">
    </picture>
  </a>
</p>

Start with an idea. Together, you and your AI team map out what users need to do and how you’ll know the feature works. Compare proposals on the canvas and mark up the changes. **The agent building the feature and the agent reviewing it share the approved design and acceptance criteria.**

Try the running product alongside the design. Inspect the changes, tests, and review findings before you ship or ask for another pass. **On the next release, the team can look up why you made those decisions** and check which constraints still apply.

## Roadmap

### <a href="ROADMAP.md#today-making-agent-work-easier-to-follow"><img src="assets/showcase/chat.png" width="25" alt="Current development goals"></a> Now · Agent teams

The private build supports Codex, Pi, and Antigravity. A lead agent can split work across teammates in separate workspaces and ask another agent for an independent review. Follow progress, ask questions, and inspect changes from the original conversation.

We’re testing whether the original conversation makes it clear where work paused, what context survived a model switch, and which review findings the lead acted on.

Workloom is closed source and not yet available for download. [FAQ →](docs/faq.md)

### <a href="ROADMAP.md#next-carry-knowledge-between-tasks"><img src="assets/showcase/memory.png" width="25" alt="Plans for project memory"></a> Next · Project memory

Help a new teammate find project documents, past decisions, and your corrections. Trace a recommendation to its source and revise or retire outdated advice so the next task starts with what you learned.

### <a href="ROADMAP.md#later-specialized-workbenches-when-you-need-them"><img src="assets/showcase/workbench.png" width="25" alt="Plans for specialized workbenches"></a> Later · Design and engineering

Plan the release, then approve a design on the UI/UX canvas. The engineering workbench will show which tasks depend on others, where the team needs a decision, and what’s ready to try.

Longer term, we want to **connect product rules to code**. Before you change a rule, see which features it affects. When you read the code, trace it back to the decision that shaped it.

[Explore the full product roadmap →](ROADMAP.md)
