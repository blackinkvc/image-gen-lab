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
