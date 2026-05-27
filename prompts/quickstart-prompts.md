# Quickstart Prompts

## 1. 本地安全扫描

```text
Use $personal-knowledge-compass to safely scan this folder:
<folder path>

Only inventory metadata first. Do not read full file contents unless you explain why.

Please output:
1. knowledge asset summary
2. sensitive-looking files to avoid
3. what Codex can help me do
4. 7-day collaboration plan
5. 30-day collaboration plan
```

## 2. 生成个人知识罗盘

```text
Use $personal-knowledge-compass to build my Personal Knowledge Compass.

Inputs:
- folder inventory: <paste inventory or path>
- my current goal: <your goal>
- my preferred MBTI or unknown: <type or unknown>

Outputs:
1. evidence-based strengths
2. current bottlenecks
3. AI collaboration style
4. career/project direction
5. knowledge-base structure
6. MBTI-style share card
```

## 3. 适合公开分享的版本

```text
Use $personal-knowledge-compass to turn this private report into a public-safe share version.

Requirements:
- remove local paths
- remove private names and secrets
- keep the result short and memorable
- include an MBTI-style persona card
- include a 30-day mission
- make it suitable for Xiaohongshu, WeChat, GitHub, or a community post
```

## 4. 飞书知识库沉淀

```text
Use $personal-knowledge-compass and $feishu-knowledge-curation.

Turn this inventory and analysis into a Feishu knowledge-base structure.
Draft locally first. Then, if Feishu access is available, create or update the target document/wiki node and verify it by reading it back.
```

## 5. GitHub Demo Prompt

```text
Use $personal-knowledge-compass on ./examples/sample-workspace.
Inventory the files safely, identify knowledge assets, create a collaboration plan,
generate an evidence-based profile, and produce a public share card with no private data.
```

