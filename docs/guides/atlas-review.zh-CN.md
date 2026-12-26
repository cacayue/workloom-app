[Workloom](../../README.zh-CN.md) / 桌面实录 · [English](atlas-review.md)

# 20 秒实录：独立复核

**任务：** 读者翻页后，书目是否仍符合选中的分类？这次只检查，不修复。

以下是 Linux 桌面版上的一次真实协作，只有一位主 Agent 和一位复核成员，全程使用只读权限。Atlas 是虚构书目项目。无需安装 Workloom，你也能核对这次结论。

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../assets/screenshots/insights-zh.png">
  <img src="../../assets/demos/atlas-zh.gif" width="100%" alt="主 Agent 请一位成员只读复核虚构书目。成员在第二页发现历史类图书《Keeping Time》，主 Agent 对照要求后采纳了这条发现。">
</picture>

## 先看两份输入

- [Search.md · 验收条件](../../examples/atlas/Search.md)：翻页后保留筛选条件；更换分类时回到第一页。
- [Results.md · 两页原始样本](../../examples/atlas/Results.md)：当前选中 Design（设计），每条结果列出页码、书名和分类。

## 请一位成员独立检查

开发者从预设列表选中 **Search Reviewer（搜索复核）**，插入本条消息，确认本次权限为**只读**。仅在文字里输入名字不能替代选择操作。

本次请求的中文译文：

> 翻到第二页后，设计类筛选还生效吗？请委派搜索复核成员做一次只读检查，再把发现与需求对照。只使用 Atlas 里的 Search.md 和 Results.md。请用简短的英文纯文本给出结论和依据。

主 Agent 核对需求，并派出一名成员。打开成员任务，就能并排查看双方的判断。下图切换到中文界面，保留了原始英文请求和答复。

![左侧主对话和右侧复核成员都指出第二页混入历史类图书。右侧同时显示已采纳、验收未确认。](../../assets/screenshots/report-zh.png)

## 自己核对结果

- **第一页通过。** 选中「设计」后，10 本书都属于设计类。
- **第二页未通过。** 《Letter by Letter》属于设计类，《Keeping Time》却属于历史类。

**复核任务完成了，筛选功能却没有通过验收。** 主 Agent 采纳的是问题判断。这次复核没有可用的单轮差异基线；结束后另用 Git 检查了示例项目，工作区没有改动。

两页静态样本无法说明出错原因，也不能证明切换分类会回到第一页。下一步可以在第二页切换分类，观察页码是否重置。这是另一项检查。

## 在哪里看分工和结果？

第一张图展示如何把两种角色存成团队。这次只请了其中的「搜索复核」，请求权限为只读。打开成员任务可以核对原话和证据，「对话洞察」则显示执行摘要和用量。点击图片可看完整界面。

<p align="center">
  <a href="../../assets/screenshots/crew-zh.png">
    <picture>
      <source media="(max-width: 640px)" srcset="../../assets/showcase/compact-crew-zh.png">
      <img src="../../assets/showcase/feature-crew-zh.png" width="32%" alt="挑选成员：请一人复核，或让整组参与。查看团队配置原图。">
    </picture>
  </a>
  <a href="../../assets/screenshots/access-zh.png">
    <picture>
      <source media="(max-width: 640px)" srcset="../../assets/showcase/compact-access-zh.png">
      <img src="../../assets/showcase/feature-access-zh.png" width="32%" alt="设置权限：本次只读，不改项目文件。查看权限菜单原图。">
    </picture>
  </a>
  <a href="../../assets/screenshots/insights-zh.png">
    <picture>
      <source media="(max-width: 640px)" srcset="../../assets/showcase/compact-insights-zh.png">
      <img src="../../assets/showcase/feature-insights-zh.png" width="32%" alt="查看结果：回看结论和上下文用量。查看对话洞察原图。">
    </picture>
  </a>
</p>

[观看 20 秒实录](../../assets/demos/atlas-zh.gif) · [配置复核角色](presets-and-crews.zh-CN.md) · [了解权限](../trust/data-and-permissions.zh-CN.md)
