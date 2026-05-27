# Personal Knowledge Compass

English: A Codex Skill that turns local knowledge assets into an AI collaboration map, knowledge-base plan, and shareable personal profile.

把散落在电脑里的项目、资料、笔记和目标，整理成一份 AI 协作地图、个人知识库结构、职业成长计划，以及可分享的 MBTI 风格个人画像。

这个仓库包含一个 Codex Skill：`personal-knowledge-compass`。

## 它能做什么

- 安全盘点本地文件：默认只看文件名、类型、大小、修改时间，不读取全文。
- 找出知识资产：项目、课程资料、PDF、录音、截图、代码、笔记。
- 生成 AI 协作计划：告诉你 Codex 可以长期帮你做什么。
- 规划知识库：适合沉淀到 Feishu/Lark、Obsidian、Notion 或 Markdown。
- 生成人设画像：基于证据输出学习方式、职业方向、AI 协作方式。
- 加入 MBTI 社交层：生成适合分享的 MBTI 风格个人画像卡片。

## 适合谁

- 想整理个人知识库的人。
- 想让 AI 长期参与项目、学习、写作、研究和规划的人。
- 想把自己的文件、项目和目标变成一份成长地图的人。
- 想做自媒体分享、社群裂变、个人 IP 画像的人。

## 安装

把 `skill/personal-knowledge-compass` 复制到你的 Codex skills 目录：

```powershell
Copy-Item -Recurse .\skill\personal-knowledge-compass "$env:USERPROFILE\.codex\skills\personal-knowledge-compass"
```

如果已经存在旧版本，先备份再覆盖。

也可以直接运行安装脚本：

```powershell
.\scripts\Install-Local.ps1
```

## 最快使用方式

在 Codex 里输入：

```text
Use $personal-knowledge-compass to scan this folder safely:
D:\your-folder

Please produce:
1. a knowledge asset summary
2. what Codex can help me do
3. a 7-day and 30-day collaboration plan
4. an evidence-based personal profile
5. an optional MBTI-style share card

Privacy level: local-only draft. Do not upload anything.
```

## 用示例目录试跑

这个仓库自带一个示例目录：

```powershell
python .\skill\personal-knowledge-compass\scripts\inventory_files.py .\examples\sample-workspace --format markdown
```

你会得到一个只包含元数据的文件清单。它不会读取文件正文，也不会上传文件。

也可以直接运行：

```powershell
.\scripts\Test-Sample.ps1
```

然后把输出交给 Codex：

```text
Use $personal-knowledge-compass on the inventory below.
Create a public-safe demo report and MBTI-style share card.
```

更多提示词见：[prompts/quickstart-prompts.md](prompts/quickstart-prompts.md)。

面向小白用户的完整提示词见：[docs/user-prompts.zh-CN.md](docs/user-prompts.zh-CN.md)。

视频展示脚本见：[docs/video-demo-script.zh-CN.md](docs/video-demo-script.zh-CN.md)。

## 输出长什么样

一次完整运行通常输出：

- 扫描范围和隐私级别
- 知识资产摘要
- AI 可以帮你完成的事项
- 7 天 / 30 天 / 90 天协作计划
- 知识库结构建议
- 用户画像和职业分析
- MBTI 风格社交画像
- 可发朋友圈、小红书、社群或 GitHub 的分享文案

## 隐私原则

默认不要直接读取或上传所有文件内容。先扫元数据，再选择最有价值、最安全的文件深入分析。

不要发布：

- API key、token、密码、授权文件
- 身份证、合同、聊天记录、客户资料
- 本地绝对路径
- 未确认可公开的公司、学校、项目私密资料

MBTI 只作为社交表达和自我反思工具，不作为心理诊断、招聘判断或人生结论。

## 推荐传播语

> 我让 AI 扫描了自己的知识资产，它帮我生成了一份个人知识罗盘：我正在积累什么、AI 能怎么长期帮我、下一步该做什么，以及一张 MBTI 风格的 AI 协作画像卡。

发布文案模板见：[docs/social-release-post.zh-CN.md](docs/social-release-post.zh-CN.md)。
