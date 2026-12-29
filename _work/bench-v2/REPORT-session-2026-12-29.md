# 本对话框报告：genlab 榜单改版与评测体系 v2 重做

日期：2026-12-26 → 2026-12-29（提交与上线集中在 12-29）
仓库：`blackinkvc/image-gen-lab`（`genlab/` worktree，分支 `ship/2026-12-29-bench-v2`）
线上：https://blackinkvc.github.io/image-gen-lab/

---

## 一、对话主线（按发生顺序）

| # | 用户诉求 | 做的事 | 落点 |
|---|---|---|---|
| 1 | 参考 LMArena、Higgsfield 给出改版建议 | 对比两站与 genlab：榜单呈现、帕累托前沿、两两对比、能力维度、配方/样张 | 建议清单 |
| 2 | 解释「帕累托 · 两两对比」 | 帕累托=不吃亏前沿（任一维不差且至少一维更好）；两两对比=逐对胜负矩阵/胜率 | 口头说明 |
| 3 | 先做预览、不动仓库 | 单文件 `genlab-preview.html` | 工作区根目录 |
| 4 | 这些建议都做，原风格保持，「只增不改」 | CSS 追加 `addon-*` 30 行；新增看板/矩阵/用途分区模块 | `assets/site.css` 尾部 + 各页 `<!-- 2026-12-29 增量 -->` 区块 |
| 5 | 新增内容不该全是单独页面，分散到前页合适位置 | 落到 `index.html#addon-board`、`benchmarks.html#addon-pareto`、`deploy-report.html#addon-digest`、`comfyui-pipelines.html#addon-purpose`、`minimax-h3.html#addon-dims`；`board-studio.html` 降为索引 | PR #15 → merge `4f349af` |
| 6 | 审查现有模型测试体系是否科学，参考网上标准 | 逐页读旧榜、旧反思、SPEC；对照 MMLU-Pro / AIME Avg@64 / BFCL v4 / CRAG / LiveBench 2.0 / LMArena Bradley-Terry；算 Wilson CI | 结论：诚实但统计与方法不成立 |
| 7 | 承认旧榜错误，要求四步：写反思报告与修改计划 → 旧数据归到一个报告 → 删旧错数据留新格子 → 开始测新方案 | 见第二节 | PR #16 → merge `613327a` |
| 8 | 归档页要保留原来的数据和表格 | 归档页从 7 张精选表改为四份旧页**整页原文**（15 表、19 折叠块） | PR #17 → merge `10b76a4` |
| 9 | 标题不要提问式，太 AI；旧版资料报告里也要有 | 提问式小节名改陈述式；`deploy-bench-v2.html` 新增 06 / Legacy Data 附录（7 张旧主表 + 旧页入口） | PR #18 → merge `13553b3` |
| 10 | 给新测试计划写 prompt | 自包含执行 prompt | `_work/bench-v2/PROMPT-run-v2.md` |

---

## 二、四步重做（用户第 7 条诉求）

### 1. 反思报告与修改计划：`deploy-bench-v2.html`（DR-20261229-01）

已入 `deploy-report.html` 台账（20 份，时间倒序）。章节：`#verdict` 作废与保留清单 → `#why` 旧榜作废的四类原因 → `#standards` 各基准公开口径 → `#dispose` 旧结论逐条处置（作废/降级/归档/保留）→ `#plan`（04.1 修改项对照 / 04.2 结果必报九项 / 04.3 五道验收关 / 04.4 首轮预算与顺序）→ `#status` 执行状态 → `#legacy-data` 旧版资料附录 → `#links`。

**作废依据（核心四条）**
- 统计：单样本 20 题，Wilson 95% CI 半宽 ±14–20pp；总榜 240 题 ±5.7–6.3pp；旧页写的「±2.9」是 1 个标准误，不是 95% CI。榜上名次差大多落在噪声里。
- 自出题自写判分：无外部复核，无 harness 版本绑定。
- 题源污染：未做时间切分、未做改写探针；few-shot 泄漏未控。
- 变量混排：量化档、微调、思考开关、本地与云端混在同一张榜；生成上限本地 3,072–6,144 / 云端 6,144–16,384 不一致；只跑 1 次、温度 0。

**v1 → v2 修改项**

| 项 | v1 | v2 |
|---|---|---|
| 题源 | 自抽 12 卷（每卷 20 题） | 公开数据集 + 官方 harness 任务 |
| 判分 | 自写提取 / 键值 / 关键词 | 官方 `filter_list` / AST / CRAG 四级 |
| 生成上限 | 3,072–6,144 混用 | AIME 32,768；其余按官方；截断单列 |
| 重复与温度 | 1 次、温度 0 | AIME 多次报 Avg@k 与方差；其余按官方并报 CI |
| 总分 | 12 卷等权均分 | 五基准分列，不给单一总分 |
| 污染 | 未做 | LiveBench 固定 release 切分；改写探针另记 |
| 变量 | 混排 | 固定量化对比；同模型思考开/关单独成组 |
| 来源 | 本地 15 + 云端 10 混榜 | 本地 / 云端分表 |

