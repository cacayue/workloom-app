[Workloom](../../README.md) / Data and permissions · [简体中文](data-and-permissions.zh-CN.md)

# Before you connect a project

**Workloom runs on your device. A model provider may process data elsewhere.** If your project restricts external processing or sets retention requirements, check the provider’s terms and account settings first.

## Who receives what?

- **On your device.** Workloom stores settings, drafts, project and conversation records, task activity, and copies of attachments. Project files and Git changes stay in their working directories.
- **Providers.** The service you select may receive your request, relevant conversation history, attachments, file contents, and tool output. Session retention depends on the provider and your account.
- **Teammates.** A delegated agent can receive the assignment and supporting material. It may use a different provider. Check the recipient and material before delegating.

## Who can edit files?

**Read-only access limits changes. It does not mean offline.** Agents can still read files within their scope. For a review, check the project, branch, and access mode for this request. Confirm that the provider supports the restrictions.

<details>
<summary>How do I check access for this request?</summary>

Look for the checkmark in the access menu beside the message. In this example, the default is **Full access** but the current request uses **Read only**.

![Read only is checked for this request. Full access is marked as the default.](../../assets/screenshots/access-en.png)

</details>

- **Roles and approvals.** A role can’t expand permissions. A teammate’s work must stay within the lead’s authorized scope. Approval rules vary by provider. Full access may allow edits without prompting. Check the agent, action, and target before approving.
- **Separate worktrees.** Worktrees separate edits, not secrets. A new worktree starts from committed content and excludes uncommitted changes in your current directory. Review the diff and test results before merging.

## What happens when I leave, stop, or archive?

- **Closing the window or losing the connection can leave tasks running.** When you reconnect, check the original message and task status before retrying.
- **To stop all work, check the lead and each active member.** Stopping the lead may leave a member running. Stopping a task does not undo changes already made.
- **Archiving removes a conversation from the active list without deleting it.** Deleting local material does not guarantee that providers delete their copies.

[GitHub issues](../../SUPPORT.md) are public. [Keep sensitive information out of reports](../../SECURITY.md).
