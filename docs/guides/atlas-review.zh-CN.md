[Workloom](../../README.zh-CN.md) / 桌面实录 · [English](atlas-review.md)

# 20 秒实录：独立复核

**复核已完成，筛选功能未通过验收。** 一位成员发现第二页混入了其他分类的书。主 Agent 核对需求后采纳了这条发现。全程未改文件。

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="../../assets/screenshots/insights-zh.png">
  <img src="../../assets/demos/atlas-zh.gif" width="100%" alt="主 Agent 请一位成员只读复核虚构书目。成员在第二页发现历史类图书《Keeping Time》，主 Agent 对照要求后采纳了这条发现。">
</picture>

主 Agent 和一位成员在 Linux 开发版中只读检查虚构书目 Atlas。[单独播放录屏](../../assets/demos/atlas-zh.gif)

## 你也可以核对这条结论

[验收条件](../../examples/atlas/Search.md)要求翻页后仍保留所选分类。[两页样本](../../examples/atlas/Results.md)选中了「设计」：第一页 10 本书全部符合，第二页的《Keeping Time》却属于历史类。

样本能证明结果不符，不能说明出错原因，也无法验证切换分类时页码是否重置。

<details>
<summary>查看主 Agent 和复核成员的原始答复</summary>

左侧是主对话，右侧是成员任务。两边都指出了同一本书。中文界面保留了原始英文请求和答复。

![左侧主对话和右侧复核成员都指出第二页混入历史类图书。右侧同时显示已采纳、验收未确认。](../../assets/screenshots/report-zh.png)

</details>

<details>
<summary>这次怎样委派？查看指令和交接示意</summary>

开发者从[角色预设](presets-and-crews.zh-CN.md)中选择「搜索复核」，插入消息，确认本次[权限为只读](../trust/data-and-permissions.zh-CN.md)。请求的中文译文如下：

> 翻到第二页后，设计类筛选还生效吗？请委派搜索复核成员做一次只读检查，再把发现与需求对照。只使用 Atlas 里的 Search.md 和 Results.md。请用简短的英文纯文本给出结论和依据。

录屏止于复核结论。下图最后的“先不修改，等待确认”是开发者可以做出的选择，未在本次实录中执行。

![主 Agent 请成员只读复核第二页。成员发现设计类结果中混入了一本历史类图书。主 Agent 核对后反馈给开发者，开发者可以选择暂缓修改。](../../assets/diagrams/handoff-zh.png)

Workloom 无法单独对比这轮任务前后的文件差异。复核结束后，我们另用 Git 检查了示例项目，工作区没有改动。

</details>
