---
name: hugo-manual-post
description: 将对话总结手动发布到本地 Hugo 博客（terminal-notes）。当用户明确要求“把这段总结发到博客/发布成文章/生成 Hugo 文章”时使用。负责把输入整理成中文博文、生成合规 front matter（title/date/categories/tags）、写入 content/posts/，并可按需重启 Hugo 预览服务。
---

# Hugo Manual Post

## 工作流

1. 收集发布素材
   - 优先使用用户当前消息中的总结内容。
   - 若内容分散在多轮对话，先提炼成 3-7 条要点，再生成正文。
   - 若用户给了标题/分类/标签，优先采用；否则自动生成。

2. 生成文章文件
   - 在仓库 `/home/chen/terminal-notes` 下创建文章。
   - 使用脚本生成 Markdown：
     - `python3 scripts/create_hugo_post.py --body-file <path>`
     - 可选：`--title` `--column` `--categories` `--tags` `--slug`。
   - 文章路径固定为 `content/posts/<date>-<slug>.md`。
   - 规则：每篇文章只允许 **1 个分类**（categories 仅保留第一个）；tags 可多个。

3. 与用户确认结果
   - 回传：文章标题、文件路径、分类标签。
   - 若用户要求“立刻可访问”，再执行 `./scripts/hugo-restart.sh`。

## 默认写作规范

- 语言：简体中文。
- 风格：简洁、可复盘，避免空话。
- 正文建议结构：
  1) 背景
  2) 关键过程/结论
  3) 下一步（可选）
- 当内容偏技术时，保留命令、路径、关键报错原文。

## 固定栏目（推荐）

支持三类固定栏目（column）：

1. `对话随记`
   - 默认分类：`["对话随记"]`
   - 默认标签：`["openclaw", "hugo", "notes"]`
   - 适用：对话总结、阶段复盘、日常更新

2. `技术排障`
   - 默认分类：`["技术排障"]`
   - 默认标签：`["openclaw", "hugo", "debug"]`
   - 适用：故障处理、定位过程、修复结论

3. `灵感碎片`
   - 默认分类：`["灵感碎片"]`
   - 默认标签：`["openclaw", "hugo", "ideas"]`
   - 适用：短想法、观点草稿、未来计划

若未指定栏目，则回退：
- 分类：`["对话总结"]`
- 标签：`["openclaw", "hugo"]`

## 参数约定

- 分类：仅允许 1 个（若用户给多个，取第一个）
- 标签：允许多个
- 日期格式：`YYYY-MM-DDTHH:MM:00+08:00`（精确到时分）
- slug 规则：
  - 优先用用户给定 slug
  - 否则由标题转小写 kebab-case
  - 若标题是中文或无法转写，使用 `post-<unix_ts>`

## 资源

### scripts/

- `scripts/create_hugo_post.py`：根据输入文本生成标准 Hugo 文章并写入 `content/posts/`。

### references/

- `references/template.md`：默认文章模板与字段说明。
