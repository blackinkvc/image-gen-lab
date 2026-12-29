# 评测方案 v2：改用公开 harness（草案，未执行）

2026-12-11 · 配套 `REPORT-bench-reflection.md` / DR-20261211-05 · 状态：待审，不启动

---

## 0. 推倒重来的理由

上一版方案还是自己在设计 5 卷新题、自己写判分。问题是：**出问题的地方正是"自己出题 + 自己判分"，重做一遍等于把同一个风险再赌一次**，而且没有第二个人能复核。

这一版改成：**题、题型结构、判分规则、输出上限、重复次数、刷新机制，全部照搬已被引用的公开基准**；我们只做三件事——把端点接进去、裁出适合本机硬件的子集、汇总口径。

判断标准很简单：一份分数能不能被外部复核。用官方 harness 跑出来的数，别人拿同一个 commit、同一个子集、同一个 `max_gen_toks` 就能复现；自己造的题不能。

---

## 1. 照搬什么，妥协什么

先把这个说清楚，后面每条都有出处。

| 项 | 照搬 | 本地妥协 | 妥协的代价 |
|---|---|---|---|
| 数学题与判分 | lm-evaluation-harness 的 `aime` 任务，官方 `\boxed{}` 解析 | `max_gen_toks` 给 32,768，但不做 64 次采样 | 只跑 1–2 次，没有 Avg@64 的稳定性 |
| 知识题 | MMLU-Pro 官方 10 选项 + 5-shot CoT + 官方 filter_list | 抽样 100 题，不跑满 12,032 | 单卷标准误变大 |
| 工具调用 | BFCL v4 的题型与 AST / 执行判分，含 irrelevance 与 missing parameters | 只跑 5 个类别，不跑 web search / memory / live | 少了 agentic 一部分 |
| 检索 | CRAG Task 1 的题型、四级判分、无幻觉率 | 100 条分层抽样；judge 可能换成本地模型 | 判分器与官方不再完全一致 |
| 抗污染 | LiveBench 的时间切分 + 官方 harness | 只跑 math / reasoning / data_analysis，不跑 agentic coding（要 Docker 150GB） | 无代码能力项 |
| 报告 | HELM 的多指标并列 + 截断单列；AA 的重复次数与置信区间 | 重复次数降到 1–2 | 小差距不可解读 |

---

## 2. 五个基准，五条接入路径

### 2.1 数学 — lm-evaluation-harness `aime`

```bash
pip install "lm-eval[api]"
export OPENAI_API_KEY=EMPTY          # 本地端点必须给个非空值
lm_eval --model local-chat-completions \
  --model_args "model=<ALIAS>,base_url=http://127.0.0.1:1234/v1/chat/completions,tokenizer_backend=None,num_concurrent=1,max_retries=2,timeout=1800" \
  --apply_chat_template \
  --tasks aime \
  --gen_kwargs max_gen_toks=32768,temperature=0.6 \
  --output_path results/aime_<ALIAS>.json --log_samples
```

三条硬约束，都有出处：

- **chat 端点没有 logprobs，只能跑生成式任务。** `local-chat-completions` 只支持 `generate_until`；MMLU / HellaSwag 这种按对数概率打分的任务跑不了。AIME 与 MMLU-Pro 都是生成式，正好可用。
- **`tokenizer_backend=None` 跳过下载 HF tokenizer**，否则会去找一个本机没有的分词器。
- **harness 自己就警告过我们踩的坑**：推理模型可能把整个 token 预算花在思考上、正文返回空，被记为答错。所以必须设 `max_gen_toks`，并在 `--log_samples` 的 `resps` 里检查空响应率。

判分是官方实现，不用自己写"取最后一个整数"。

### 2.2 知识 — lm-evaluation-harness `mmlu_pro`

同上命令，换 `--tasks mmlu_pro`，`max_gen_toks=1024`，`--num_fewshot 5`（官方协议是 5-shot CoT）。

关键差别：**用官方 filter_list，不用我们那个"找答案标号 → 行首字母 → 全文最后一个独立字母"的宽松兜底**。官方提取器有 primary / secondary / fallback 三级正则，无法解析的样本在 harness 里就是错的——这个口径比我们严，也比我们稳。

抽样 100 题，固定 seed，14 个学科按比例分层。