**九项必报**：基准名 + harness 版本/commit；子集（类别/题量/seed）；max_tokens；采样次数与温度；判分器版本；准确率 + 95% CI；截断率/invalid 率；平均输出 token 与单题耗时；已知妥协。
**五道验收关**：BFCL 冒烟能出原生 `tool_calls`（出不来记「不适用」不记 0）；空响应为 0；MMLU-Pro invalid < 5%；CRAG 20 条人工对照一致率 ≥ 90%；五个 harness 依赖各自独立 venv 可共存。

### 2. 旧数据归到一个报告：`bench-v1-archive.html`

最终形态是**四份旧页整页原文**（脚本 `_work/bench-v2/build_archive_full.py`，源件从 git `4f349af` 导出）：

| 原文块 | 页面 | 表 | 折叠块 |
|---|---|---|---|
| 01 | 旧 `model-test.html`（240 题总榜、12 卷矩阵、测法、历史测试） | 6 | 19 |
| 02 | 旧 `exam-papers.html`（十二张试卷） | 4 | 0 |
| 03 | 旧 `benchmarks.html`（三项标准跑分） | 3 | 0 |
| 04 | 旧 `model-tests.html`（按模型口径） | 2 | 0 |
| 合 | 顶部收录清单表另计 | **15 + 1** | **19** |

处理：每份加「旧页原文 · 已作废」标记；去筛选按钮与内联脚本；id 加前缀避免冲突；跨页链接改页内锚点；全站旧锚点 `#legacy-board / #legacy-matrix / #legacy-std / #legacy-batch2` 保留。CSS 追加 `.legacy-h1` / `.legacy-doc`。线上 239,938 字节。

### 3. 删旧错数据、留新格子

- `model-test.html` 重写为 v2 新榜：`#status` 状态 kv、`#board` 表 `id="lb-v2"`（13 模型 × 5 基准 = 65 格，全 `—`）、`#protocol` 协议表、`#results` 已填结果、`#legacy` 旧数据入口。
- 候选 13 个：qwen3.5-27b；qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive；gemma-4-26b-a4b-it-heretic；qwen3-30b-a3b-abliterated-erotic-i1；huihui-qwen3.5-35b-a3b-abliterated；qwen3-8b；qwen3.5-4b；qwen3.5-4b-aggressive；deepseek-v4-pro-qwen3.5-9b-uncensored-heretic；huihui-neohorse-1-4b-abliterated；minicpm-v-2_6；muse-glimmer-1.5-30b-unc:q4_k_m；muse-glimmer-1.5-30b-unc:iq2_xxs。排除：llada-8b-instruct、text-embedding-bge-m3、qwen3.5-4b-heretic（权重坏）。
- `benchmarks.html`、`model-tests.html`、`exam-papers.html` 改为「旧版已归档」跳转壳。
- `evo-x2.html#scores` 旧 5 模型标准跑分整块（89.5 / 96.7 / 94.0 …）删除，换成作废说明与归档入口。
- `index.html#addon-board` 改 v2 进度看板（本地可用 24 / v2 进度 / 台账 20 / 最近入库）；`board-studio.html` 入口改指 v2。
- 全站 8 处旧榜链接改指归档页；3 个死锚点修复（agent-check、deploy-mlock-ctx、evo-x2）。
- 体检基线：**111 页 / error 0 / warn 11**。

### 4. 开始测新的

环境：`_work/bench-v2/venv`（Python 3.11.9，lm-eval 0.4.13，从清华源装 `lm-eval[api]`）；HF 缓存 `_work/bench-v2/hf`（`TIGER-Lab/MMLU-Pro` 经 hf-mirror）；Ollama 0.40.25 `127.0.0.1:11434`，思考需 `reasoning_effort=none` 关闭。

首格 `qwen3.5-4b:latest`（Q4_K_M）MMLU-Pro：

| 轮次 | 设置 | 准确率 | invalid | 处置 |
|---|---|---|---|---|
| 第 1 轮 | `max_gen_toks=1024`（误设，harness 默认 2048） | 62.9%（44/70） | 12.9% | 未过验收关 3，重跑 |
| 第 2 轮 | `max_gen_toks=2048`，5-shot CoT，temp 0，seed 42，`--limit 5`（14 学科 × 5 = 70 题） | **64.3%（45/70）**，Wilson 95% CI 52.6–74.5 | **8.6%（6/70）** | 仍超 5% 门槛 → 标「首批 · 暂定」 |

