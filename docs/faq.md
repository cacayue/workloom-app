[Workloom](../README.md) / FAQ · [简体中文](faq.zh-CN.md)

# Frequently asked questions

## Can I download Workloom?

Not yet. Workloom is a closed-source desktop application in private development. This repository contains public guides, a sample project and demonstrations. GitHub’s **Download ZIP** downloads those materials, not the app. There is no public price or release date.

The [walkthrough](guides/atlas-review.md) uses a Linux desktop build. It does not establish a public support list for Linux, macOS or Windows.

## Which features on the homepage work today?

The private build supports project conversations, reusable roles, delegation, and independent checks. Saving a conversation doesn't mean a new agent can find a past decision. **Project memory** is the next priority. The **engineering workbench** and **UI/UX design canvas** are longer-term plans. [See the roadmap](../ROADMAP.md)

## Is Workloom another AI model?

No. It provides a workspace for conversations, projects, permissions and collaboration. A provider supplies the agent and available models. The review uses Codex. The development build also includes Pi and Antigravity connections. Availability and features vary with the installed tool, account and access mode.

## Can I use an existing provider account? What will it cost?

A configured provider may use an existing sign-in. In **Settings → Providers**, check the selected instance, model and permission mode before sending. Being signed in does not guarantee a model is available.

Provider usage may count against your subscription or incur separate charges. Workloom can display reported or estimated usage. A missing figure does not mean the run was free. Use your provider’s account for billing information.

## Do I need to create a team?

No. Start with a direct question. Use a [preset or crew](guides/presets-and-crews.md) when a responsibility repeats. Mentioning a role is a request; check the member task to see whether it started.

## Can a reviewer edit my code?

Check the permission mode, not the role name. Request read-only access for a review. Check the provider and any material you share, too: [read-only does not mean offline](trust/data-and-permissions.md).

## What happens if I close the window or lose the connection?

Closing the desktop window can leave work running. To stop a task, check the main agent and its members separately. After reconnecting, inspect the original message and task status before retrying. An absent reply does not prove that a request was never received.

## How do I decide whether a task is finished?

Check the result against the question you asked. When edits were requested, inspect the correct directory, changes and test results. In the [Atlas review](guides/atlas-review.md), the agents finished the check but identified a failing requirement. No fix was requested.

[Product roadmap](../ROADMAP.md) · [Ask a question or suggest a workflow](../SUPPORT.md)
