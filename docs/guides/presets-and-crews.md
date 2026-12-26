[Workloom](../../README.md) / Roles and crews · [简体中文](presets-and-crews.zh-CN.md)

# Reuse a reviewer without repeating the brief

If every search review begins with the same instructions, save those instructions as a **preset**. If two roles often work together, save the pair as a **crew**. You can still ask a quick question without either.

## Set up a reviewer

1. Choose the project, then open **Presets & Crew** beside the attachment button. Select **New preset**.
2. Give the role a name, a scope and a responsibility. Keep project-specific conventions in that project.
3. Add the checks you expect. Confirm the provider, model and execution preferences before saving.

Here is a role you could use for the [Atlas example](atlas-review.md):

| Field | Example |
| --- | --- |
| Name | Search Reviewer |
| Scope | Current project only · Atlas |
| Role | Check catalog results against the active filters. |
| Instructions | Report the first mismatch with the page, title, expected subject and observed subject. |

For a review, choose **Read only** in the conversation too. Writing “do not edit” in the role describes intent; it does not set file permissions.

## Save a team for later

Select **Requirements Lead** and **Search Reviewer**, then choose **Save as new Crew**. Give the combination a purpose, such as checking a search result against the reader’s request. A crew that includes project-only roles stays scoped to that project.

![Saving Catalog Review in Atlas with two selected presets. Saving does not start a task.](../../assets/screenshots/crew-en.png)

## Choose who participates this time

- **Start a new conversation with one role:** choose **Use on main** to apply the preset to the main agent.
- **Ask for a separate review:** select one preset and choose **Insert mentions**. See the [recorded review](atlas-review.md) for an example.
- **Reuse the group:** choose the saved crew, or adjust the selection for this message only. Check the names before sending. If a preset is missing, reselect it rather than relying on another preset with the same name.

After sending, open the member task to check what actually ran. Saving a preset or inserting a mention is not evidence that work started.

<details>
<summary>Another example: reviewing a CSV export</summary>

“CSV Reviewer” is a sample name, not a built-in feature. A useful brief is: *23 orders match the active filters. The list shows 10 per page. Verify that the export contains all 23 order IDs exactly once.*

[Preset setup animation](../../assets/desktop.gif) · [Role and checklist](../../assets/exec.png) · [Light draft](../../assets/light.png) · [Dark draft](../../assets/draft.png) · [Workflow illustration](../../assets/workflow.gif)

These earlier screenshots stop at a draft. They do not show an agent running or an export being verified.
</details>

[How delegation works](../product/architecture.md) · [Permissions and provider access](../trust/data-and-permissions.md)
