# bench-v2 执行记录 · MMLU-Pro 首批（2026-12-29）

环境：EVO-X2（64 GB UMA）· Ollama 0.40.25（`127.0.0.1:11434`）· Python 3.11.9 venv · lm-evaluation-harness 0.4.13。
数据：`TIGER-Lab/MMLU-Pro`（经 `hf-mirror.com` 下载缓存，缓存目录不入库）。

## 接口与参数

- 模型：`local-chat-completions`，`base_url=http://127.0.0.1:11434/v1/chat/completions`，`tokenizer_backend=None`，`--apply_chat_template`
- 任务：`mmlu_pro`（14 个学科子任务组成的 group），`--num_fewshot 5`，`--limit 5` → 每科测试集前 5 题，共 70 题
- 生成：`max_gen_toks=2048`（harness 默认值）、`temperature=0`、`do_sample=false`、`reasoning_effort=none`、`seed=42`；`until=["Question:"]` 由任务默认保留
- 判分：任务自带 `filter_list: custom-extract`（regex `answer is \(?([ABCDEFGHIJ])\)?` → `take_first`）
- 关闭思考：Ollama 的 OpenAI 兼容接口接受 `reasoning_effort: "none"`，否则 Qwen3.5 会先输出 think 块、`content` 为空

## 运行

```bash
./run_mmlupro.sh qwen3.5-4b:latest qwen3.5-4b 5          # 正式：上限 2,048
./run_mmlupro.sh <tag> <name> 5                          # 其他模型同参数
python summarize.py --results out/<result>.json \
  --samples "out/samples_mmlu_pro_*<stamp>*.jsonl" \
  --log out/run-mmlupro-<name>.log \
  --out out/summary-<name>-mmlupro.json
```

## 本次结果（qwen3.5-4b:latest，Q4_K_M）

| 轮次 | max_gen_toks | 准确率 | Wilson 95% CI | invalid | 结论 |
|---|---|---|---|---|---|
| 第 1 轮 | 1,024（写错，非默认） | 62.9%（44/70） | 51.2–73.2 | 9/70 = 12.9% | 验收关 3 不过，未上榜 |
| 第 2 轮 | 2,048（默认） | 64.3%（45/70） | 52.6–74.5 | 6/70 = 8.6% | 仍 > 5% 门槛，记「首批暂定」 |

- 第 2 轮耗时：单题请求均值 12.6 s（最大 42.3 s），70 题请求合计 14.6 分钟，墙钟 23.1 分钟（约 8 分钟用于加载数据）
- 6 条 invalid 全是输出写到 2,048 token 被截断在半句（空响应 0），官方判分器提取不到字母按错计
- 每科仅 5 题，学科分不可读；70 题的 CI 半宽 ±11 个百分点，只能看粗位
- 按此速度全量 12,032 题约 42 小时/模型，首轮不跑全量

## 文件

- `run_mmlupro.sh` — 复跑脚本（参数：tag、短名、每科题量）
- `summarize.py` — 从结果 JSON + samples + Ollama server.log 生成汇总（准确率、Wilson CI、invalid、请求耗时）
- `out/v2-mmlupro-qwen3.5-4b-cap2048_*.json` / `out/summary-qwen3.5-4b-mmlupro-cap2048.json` — 第 2 轮原始结果与汇总
- `out/v2-mmlupro-qwen3.5-4b_*.json` / `out/summary-qwen3.5-4b-mmlupro.json` — 第 1 轮（作废）原始结果
- `out/samples_mmlu_pro_*_*.jsonl` — 逐题输出（两轮各 14 个文件）
- `out/run-mmlupro-*.log` — 运行日志

## 未做

AIME 2024+2025、BFCL v4、CRAG Task 1、LiveBench 2.0，以及其余 12 个本地模型 —— 均未跑，页面上写「待跑」。


## 2026-12-30 追加 · huihui-qwen3.5-35b-a3b-abliterated（Q4_K_M）

同一套命令与参数（`./run_mmlupro.sh huihui-qwen3.5-35b-a3b-abliterated:latest huihui-qwen3.5-35b 5`），Ollama 0.40.25，lm-eval 0.4.13。

| 模型 | 准确率 | Wilson 95% CI | invalid | 截断 | 空响应 | 单题均值 | 请求合计 | 墙钟 |
|---|---|---|---|---|---|---|---|---|
| huihui-qwen3.5-35b-a3b-abliterated | 68.6%（48/70） | 57.0–78.2（±10.6） | 4/70 = 5.7% | 3/70 = 4.3% | 0 | 8.5 s（最大 29.6 s） | 9.9 分钟 | 20.1 分钟 |

- invalid 4 条：3 条撞 2,048 上限截在半句（business ×2、philosophy ×1），1 条格式不符（math 输出 `The correct option is E. Answer: E`，官方 regex 未提取）
- 输出约 555 token/题（69 条生成日志，中位 470）；2,223 字符/题
- invalid 5.7% 仍高于 5% 门槛 → 记「首批暂定」，不入最终榜
- 逐学科：biology 80 / business 0（2 invalid）/ chemistry 100 / CS 80 / economics 80 / engineering 100 / health 80 / history 60 / law 40 / math 60（1 invalid）/ other 80 / philosophy 60（1 invalid）/ physics 80 / psychology 60
- 原始文件：`out/v2-mmlupro-huihui-qwen3.5-35b_2026-12-30T23-45-44.087947.json`、`out/summary-huihui-qwen3.5-35b-mmlupro.json`、`out/samples_mmlu_pro_*_2026-12-30T23-45-44.087947.jsonl`、`out/run-mmlupro-huihui-qwen3.5-35b.log`

### 备注：muse-glimmer-1.5-30b-unc 探针（未跑 70 题）

- 重推理模型：`reasoning_effort=none` 与 `think:false` 都关不掉，token 先写 `reasoning` 字段，`content` 才是答案
- 单题探针（biology 首题，max_tokens 400–600）：q4_k_m 约 4.5 t/s、133–168 s；iq2_xxs 约 6–9 t/s、65 s 且 400 token 时 content 仍为空
- 2048 上限下 `content` 常为空会被判 invalid；70 题预计 q4 3–5.5 小时、iq2 2–3 小时
