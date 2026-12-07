# 投料区字段约定

这个目录里的每个 `.md` 是一条本机部署记录。由 `genlab-inbox` MCP 写入，
在 Demonotes「部署记录」视图里审阅、编辑、标状态。

## frontmatter 字段

```yaml
---
title: 一句话标题
date: 2026-12-05
summary: 80 字内摘要
tags: 标签1, 标签2
status: inbox          # inbox / reviewed / published
source_type: text      # link / text / file
source_url:
board: 踩坑             # 总览/软件/MCP/模型/助手/工作流/踩坑/目录
origin: workbuddy       # 写入方
---
```

## 写作口径

重点记**实际使用过程**：怎么配置的、跑起来到底怎么样、哪里不好用、
根因是什么、建议怎么改。不是单纯罗列"用没用过"。

## 索引

`.index.sqlite` 是派生的标签/状态索引，MCP 自动维护，别手动改。
改了 md 后 MCP 下次读取会自动比对哈希并重建。
