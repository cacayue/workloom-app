[Workloom](../../README.md) / Roles and crews · [简体中文](presets-and-crews.zh-CN.md)

# Save a crew, choose who joins each task

**Two roles are saved together. Only one is needed this time.** In the [Atlas recording](atlas-review.md), the requirements were already clear. The developer asked only the Search Reviewer to check the results independently.

<p align="center">
  <img src="../../assets/diagrams/roles-en.png" alt="The Catalog Review crew contains Requirements Lead and Search Reviewer. This message can use both or just the reviewer.">
</p>

A **preset** saves a role’s responsibilities, checks, and execution preferences. A **crew** groups presets you often use together. Adjusting the members for one request leaves the saved crew intact. For a quick question, you don’t need either.

## Who should take part?

- **Have the lead do the work.** Select a preset in a new conversation and choose **Use on main**.
- **Ask one member for a separate review.** Select a preset and choose **Insert mentions**. Typing a name alone won’t select the agent.
- **Bring in a team.** Choose a saved crew, then keep the whole group or just the roles you need.

After sending, open the member tasks to see who received an assignment. Saving a crew or inserting a mention doesn’t start a task.

<details>
<summary>Set up the reviewer and crew from the example</summary>

1. Open **Presets & Crew** beside the attachment button and select **New preset**. Name it **Search Reviewer** and choose **Current project only**.
2. Describe the role and its checks. For example: “Check results against the active filter. For the first mismatch, report the page, title, expected subject, and actual subject.”
3. Confirm the provider, model, and execution preferences. Save the role. To reuse the pair, select **Requirements Lead** and **Search Reviewer**, then choose **Save as new Crew**.

![Saving Catalog Review in Atlas with two selected presets. Saving does not start a task.](../../assets/screenshots/crew-en.png)

If a crew includes a project-only preset, the whole crew stays in that project. Reselect missing presets. A new preset with the same name won’t replace the old reference.

</details>

For a review, choose [read-only access](../trust/data-and-permissions.md) in the conversation. Writing “do not edit” in a role description doesn’t set permissions.
