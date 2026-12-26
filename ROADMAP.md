[<img src="assets/brand/workloom.png" width="18" alt=""> Workloom](README.md) / Roadmap · [简体中文](ROADMAP.zh-CN.md)

# One developer, one AI team, many releases

Our goal is to give you time for product decisions. You set the problem, choose between competing designs, and try the result before deciding what ships. Agents may come and go. The team’s knowledge of your product should stay with the project.

Why start with collaboration and memory? A teammate picking up a feature needs to know what others did and which decisions still apply. That shared understanding lets a project move between planning, design, and engineering without a new brief at every step.

## Today: making agent work easier to follow

<img align="right" width="76" src="assets/showcase/chat.png" alt="Agent conversations">

**In the private desktop build**

- **Give the team a goal.** Work directly with one agent or let a lead agent delegate within the scope you authorize. Save recurring responsibilities and checks as [roles and crews](docs/guides/presets-and-crews.md).
- **Separate implementation from review.** Agents can work in parallel in separate workspaces while another checks the result against the original request. Open a member’s task from the main conversation to ask a question or request a revision.
- **Resume after a break.** Return to the same thread and continue the discussion, even when you need to switch models or providers.

**What we’re testing**

When you reopen a project tomorrow, can you tell where work paused, what context survived a model change, and which review findings influenced the result? Providers report different levels of detail. It should be clear when the record is incomplete.

[See one independent review and the evidence behind it →](docs/guides/atlas-review.md)

## Next: carry knowledge between tasks

<img align="right" width="76" src="assets/showcase/memory.png" alt="Project journal">

### Project memory: start with the last decision

Chat history lets you look back. We want an agent in a **new conversation** to find a relevant decision without you having to remember which thread it came from, then check whether it still applies.

- **Look up the source.** Read project documentation, design decisions, and lessons from past work together. Distinguish a requirement from advice that only holds under certain conditions.
- **Correct outdated guidance.** Discuss the original passage with an agent, clarify its scope, and replace or retire the advice when a counterexample turns up.
- **Test a lesson on a new task.** Have another agent check it against the current project before treating a one-off success as a general rule.

Suppose you kept an old entry point because customers still depended on it. The next time someone suggests removing it, an agent should find the original reason and check whether those customers have migrated before asking you to decide.

## Later: specialized workbenches when you need them

Start in conversation. When it’s time to compare designs, coordinate work, or evaluate a release, open the relevant workbench. The brief and the decisions you’ve made should travel with you.

### Product planning and requirements

Map a user journey, compare approaches, and agree on the scope of a release. Identify dependencies and define the checks a feature must pass. The team should know which decisions are final and which questions are still open before implementation begins.

<img align="right" width="76" src="assets/showcase/design.png" alt="Artboard and cursor">

### UI/UX design canvas: point to the change

Compare proposals side by side, mark a specific control, and review the revision next to the original. Once you approve a design, give the team that version, its key interactions, and the reasons behind your choice.

**Approving a design and accepting a feature are separate decisions.** The first sets a target. The second means trying the running product, including edge cases and behavior that must not regress.

<img align="right" width="76" src="assets/showcase/workbench.png" alt="Engineering workbench">

### Engineering workbench: see what needs your attention

See goals and dependencies for the release. Let teammates proceed independently where possible. When a choice needs you, compare the alternatives and their consequences in one place.

Trace a requirement to its changes, test results, and independent review. Send an unfinished part back to the original agent and check the revision against the same criteria.

## Longer term: connect product rules to code

Before changing a business rule, find the features and code it affects. When a piece of code looks unusual, trace it back to the rule it satisfies and the decision that shaped it.

[Explore the product architecture](docs/product/architecture.md) · [Development status and availability](docs/faq.md)