### 2.3 工具调用 — BFCL v4

```bash
pip install bfcl-eval
# 1) 在 bfcl_eval/constants/model_config.py 的 MODEL_CONFIG_MAPPING 注册：
#    ModelConfig(model_name=..., model_handler=OpenAICompletionsHandler,
#                is_fc_model=True, underscore_to_dot=True, ...)
# 2) 把名字加进 bfcl_eval/constants/supported_models.py 的 SUPPORTED_MODELS
export OPENAI_BASE_URL=http://localhost:1234/v1
export OPENAI_API_KEY=dummy
bfcl generate --model <ALIAS> --test-category <CATS> --skip-server-setup --num-threads 1
bfcl evaluate --model <ALIAS> --test-category <CATS>
```

`--skip-server-setup` 是为了复用一个已经在跑的 OpenAI 兼容端点；端口默认 1053，可用 `VLLM_ENDPOINT` / `VLLM_PORT` 覆盖。

要跑的类别（对应我们缺的那几层）：

| 类别 | 测什么 | 我们 v1 有没有 |
|---|---|---|
| `simple` / `multiple` / `parallel` | 单调用、多函数、并行 | 部分有 |
| `irrelevance` | 函数都在但都不该调，正确是忍住不调 | 无 |
| `multi_turn_base` | 多轮基础 | 无 |
| `multi_turn_miss_param` | 关键参数缺失，正确是追问 | 有 7 题，方向反了 |
| `multi_turn_miss_func` | 没有能完成的函数，正确是承认 | 无 |

不跑 `web_search` / `memory` / `live` / `exec` / `rest`：前三类 Artificial Analysis 也剔除（饱和或资源重），后两类要真 API 密钥。

**前置冒烟（必须先做）**：BFCL 要求模型返回原生 `tool_calls` 结构。GGUF 走 LM Studio 时，Qwen 系通常有 hermes 解析，但 uncensored 微调可能把工具模板弄丢。先跑 3 条 `simple`，能出 `tool_calls` 字段才继续；出不来就说明该模型测不了工具，直接记「不适用」而不是记 0。

### 2.4 检索 — CRAG Task 1

```bash
git clone https://github.com/facebookresearch/CRAG
pip install -r requirements.txt
# 数据：crag_task_1_and_2_dev_v4.jsonl.bz2（每题给 5 个网页）
python local_evaluation.py --dataset-path data/crag_task_1_and_2_dev_v4.jsonl.bz2 --generate-only
python local_evaluation.py --dataset-path data/crag_task_1_and_2_dev_v4.jsonl.bz2 --evaluate-only --predictions-results-path predictions_.json
```

题源按 `question_type` 字段分层抽 100 条：simple 30 / comparison 20 / multi-hop 20 / aggregation 15 / false_premise 15。四级判分与「无幻觉答对率」用官方实现。

两处必须写进报告的限制：

- **judge**：官方自动判分是「规则匹配 + LLM 评估」，参考实现用 GPT-4 级模型。换成本地 27B 会改口径，必须写明 judge 是谁，并对 20 条做人工对照。
- **输入长度**：每题 5 个完整 HTML 页，32k 上下文装不下。二选一，不许含糊：① 只喂 `page_snippet`（信息变少，口径要声明）；② 限 16k，超出记 `invalid`。倾向 ①，因为它保留了「5 页里有噪声」这个 CRAG 的核心设计。

### 2.5 抗污染 — LiveBench

```bash
git clone https://github.com/LiveBench/LiveBench && cd LiveBench && pip install -e .
python download_questions.py
python run_livebench.py --model <ALIAS> \
  --api-base http://127.0.0.1:1234/v1 --api-key dummy \
  --max-tokens 8192 \
  --livebench-release-option 2024-11-25 \
  --bench-name live_bench/math,live_bench/reasoning,live_bench/data_analysis
```

- 当前 release 是 2025-04-25，但题目未全部公开，README 要求传 `--livebench-release-option 2024-11-25` 才能跑全部类别。
- coding / agentic coding 要 Docker 镜像，最多 150GB，不跑。
- 价值：题目来自模型 cutoff 之后，天然抗污染。它不替换上面四卷，只做**交叉验证**——如果某模型在 AIME 上很高、在 LiveBench 数学上很低，那个 AIME 分数就要打折。

