[<img src="assets/brand/workloom.png" width="18" alt=""> Workloom](README.zh-CN.md) / 产品路线图 · [English](ROADMAP.md)

# 从草图到下一次迭代

我们想让一个开发者带着 AI 团队长期打磨一款产品。你定目标、选方案、验收成果。Agent 查找依据、提出方案、分工实现、相互复核。即使换了成员，团队也能分清哪些决定仍然适用，哪些需要重新讨论。

## 目标体验：三个月后，给搜索页做手机版

> 「让读者单手就能切换分类，别再让筛选条件翻页就丢。」

以 [Atlas 书目项目](examples/atlas/Search.md)为例，设想你把这条新需求交给 Workloom。

### 项目记忆：接着上次的决定做

<img align="right" width="76" src="assets/showcase/memory.png" alt="记忆手册">

新加入的 Agent 从上次的复核记录找到原始需求，指出两条容易混淆的规则：**翻页时保留分类，换分类时回到第一页**。你可以打开出处，与当前需求核对。如果规则变了，就修订旧结论，让下一次任务也能看到更正和适用条件。

### UI/UX 设计画布：把意见落在具体位置

<img align="right" width="76" src="assets/showcase/design.png" alt="画板与指针">

从原对话切到画布，并排看「顶部标签」和「底部抽屉」两个方案。圈出拇指够不到的按钮，批注「移到右下角」，再看改稿。你确认后，开发 Agent 拿到这版设计和选择它的理由。实现后，你可以对照定稿检查实际界面。

### 研发工作台：看清哪些事需要你决定

<img align="right" width="76" src="assets/showcase/workbench.png" alt="终端与验收标记">

你把界面、筛选逻辑和独立复核分给不同成员。工作台把需要你决定的问题和待验收的结果放在一起。即使界面与定稿一致，只要第二页还混着其他分类的书，你就可以对照原始要求退回修改。

下一次改搜索页，新成员就能查到这次确认的规则、设计取舍和复核结果。

## 接下来怎么走

- **下一步：项目知识与记忆。** 先让同一项目里的新对话能找到上一次纠正，核对原文，再决定是否沿用。更长远的目标是能从项目规则追到受影响的代码。
- **后续：研发工作台与 UI/UX 设计画布。** 工作台按需启用，简单问题仍可直接对话。确认设计只决定按哪版开发，实际功能还要另行验收。

## 当前阶段：先让协作过程看得清

内部开发版已经支持项目对话、权限选择、[角色与团队](docs/guides/presets-and-crews.zh-CN.md)以及独立复核。我们正在验证能否从原消息查清：任务停在哪一步、当时用了哪些上下文、主 Agent 采纳了哪些成员结论。不同服务商能提供的记录仍有差异。

[20 秒实录](docs/guides/atlas-review.zh-CN.md)展示了一次只读复核。上面的改版场景仍在规划中，暂无公开下载或发布日期。

[产品架构](docs/product/architecture.zh-CN.md) · [数据与权限](docs/trust/data-and-permissions.zh-CN.md) · [用虚构示例分享你的使用场景](https://github.com/cacayue/workloom-app/issues/new?template=workflow.yml) · [公开反馈须知](SUPPORT.md)
