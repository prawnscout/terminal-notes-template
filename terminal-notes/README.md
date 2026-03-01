# Terminal Notes

本项目是一个本地优先、极简复古终端风格的 Hugo 博客站点。

## 脚本说明

脚本放在 `scripts/` 目录，用于管理 Hugo 本地服务。

- `scripts/hugo-restart.sh`
  - 先停止已有的 `hugo server` 进程，再以 `--bind 0.0.0.0` 重新启动
  - 日志输出到 `/tmp/hugo-terminal-notes.log`

- `scripts/hugo-status.sh`
  - 查看 Hugo 服务是否正在运行

- `scripts/hugo-stop.sh`
  - 停止 Hugo 服务

使用方式：

```bash
./scripts/hugo-restart.sh
./scripts/hugo-status.sh
./scripts/hugo-stop.sh
```

## 新建文章规范

### 文章放置目录

文章放在：`content/posts/`

新建文章示例：

```bash
hugo new posts/your-title.md
```

### Front Matter 格式

每篇文章必须在文件顶部写 `front matter`（YAML 格式）。最小可用示例：

```yaml
---
title: "标题"
date: 2026-03-01
categories: ["分类1", "分类2"]
tags: ["标签1", "标签2"]
---
```

说明：

- `title`：文章标题
- `date`：发布日期（格式 `YYYY-MM-DD`）
- `categories`：分类数组
- `tags`：标签数组

正文内容写在 `---` 之后，使用标准 Markdown。

### 分类与标签

- 分类页面：`/categories/`
- 标签页面：`/tags/`

分类与标签会根据 `categories` / `tags` 字段自动生成。