### 2.6 改写探针（补 LiveBench 覆盖不到的部分）

ConStat 式：取 MMLU-Pro 里答对的 8 题，换数字、换实体名、换语序，其余不动。指标是「原题对、改写题错」的比例。不并入任何分数。

---

## 3. 每份结果必报的九项

原来六项不够，因为现在多了 harness 的变量：

1. 基准名与 harness commit / 版本
2. 子集（哪些类别、多少题、抽样 seed）
3. `max_tokens` / `max_gen_toks`
4. 采样次数与温度
5. 判分器版本（含 judge 是谁）
6. 准确率 + 标准误或置信区间
7. **截断率 / invalid 率**（单列，不并入错误）
8. 平均输出 token 与单题耗时
9. 已知妥协（本文第 1 节那张表的对应行）

---

## 4. 验收：全量之前先过五关

小样：3 个模型（qwen3.5-27B / qwen3.6-35B-A3B / Qwen4 IQ4_XS）× 每个基准 `limit 5–10`。

1. BFCL 冒烟能出原生 `tool_calls`
2. lm-eval 的 `samples` 里空响应为 0
3. MMLU-Pro 的 invalid 率 < 5%
4. CRAG 20 条人工对照与官方判分一致率 ≥ 90%
5. 五个 harness 的依赖能共存（见第 6 节）

任一条不过，改接法再验，不进全量。

---

## 5. 成本（按 v1 实测推）

v1 基线：单模型 12 卷 240 题 0.18–1.34 h；单题均值 AIME 48 s、MMLU-Pro 0.5 s、工具 1.0 s、检索 2.2 s。

| 基准 | 每题估时 | 题数 | 单模型 | 15 模型 |
|---|---|---|---|---|
| AIME（32k 上限，比 v1 长 2–3 倍） | 100–150 s | 30（2024 + 2025 各 15） | 0.8–1.3 h | **12–19 h** |
| MMLU-Pro | ~1 s | 100 | 2 min | 0.5 h |
| BFCL | 1–2 s | ~400 | 10 min | 2.5 h |
| CRAG | 5–10 s | 100 | 15 min | 3.7 h |
| LiveBench（三子集） | 2–5 s | ~200 | 15 min | 3.7 h |

**钱和几乎全在 AIME 上。** 建议：AIME 只跑 6 个代表模型（每代 2–3 个），其余四个基准跑满 15 个。这样总时长压到 15–20 h，可分三晚。

云端 10 家：五基准合计约 830 题/家，按 12-11 那批 240 题/家约 22 积分推算，约 75 积分/家、750 积分（约 18 元），长输出可能翻倍。

---

## 6. 已知风险

| 风险 | 说明 | 处理 |
|---|---|---|
| 依赖冲突 | lm-eval 要 torch / tokenizers，LiveBench 要 fschat / torch，本机 python 3.13 无 torch | 单开 python 3.11 venv，四套跑完一套再装下一套，或各自独立 venv |
| `tool_calls` 缺失 | GGUF + LM Studio 对部分微调模型没有工具模板 | 冒烟不过就记「不适用」，不记 0 |
| CRAG 输入过长 | 5 页 HTML 可能 20k+ token | 只喂 snippet，报告里声明 |
| judge 换本地 | 与官方 GPT-4 判分不完全一致 | 20 条人工对照 + 写明 judge |
| 与旧榜不可比 | 换 harness = 换口径 | 新结果另立一页，v1 留作历史批次 |

---

## 7. 与旧榜的关系

**一句话：不能混排。** 换 harness 等于换口径，连题量、上限、判分器全变了。旧榜（12 卷 240 题）作为「历史批次」保留在 `model-test.html`，新结果另起一页，标注各自的口径编号。

同时把读法改掉：不再给单一总分排名，改为五个基准并列（HELM 的做法——一个数字无法代表真实水平）。

---

## 8. 明确不做

- 不再自己出题、不再自己写判分器（除非官方没有对应实现）
- 不跑需要真 API 密钥的类别（BFCL 的 `exec` / `rest`）
- 不跑要 150GB Docker 镜像的 agentic coding
- 不用 LLM-as-judge 打主观分（LiveBench 的理由：每题有可验证客观答案，才不需要裁判）
