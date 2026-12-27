[<img src="assets/brand/workloom.png" width="18" alt=""> Workloom](README.md) / Roadmap · [简体中文](ROADMAP.zh-CN.md)

# From one task to the next release

An agent joining a project needs two answers: **Where did the team leave off? Why did it make those choices?** That’s why we’re starting with a clear record of the work and project memory before bringing design, engineering, and acceptance into one workspace.

## Today: making agent work easier to follow

<img align="right" width="60" src="assets/showcase/chat.png" alt="Agent conversations">

In the private build, agents can divide work, develop in parallel, and run an [independent review](docs/guides/atlas-review.md). You can return to the same conversation after a break or a model switch.

**What we’re testing:** When you reopen a request tomorrow, can you tell where work paused, what context survived a model change, and which review finding changed the result? Gaps in a provider’s records should be visible too.

## Next: carry knowledge between tasks

<img align="right" width="60" src="assets/showcase/memory.png" alt="Project journal">

A new agent should be able to trace a decision to project documents or earlier work. You should be able to correct outdated guidance and specify when it applies.

**The test is the next change.** Say you kept an old entry point for customers who still needed it. Before proposing its removal, a new teammate should find your reasoning and check whether those customers have migrated. Once you revise the decision, the next task should pick up the correction.

## Later: specialized workbenches when you need them

<img align="right" width="60" src="assets/showcase/design.png" alt="UI/UX canvas">

**Planning and design.** Map the user journey and agree on scope and acceptance criteria. Compare designs side by side on the UI/UX canvas, annotate details, and choose a version to build.

<img align="right" width="60" src="assets/showcase/workbench.png" alt="Engineering workbench">

**Engineering and review.** See dependencies, open decisions, and features ready to try in the engineering workbench. Send unfinished work back to the original agent.

**What counts as done?** From one requirement, you should be able to try the product alongside the approved design and inspect the changes, tests, and independent review. Design approval sets the target. Acceptance determines whether you ship.

## Longer term: connect product rules to code

Before changing a rule, see which features and code it affects. Start from a piece of code and trace it back to the rule and the choices behind it.

[See how a requirement moves through the team →](docs/product/architecture.md)
