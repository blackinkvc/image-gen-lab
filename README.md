# image-gen-lab（EVO-X2 部署记录站）

**在线站点：<https://blackinkvc.github.io/image-gen-lab/>**
（GitHub Pages，推送到 `main` 后自动重建；EVO-X2 `127.0.0.1:7700` 的 Demonotes 只是预览工具，不是线上站。）

> 2026-12-05 起主题变更：原为「EVO-X2 生图方案实验档案站」，11-23 一度归档；
> 现复活为**EVO-X2 本地部署运用情况**的记录站——记这台机器上装了什么、
> 怎么配的、实际跑起来好不好用、踩过什么坑、该怎么改。
> 历史生图档案的提交仍在 git 历史里，可回溯。

## 它是干什么的

这台机器有一整套本地 AI 工具链：LM Studio + Cherry Studio + 多个 MCP +
ComfyUI + Demonotes + zlib + 各种助手/Agent。配置散在数据库、脚本、
快捷方式里，时间一长就记不清「当初为什么这么配、哪里不好用」。

本仓库用一套固定工作流把实况沉淀下来：

```
本对话 / Cherry 助手  ──写入──>  content/_deploy_inbox/*.md
                                        │
                                        ▼
                          Demonotes「部署记录」视图
                          （可视化看 / 手动改 / 标状态）
                                        │
                                        ▼
                              你确认后 git push 到本仓库
```

## 记录分类（board）

| 类别 | 记什么 |
| --- | --- |
| 总览 | 整条工具链的全景与版本状态 |
| 软件 | 装了哪些软件、版本、路径、升级状态 |
| MCP | 每个 MCP 的 command/args/env、实测工具数、依赖检查 |
| 模型 | LM Studio / ComfyUI 里挂了哪些模型、上下文、显存 |
| 助手 | Cherry 的 assistant / Agent 配置与模型绑定 |
| 工作流 | 各套流程怎么串的、接口在哪 |
| 踩坑 | 实际使用中暴露的问题、根因、解法建议 |
| 目录 | 关键路径、数据目录、备份位置 |

## 状态流

- `inbox` — 新写入，还没看
- `reviewed` — 你已在 Demonotes 里看过 / 改过
- `published` — 已确认，可以 push

## 目录结构

```
content/_deploy_inbox/   投料区：每条记录一个 .md（带 frontmatter）
  README.md              投料区字段约定（不参与记录列表）
  .index.sqlite          genlab-inbox MCP 维护的派生索引（.gitignore 排除）

cases/                   案例归档：原样保存的整站快照，可独立浏览
  2026-11-image-pipelines/   2026-11 生图方案实验档案站（7 套管线详情 + 横评 + 图墙）
```

事实源是投料区里的 `.md` 真文件；SQLite 索引随时可从 md 重建。

## 相关组件

- **写入 MCP**：`%USERPROFILE%\AI\genlab-inbox\server.py`（stdio，7 个工具）
- **可视化**：改造版 Demonotes（`D:\GitHub\demonotes`），「部署记录」入口
- **投料区**：`D:\GitHub\image-gen-lab\content\_deploy_inbox`

详见投料区里的实际记录。
