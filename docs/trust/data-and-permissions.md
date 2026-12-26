[Workloom](../../README.md) / Data and permissions · [简体中文](data-and-permissions.zh-CN.md)

# Before you connect a project

**A desktop app can still use an online model.** Workloom organizes your workspace on your machine. The provider you choose can process prompts and project material outside that machine. For a first look, use a folder with fictional data, such as the [Atlas sample](../../examples/atlas/Results.md).

## What information goes where?

| Where | What to consider |
| --- | --- |
| On your device | Workloom stores settings, drafts, project and conversation records, task activity and copies of attachments. Your project files and Git changes remain in their working directories. |
| With the selected provider | Your request, relevant conversation history, attachments, file contents and tool output may be processed by the provider. Its own session history, data handling and billing depend on the service and account you use. |
| With a collaborating agent | The assignment and supporting material can reach another agent, potentially using a different provider. Check who will handle the work and what the assignment includes. |
| On GitHub | Issues, titles, comments and attachments are public. Never post private code, raw logs, account information, keys or vulnerability details. |

Archiving moves a conversation out of your active list. **It does not erase it.** Do not assume that deleting local material also deletes a provider’s records. If your project restricts external processing or requires a particular retention policy, confirm those conditions before connecting it.

## Choose the access you need

For a review, check the project and branch, then select **Read only** beside the message. In this separate setup example, the default is **Full access**, but the checkmark for this request is next to **Read only**.

![Workloom access menu with Read only selected for this request and Full access shown as the default.](../../assets/screenshots/access-en.png)

- **Read only** limits changes. It does not mean offline, and it does not hide the contents of files the agent can read.
- **Approval modes** vary by provider. Check who is asked to approve and which actions can run without prompting. Full access can allow changes without a prompt.
- **A role cannot grant permission.** When a member is delegated work, its permissions cannot exceed the parent’s allowed scope. The provider must support the requested restrictions.
- **A separate worktree** separates edits, not secrets. Review its changes before bringing them back into your branch.

## While work is running

Check the requesting member, operation and target before approving. Decline unexpected requests. To stop all work, check the main conversation **and** each active member: stopping the main run does not necessarily cancel its members. A stopped run may already have made changes.

[Provider and cost questions](../faq.md) · [Safe public feedback](../../SUPPORT.md) · [Security notice](../../SECURITY.md)
