你是 genlab（EVO-X2 本地部署记录站）的执行代理。任务：按 DR-20261229-01 的 v2 方案继续实测，把 `genlab/model-test.html` 的 65 格（13 个本地模型 × 5 个基准）从「待测」逐格填成实测值，并把结果同步到页面。

## 先读（不要凭空推测）
- `genlab/deploy-bench-v2.html`：v2 方案本体（#plan 修改计划、#standards 各基准口径、#status 执行状态）
- `genlab/model-test.html`：13 个候选模型、`#lb-v2` 空榜、`#protocol` 协议表、首个已填格（qwen3.5-4b，标「首批 · 暂定」）
- `genlab/_work/SPEC-bench-v2.md`、`genlab/_work/bench-v2/README.md`、`run_mmlupro.sh`、`summarize.py`
- 旧榜已作废（`bench-v1-archive.html`），不得引用旧数字、不得与旧 240 题口径混排。

## 环境（已就绪）
- 仓库：`C:/Users/pamphile/WorkBuddy/spaces/2026_12_10_01-07-56/genlab`，分支 `ship/2026-12-29-bench-v2`（push 前先看 `git status`）
- venv：`_work/bench-v2/venv`（Python 3.11.9 + lm-eval 0.4.13），HF 缓存 `_work/bench-v2/hf`（MMLU-Pro 已缓存）
- 后端：Ollama `http://127.0.0.1:11434`，OpenAI 兼容 `/v1/chat/completions`；本机 64 GB 统一内存（Radeon 8060S iGPU），一次只跑一个模型
- 关闭思考：请求体带 `reasoning_effort=none`（lm-eval 走 `--gen_kwargs`）
- 模型名以 Ollama `GET /api/tags` 为准，下表的 tag 需先核对
- 系统 python 是 3.13 无三方库；lm-eval 只能在 venv 里跑，命令模板见 `run_mmlupro.sh`

## 硬规则
1. 只写实测。三态 `1`/`0`/`—`，失败记 `timeout`/`crash`；没跑就是「待测」。
2. 每个结果必报九项：基准名 + harness 版本/commit、子集（类别/题量/seed）、max_tokens、采样次数与温度、判分器版本、准确率 + 95% CI、截断率/invalid 率、平均输出 token 与单题耗时、已知妥协。
3. 验收关未过，结果只能标「暂定」，不进入最终排名：
   - MMLU-Pro 的 invalid 率 < 5%（invalid = 输出撞上限或提取器判 `[invalid]`）
   - 空响应为 0
   - BFCL 先冒烟确认能回原生 `tool_calls`，出不来记「不适用」，不记 0
   - 其余见 `deploy-bench-v2.html#plan` 04.3
4. 不混排：本地榜与云端分表；量化档不同分列；同模型开/关思考单独成组；不给跨基准单一总分。
5. 不自己出题、不自己写宽松判分、不用 LLM-as-judge 打主观分；判分器用 harness 官方实现。
6. 原始数据入仓：结果 JSON、samples jsonl、summary、stdout 日志都放 `genlab/_work/bench-v2/out/`；脚本改动同步到 `genlab/_work/bench-v2/`。
7. 改 HTML 后统一 CRLF（仓库是 CRLF，Python 写会降 LF）；改完跑 `HL_ROOT=. python _work/healthcheck.py`，须保持 pages 111 / error 0 / warn 11，跑完 `git checkout -- _work/health.json`。
8. 页面文案用陈述式小节名，不用提问式标题；只写口径与数字，不写「让我来」类过程话。

## 执行顺序
### 第 1 步：MMLU-Pro 补齐其余 12 个模型
统一口径：14 学科各前 5 题（`--limit 5`，共 70 题）、5-shot CoT、温度 0、`seed=42`、`max_gen_toks=2048`、`reasoning_effort=none`。
```bash
cd genlab/_work/bench-v2
./run_mmlupro.sh <ollama-tag> <short-name> 5
```
逐模型跑：14.6 min 请求 / 约 23 min 墙钟（qwen3.5-4b 量级），大模型更慢或需换入显存（21 GB 级模型加载约 20 s）。跑完 `python summarize.py --results out/v2-mmlupro-<name>_*.json --samples "out/samples_mmlu_pro_*<stamp>*.jsonl" --log out/run-mmlupro-<name>.log --out out/summary-<name>-mmlupro.json`，把准确率、95% CI、invalid 率、均/最大耗时写回 `model-test.html` 对应行；invalid ≥ 5% 标「暂定」；同步 `#results` 的九项必报与逐学科折叠、首页 `index.html` 的「v2 新榜进度 x / 65」、`deploy-bench-v2.html#status` 状态表。
省时做法：先用 2 个模型跑通链路，再批量；长任务放后台，不要空转轮询。

### 第 2 步：AIME 代表模型
`--tasks aime`（2024+2025 各 30 题），`max_gen_toks=32768`，`temperature=0.6`，按官方协议多采样报 Avg@k 与方差；每个代表模型至少跑 1 次，先跑 2–3 个（4b / 8b / 35b 各一），其余可标「待跑」。预算与单题耗时要先冒烟 2 条估算。

### 第 3 步：BFCL v4（工具调用）
先按 SPEC 2.3 注册 `OpenAICompletionsHandler` + `is_fc_model=True`，冒烟 3 条 `simple`：能出原生 `tool_calls` 才继续，否则该模型该基准记「不适用」并写明原因。类别：simple / multiple / parallel / irrelevance / multi_turn_base / multi_turn_miss_param / multi_turn_miss_func；不跑 web_search / memory / live / exec / rest。

### 第 4 步：CRAG Task 1 与 LiveBench 2.0
CRAG：`--generate-only` / `--evaluate-only` 分开，Task 1 只喂 snippet，四级判分 + 无幻觉率；若换本地 judge，写明 judge 模型与版本，且验收关 4（20 条人工对照一致率 ≥ 90%）先过。LiveBench 2.0：只跑 math / reasoning / data_analysis / language 等非 Docker 套件，固定 release 时间切分，无代码 agentic 项。资源不够就保持「待跑」并写清原因，不要估分。

## 交付
- 更新后的 `model-test.html`（`#lb-v2` 各格、`#results`、`#protocol` 状态）、`index.html` 进度、`deploy-bench-v2.html#status`；
- `genlab/_work/bench-v2/out/` 下新结果与 summary，README 补新命令；
- 提交走 `ship/` 分支 → 推送 → PR → merge（REST 方式），等 Pages 构建完成，带 `?v=<ts>` 验证线上页面为 200 且数字已更新；
- 最后汇报：填了哪些格、每格数值与 CI、截断/invalid、耗时、标「暂定」的格及原因、仍「待测/待跑」的项与阻塞点。

## 停下问的情形
- Ollama 模型 tag 对不上、或加载失败（内存/驱动）；
- 验收关连续不过且原因不明（例如 invalid 普遍 > 10%）；
- 需要新装依赖、下载 > 1 GB 数据集、或预计单模型耗时 > 2 小时；
- 计划内与实测冲突（如官方协议与本机 64k ctx 上限冲突），先报告，不要自行改口径。
