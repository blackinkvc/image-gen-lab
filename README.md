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

## AI 笔记怎么进来（`content/_ai_notes/`）

`ai-notes.html` 的 02 列表与 03 未完成清单**由 md 登记**，不再靠手改 HTML。
md 放进 `content/_ai_notes/_drop/`，跑一次同步：

```bash
python tools/notes_sync.py all          # 收料 + 登记 + 生成详情页
python tools/notes_sync.py status       # 只体检：待收 / 未登记 / 未完成几项
python tools/notes_sync.py todo list    # 未完成清单（--json 给机器读）
python tools/notes_sync.py publish "说明"   # 提交并推 main
```

Windows 上双击 `tools\sync-notes.cmd` 等价于 `all`；`tools\sync-notes.cmd publish "说明"` 直接发。

**从 Cherry 拖进来**（`笔记收料员` 助手，MCP `genlab-notes`）：

```bash
python tools/notes_sync.py drop --path <路径或 uuid.md> [--project X --tags "a,b"]
python tools/notes_sync.py drop --latest            # 拿不到路径时：取 Cherry 附件里最新的 md
```

`drop` 只接受路径，**不接受正文**——正文由脚本从磁盘读，落盘后算 sha256 与源文件比对，
返回 `intact: true` 才算收好。正文一致时重复拖入自动跳过，不产生重复笔记。
Cherry 把拖入的文件改名成 `<uuid>.md` 存在 `%APPDATA%\CherryStudio\Data\Files`，
所以标题必须写在 md 的 frontmatter `title` 里（uuid 不当标题、正文首句也不当标题）。

约定三条：

- **事实源是 md**，页面是派生产物；`content/_ai_notes/.synced.json` 记 md ↔ 页面，防止重复登记、保护手写的详情页。
- **尾巴**写在正文里带「还没 / 未完成 / 待办」字样的那一节，下面放三列表格 `类型 | 没做完的事 | 卡在哪 / 下一步`，类型只认 `待测`/`待补`/`改进`。同步时抽进 03 节。
- **不删行**：关掉一项是给行加 `is-done`、标签换 `已完成` 并写日期；编号每次同步重排，已关的行留着。
- **分类只读 frontmatter**：`project` 与 `tags` 直接变成项目列、标签列与筛选项，脚本不解析正文猜主题；
  改了 tags 再跑一次同步，那一行原地重画（手写过的 03 节尾巴不动）。缺 project/tags 时会在日志里列「! 缺分类」，不默认编一个。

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