第 2 轮耗时：单题均值 12.6 s、最大 42.3 s；70 题请求 14.6 min、墙钟 23.1 min。按此推算全量 12,032 题约 **42 h / 模型**。invalid 6 条全为撞上限截断，不是链路失败。两轮原始数据均留档。

写入页面：`model-test.html` 第 7 行与 `#results` 九项必报 + 逐学科分布（折叠）；`index.html` 进度 1 / 65；`deploy-bench-v2.html#status` 状态表与 4 条首轮实测发现。

复现件入仓 `genlab/_work/bench-v2/`：`README.md`、`run_mmlupro.sh`、`summarize.py`、`out/`（两轮结果 JSON、28 个 samples jsonl、summary、日志）；同时入库 `_work/SPEC-bench-v2.md`、`_work/REPORT-bench-reflection.md`。

---

## 三、后续两轮修正

**标题去提问式（PR #18）**：「五个基准怎么跑」→「五个基准的跑法与口径」；「旧数据去哪了」→「旧数据与旧页面归档」；「什么作废、什么保留」→「作废与保留清单」；「旧榜为什么不能用了」→「旧榜作废的四类原因」；「改什么」→「修改项对照」；跳转壳「v2 怎么替代 / 新内容在哪」→「v2 替代方案 / v2 入口」；归档表头「原文写了什么」→「主要内容」。

**旧版资料进报告（PR #18）**：`deploy-bench-v2.html` 新增 `#legacy-data`（06 / Legacy Data）：06.1 旧版资料入口（四份整页原文锚点 + DR-20261211-05 / -01 / -04 / -02）；06.2–06.8 七张旧主表——旧 240 题总榜 25 行、旧 12 卷矩阵（折叠）、旧三项标准跑分、公开分数对照、few-shot 泄漏对照、批次二十二卷成绩、批次二思考对照。报告共 13 张表、约 87 KB；原 `06 / Links` 改为 `07 / Links`。

---

## 四、执行 prompt（第 10 条）

`_work/bench-v2/PROMPT-run-v2.md`：自包含，含先读文件、环境、8 条硬规则（只写实测、九项必报、验收关、「暂定」规则、不混排、原始数据入仓、CRLF 与体检、陈述式文案）、四步顺序（MMLU-Pro 余下 12 模型 → AIME 代表模型 → BFCL v4 → CRAG / LiveBench 2.0）、交付清单、应停下询问的 4 种情形。

---

## 五、提交与上线

| PR | 内容 | merge |
|---|---|---|
| #15 | LMArena / Higgsfield 风格增补模块（只增不改） | `4f349af` |
| #16 | DR-20261229-01 反思与计划、v1 归档、v2 新榜 65 格、首批 MMLU-Pro | `613327a` |
| #17 | 归档页补全为四份旧页整页原文 | `10b76a4` |
| #18 | 陈述式标题 + 报告内附旧版资料 7 张主表 | `13553b3` |

每轮均等到 GitHub Pages 构建完成，带 `?v=<ts>` 核验线上 200 与关键文字。

**改动文件**：`index.html`、`model-test.html`、`deploy-bench-v2.html`（新）、`bench-v1-archive.html`（新）、`benchmarks.html`、`model-tests.html`、`exam-papers.html`、`evo-x2.html`、`deploy-report.html`、`board-studio.html`、`agent-arch.html`、`agent-check.html`、`deploy-batch-96.html`、`deploy-bench-reflection.html`、`deploy-cloud-20.html`、`deploy-contamination.html`、`deploy-mlock-ctx.html`、`deploy-muse-glimmer.html`、`assets/site.css`、`_work/bench-v2/*`、`_work/SPEC-bench-v2.md`、`_work/REPORT-bench-reflection.md`。

---

## 六、遗留与下一步

- **未跑**：AIME（24/25 各 30 题，`max_gen_toks=32768`，代表模型 2–3 个）、BFCL v4（先冒烟原生 `tool_calls`）、CRAG Task 1、LiveBench 2.0；MMLU-Pro 其余 12 个模型（每模型约 23 min 墙钟）。
- **抽样口径**：首轮为 14 学科 × 每科测试集前 5 题（`--limit 5`，非随机），已写进 `#results` 的已知妥协；每科仅 5 题，学科分不可读，只能看总位次。
- **暂定格**：qwen3.5-4b 因 invalid 8.6% ≥ 5%，只标「首批 · 暂定」，不入最终排名；若要转正需提高上限（如 4096）或接受 invalid 重跑。
- **流程债**：本地分支 `ship/2026-12-29-bench-v2` 仍停在 `152b483`，落后远程 merge 后的 main（`13553b3`），下次开工先 `git checkout main && git pull` 或从远程重建分支。
- 工作区临时文件：`_work/bench-v2/oldpages/`、`_work/bench-v2/old_tables.json`、`_work/bench-v2/live_*.html` 等为中间产物，未入仓。
