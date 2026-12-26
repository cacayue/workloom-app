<p align="center">
  <img src="assets/brand/workloom.png" width="72" height="72" alt="">
</p>

<h1 align="center">Workloom</h1>

<p align="center"><strong>面向软件开发者的 AI Agent 桌面工作台</strong><br>
从一段对话开始，需要时再分工。<br>
核对成果与依据，由你决定是否采纳。</p>
<p align="center">
  <a href="README.md">English</a> ·
  <a href="docs/product/architecture.zh-CN.md">产品架构</a> ·
  <a href="docs/trust/data-and-permissions.zh-CN.md">数据与权限</a> ·
  <a href="docs/faq.zh-CN.md">常见问题</a>
</p>

<p align="center"><em>闭源应用 · 内部开发中，暂未开放下载</em></p>

## 在原对话里跟进一次独立复核

开发者请一位成员复核书目筛选功能。第一页的 10 本书都属于「设计」类，翻到第二页呢？

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="assets/screenshots/report-zh.png">
  <img src="assets/demos/atlas-zh.gif" width="100%" alt="开发者以只读方式点名一位复核成员。成员在第二页发现历史类图书，主 Agent 核对后采纳了这条发现。">
</picture>

*20 秒桌面实录节选，使用虚构书目。* [查看静态截图与原始样本](docs/guides/atlas-review.zh-CN.md)

复核成员在第二页发现了历史类图书 **《Keeping Time》**。主 Agent 对照需求后采纳了这条发现。**复核已完成，筛选功能却没有通过验收。** 这次检查没有修改文件。

## 从提问到交付

- **选择工作区。** 可以直接提问，在已有项目目录里工作，或用独立的 Git 工作树隔开不同任务的修改。
- **复用角色。** 把常用职责和模型偏好保存为[角色预设](docs/guides/presets-and-crews.zh-CN.md)。下次可以选用整组成员，也可以只请其中一位复核。
- **把握执行范围。** 发送前核对服务商和权限，执行中处理提问和审批，结束后对照成员报告和实际改动，再决定是否接受结果。

<details>
<summary>展开工作台全景：项目、对话与上下文用量</summary>

![左侧是 Atlas 项目，中间是复核对话，右侧是对话洞察。](assets/screenshots/insights-zh.png)

</details>

[产品方向](ROADMAP.md) · [数据去向与服务商权限](docs/trust/data-and-permissions.zh-CN.md)

## 说说你遇到过的交接难题

你曾把什么任务交给 Agent？验收前，还想看到哪些证据？欢迎[用虚构例子分享场景](https://github.com/cacayue/workloom-app/issues/new?template=workflow.yml)，或[查看反馈指南](SUPPORT.md)。

**Issues 公开可见。** [请勿披露敏感内容。](SECURITY.md)
