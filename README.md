<picture>
  <source media="(max-width:640px) and (prefers-color-scheme:dark)" srcset="assets/mobile-dark-en.png">
  <source media="(max-width:640px)" srcset="assets/mobile-light-en.png">
  <source media="(prefers-color-scheme:dark)" srcset="assets/cover-dark-en.png">
  <img width="100%" src="assets/cover-light-en.png" alt="Workloom · Lead your AI team. Decide what ships.">
</picture>

[简体中文](README.zh-CN.md) · [Demo](#demo) · [Team workflow](#team) · [Roadmap](#roadmap) · [FAQ](#faq)

**Workloom is a desktop workspace for solo developers.** You set the goal. A lead agent divides the work. Teammates bring back changes or review findings, and you decide what ships from the original conversation.

**Private build** · Codex, Pi and Antigravity · Closed source, no installer yet

## Why keep the team in one conversation?

Imagine asking one agent to fix search and opening another chat for a second opinion. Half an hour later, both say “done.” One finished editing. The other finished checking. Does search work?

To decide, you need the original request, the change and the reviewer’s evidence together. In Workloom you can open each teammate’s conversation from the request and ask about a specific result.

**Here’s a successful review of a feature that failed.**

<a id="demo"></a>

## 20-second demo: what’s a history book doing on page two?

A reader chooses **Design** in the Atlas catalog. All ten books on the first page match. The reviewer turns the page. The very first title, *Keeping Time*, belongs to **History**.

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/session/en.png">
  <img width="100%" src="assets/session/en.gif" alt="Desktop session: reviewer flags Keeping Time and the lead confirms the mismatch">
</picture>

This is a real read-only session in the Linux development build, using a fictional catalog. The lead checked the finding against the brief and accepted it. No files changed.

[Open recording](assets/session/en.gif) · [Inspect the report](assets/session/en.png) · [Acceptance criteria](examples/session/Search.md) · [Original data](examples/session/Results.md)

### What did the review establish?

| Question | Evidence | Verdict |
| --- | --- | --- |
| Does the subject persist across pages? | History on page two | Failed |
| Does changing subjects reset the page? | No subject change in the sample | Untested |
| What caused the mismatch? | No implementation inspected | Unknown |

## From request to result

### Give each teammate a specific job

Ask the lead directly for a quick answer. Bring in a reviewer when you need a second judgment. Specify what the reviewer should return.

> Check both pages without editing them. For the first mismatch, report the page, title, expected subject and actual subject.

That instruction defines the task. The access setting on the request controls file changes.

### Ask a follow-up where the work happened

If the report just says “the filter is broken,” open the reviewer’s conversation from the task. Ask which record first proves it. The reviewer can point to the first row on page two.

### Find the unfinished work

Once the lead agrees with a report, you still choose what happens next. Ask for a diagnosis before authorizing edits. After a fix, retest the same record and test changing subjects separately.

<a id="team"></a>

## Multi-agent work: who owns each decision?

![Example split: the lead assigns implementation and review; you accept the result](assets/handoff-en.png)

This is one way to split a development task. The recording above used only the review branch.

1. **You** describe the user action, permitted changes and acceptance criteria.
2. **The lead** divides the work and supplies the material each teammate needs.
3. **An implementer** can work in a separate worktree and return a diff and test results.
4. **A reviewer** checks the specified revision against the brief and reports what passed or failed.
5. **The lead** verifies findings and integrates the work. You try it and accept it or send it back.

**When should review wait?** If it depends on an uncommitted fix, identify the candidate first. A new worktree won’t automatically include pending edits from another directory.

[Explore handoffs and acceptance](docs/product/architecture.md)

## Presets and crews: save a team, invite a subset

![A saved pair with only the reviewer selected](assets/roles-en.png)

A **preset** stores duties, checks and execution preferences for one role. A **crew** groups presets you often use together.

### Set up a search review

1. Open **Presets & Crew** beside attachments. Create **Search Reviewer** for the current project only.
2. Describe the checks and report format. Confirm provider, model and execution preferences.
3. Save it with **Requirements Lead** as a new crew.
4. When the brief is clear, select only **Search Reviewer**, choose **Insert mentions**, then send and inspect the member tasks.

| Goal | Action |
| --- | --- |
| Make this the lead’s role | Choose **Use on main** in a new conversation |
| Ask for an independent check | Insert a mention rather than typing a name |
| Keep the full crew for next time | Adjust this request’s selection only |

Saving a crew starts no tasks. A project-only preset limits the crew to that project.

[Read the presets and crews guide](docs/guides/presets-and-crews.md)

## Working with Codex, Pi and Antigravity

The private build supports all three tools. Workloom manages the workspace and collaboration. Available models, sign-in methods and access controls depend on the installed tool and account.

| When | What to check |
| --- | --- |
| Before starting | Which account is active? Can it reuse an existing sign-in? |
| When selecting a member | Which model will it use? What may it receive? |
| Before review | Can the provider enforce the selected read-only mode? |
| When checking cost | Is usage reported or estimated? |

A teammate may use a different service. Permission to share a file with the lead doesn’t automatically cover another recipient.

## Three workflows to try

The first exercise includes a sample you can check here. The other two are briefs you can adapt for your team.

### Exercise: run a review without installing Workloom

This separate exercise uses six books, three per page. The recorded session used ten per page.

Read the [filter rules](examples/atlas/Search.md), then inspect the [two result pages](examples/atlas/Results.md). Find the first mismatch.

<details>
<summary>Reveal the answer and illustrated replay</summary>

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/finding-en.png">
  <img width="100%" src="assets/review-en.gif" alt="Illustration: River Kings belongs to History">
</picture>

*River Kings* on page two, row two belongs to History. That violates the Design filter. It doesn’t tell you whether the client or server caused it.

[Open the full exercise](docs/guides/atlas-review.md)

</details>

### Parallel work: split a change across two teammates

> Add an empty state to search. Have one teammate build the view and another write tests. Agree on the trigger and copy first. List each member’s files before integration.

Try both a successful search with zero matches and a failed request. They should not produce the same message.

### Handoff: resume an interrupted task

> Check the original request and member states first. Separate committed changes, work still running and decisions waiting for me. Don’t restart active tasks.

If a provider’s history has a gap, ask the teammate to identify what’s missing before repeating work.

## Vision: will the next release remember why?

**This is a planned workflow.** Imagine redesigning search. The team proposes three layouts. You pick C because the active filter stays visible on a narrow screen.

![Concept illustration of three layouts with revision C approved](assets/iteration-en.png)

Months later, a teammate proposes hiding the filter bar to make room for results. How will they know what that would undo?

### Product planning

Start with the user’s goal: “I can still tell which subject is selected after turning the page.” Make that a checkable condition alongside the visual design.

### UI/UX canvas

Compare alternatives side by side and annotate the interaction that must survive. Give both implementer and reviewer revision C.

### Engineering workbench

Try the running page beside the approved design. Inspect the relevant changes, tests and findings. Send unfinished work back to the teammate responsible.

### Project memory

When a new teammate suggests hiding the bar, they should find the original annotation and narrow-screen constraint. If requirements change, you should be able to revise or retire the decision.

![Product vision spanning planning, design, engineering and project memory](assets/vision-en.png)

<a id="roadmap"></a>

## Roadmap

### Now · Agent teams

The private build supports delegation, parallel work and independent review. We’re testing what happens after an interruption:

- Can you see which step paused when you reopen a conversation?
- What context survived a model change, and which records are missing?
- Which review finding actually changed the result?

### Next · Decisions across tasks

A practical test for memory: before removing an old entry point, find the constraint that kept customers using it. After migration, the next task should see the revised decision.

### Later · Specialized workbenches

The aim is to bring design comparisons, task dependencies and running results into the relevant workspace. Longer term, trace a business rule to affected code and follow the code back to its rationale.

[Full roadmap](ROADMAP.md) · No release dates have been announced.

## Data and permissions: read-only can still mean online

![Requests and relevant context may travel from the device to a provider](assets/access-en.png)

### Before the first message

- **On your device:** settings, drafts, project records, conversations, task history and attachment copies. Files and Git changes stay in working directories.
- **At the provider:** prompts, relevant history, attachments, file contents and tool output may be processed. Check the account’s processing and retention terms.
- **With teammates:** assignments and supporting material may be shared. Limit them to what the task requires.

### Before allowing edits

Check the project, branch and access selected for this request. The default may differ. A role description cannot grant extra permissions. Full access may allow edits without another prompt.

Worktrees separate edits, not secrets. Inspect the diff and tests before merging.

### After a disconnect or stop

Closing a window may leave work running. Return to the request and check the lead and each active member. Stopping execution won’t undo existing edits.

[Data and permissions guide](docs/trust/data-and-permissions.md)

<a id="faq"></a>

## Frequently asked questions

### Where can I download Workloom?

There’s no public installer yet. GitHub’s Download ZIP includes documentation, demos and samples, not the desktop app or its source.

### Which operating systems are supported?

The recording comes from a Linux development build. Supported platforms and system requirements haven’t been announced.

### Do I need a crew?

No. Work directly with one agent and bring in another when a second opinion helps.

### Can I use my existing account?

Where supported, reuse an existing sign-in. Verify the account and model for the active instance. Keep credentials out of public reports.

### How much does it cost?

Workloom pricing hasn’t been announced. Tasks may consume plan credits or incur additional charges. The provider’s bill determines cost even if usage is missing.

### Does archiving delete a conversation?

Archiving removes a conversation from the active list. Deleting local data doesn’t guarantee deletion of provider copies.

[More about getting started](docs/faq.md)

## Updates and feedback

**2026-12-27 · Documentation update** — The Linux session and six-book exercise now have separate datasets. Watch the team review one case, then check a different one yourself.

Choose **Watch** at the top of the repository for updates, or **Star** to find it again later.

- [Ask a question](https://github.com/cacayue/workloom-app/issues/new?template=question.yml): tell us where you got stuck and what you expected.
- [Share a workflow](https://github.com/cacayue/workloom-app/issues/new?template=workflow.yml): what do you have to explain again at each handoff?

**Issues are public.** Use fictional examples. Omit private code, credentials, personal data, raw logs and vulnerability details.

[Feedback guide](SUPPORT.md) · [Security](SECURITY.md)
