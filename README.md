# Workloom

[简体中文](README.zh-CN.md) · [Share a workflow](https://github.com/cacayue/workloom-app/issues/new)

**A desktop workspace for developers who work with AI agents.** Set a goal, divide the work, and review the changes and checks together.

![Illustrated workflow: define which orders to export, split implementation and testing, then review the CSV.](assets/workflow.gif)

*Illustrative workflow, not a screen recording.*

## One request, two different jobs

> Add a CSV export for the orders I’m looking at.

The tricky part is “the orders I’m looking at.” Does that mean the current page, every matching order, or the whole database?

1. **Agree on scope.** Export every order matching the active filters, across all pages.
2. **Split the work.** Ask one agent to implement the export and another to check pagination, empty results, and values containing commas.
3. **Review the evidence.** Open the CSV next to the test results. If 23 orders match and the page shows 10, the file should contain 23 data rows.

Workloom is designed to keep that decision connected to the work it affects, even when you pick the task up the next day.

## Availability

Workloom is in private development. This repository is for product information and feedback. The application is closed source, and there is no public download here yet.

## What slows you down?

[Open an issue](https://github.com/cacayue/workloom-app/issues/new) with a task you tried, where the handoff broke down, and what you wanted to see before accepting the result. Use a fictional example: issues are public.
