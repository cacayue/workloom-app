[<img src="assets/brand/workloom.png" width="18" alt=""> Workloom](README.md) / Roadmap · [简体中文](ROADMAP.zh-CN.md)

# From the first sketch to the next release

We're building Workloom so one developer can lead an AI team over the life of a product. You set the goal, choose a design, and decide what ships. Agents research, propose options, implement changes, and check each other's work. As the product evolves, the team should be able to tell which past decisions still apply.

## The goal: redesign search for phones three months later

> “Make it easy to switch subjects with one hand on a phone. Don't lose the filter when I turn the page.”

Imagine a future redesign of the [fictional Atlas catalog](examples/atlas/Search.md). Here's how we want that work to unfold.

### Project memory: start with the last decision

<img align="right" width="76" src="assets/showcase/memory.png" alt="Project journal">

A new agent follows the earlier review back to the original brief. Two rules matter: **turning a page keeps the subject; changing the subject takes you back to page one.** You can open the source and check it against today's brief. If a rule changes, correct the old guidance so the next agent sees both the correction and when it applies.

### UI/UX design canvas: point to the change

<img align="right" width="76" src="assets/showcase/design.png" alt="Artboard and cursor">

Switch from the conversation to a canvas. Compare tabs at the top with a drawer at the bottom. Circle the hard-to-reach button, write “Move this to the bottom right,” and review the revision. Hand the approved version and the reasons behind it to a coding agent, then compare the result with that exact design.

### Engineering workbench: see what needs your attention

<img align="right" width="76" src="assets/showcase/workbench.png" alt="Terminal and check mark">

Divide the work into layout, filtering, and independent review. Agents work within the permissions you grant. You see which decisions are holding up work and which results are ready to check. Even if the screen matches the design, a book from the wrong subject on page two is a reason to send the change back.

The next time someone changes search, they can look up the rules, design tradeoffs, and review findings from this release.

## What's ahead

- **Next: project knowledge and memory.** An agent in a new conversation should be able to find a previous correction, check the source, and decide whether it applies. Longer term, we want to trace a project rule to the code it affects.
- **Later: the engineering workbench and UI/UX design canvas.** Use these views when a task calls for them. Simple questions stay in chat. Approving a design sets the target for development; the finished feature still needs a separate check.

## Today: making agent work easier to follow

The private desktop build supports project conversations, permissions, reusable [roles and crews](docs/guides/presets-and-crews.md), and independent reviews. We're testing whether the original message tells you where work paused, what context was available, and which findings the main agent used. The detail available varies by provider.

The [20-second walkthrough](docs/guides/atlas-review.md) shows one read-only review. Project memory, the engineering workbench, and the design canvas are planned. There is no public download or release date yet.

[Product architecture](docs/product/architecture.md) · [Data and permissions](docs/trust/data-and-permissions.md) · [Share a fictional workflow](https://github.com/cacayue/workloom-app/issues/new?template=workflow.yml) · [Public feedback guidelines](SUPPORT.md)
