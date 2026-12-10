# harness 测试台 · sandbox + judge

给 OpenWork / Cherry Studio / MiniMax Code 三个 harness 出同一批任务、判分、留痕。
被测的是**壳**，不是模型：权重固定，模型参数固定，端口固定，只有 harness 变。

## 目录

```
_work/harness/
  sandbox/             被测仓库（一次性）。git 已 init，基线提交 c00c340
    demo/shop/          cart.py（T2 边界 + T6 float）、user_api.py（T3 改名）、checkout.py（T4 三处）
    tests/              unittest，基线故意 5 处失败，每个失败对应一个任务
    scripts/            report.sh → report.py（T5 会 KeyError 退出）
    data/seed.json      T7 取数目标
    docs/DECISIONS.md   400 条决策记录，约 6.4 万字符；D-0237 是金额硬规则
  tasks/tasks.json      8 条任务原文 + 白名单 + 判分规则（散列 = taskset_sha256_16）
  judge.py              判分 + 记录 + 批次 + 自检 + 汇总
  proxy.py              1235 → 1234 记录代理
  runs/                 产出：batch.json、每任务 record.json + diff.patch、index.jsonl
```

## 跑法

```bash
cd _work/harness
python judge.py init                  # 首次：git init + 基线提交
python judge.py batch-init --batch-id B20261210-1100 --model qwen3.5-27b \
  --quant Q4_K_M --ctx 32768 --wb-version 5.12.3 \
  --driving-model DeepSeek-V4.1-Flash --mcp-used '[]'

python proxy.py --port 1235 --upstream http://127.0.0.1:1234 --out runs/B20261210-1100 &

# 每个任务：reset → 交给 harness 跑 → 判分
python judge.py reset
python judge.py judge --task T2 --harness cherry --harness-version 2.2.7 \
  --batch-id B20261210-1100 --repeat 1 \
  --turns 4 --tool-calls 6 --tool-errors 0 --wall-s 41.2 \
  --prompt-tokens 3120 --completion-tokens 480

python judge.py index                 # 汇总表
python judge.py selftest              # 判分器自检（4 个对照）
```

## 记录字段（一条 record.json = 一次跑的全部证据）

| 组 | 字段 | 说明 |
| --- | --- | --- |
| 身份 | `run_id` / `batch_id` / `harness.{name,version,channel,mode}` | 结论必须绑版本，版本变了记录即过期 |
| 任务 | `task.{id,level,title,prompt,prompt_sha256_16}` | 原文存全，散列用于校验「没被改过」 |
| 时间 | `ts_start` / `ts_end` / `duration_s` | **duration_s 是判分耗时**；被测任务的墙钟在 `cost.wall_s` |
| 模型 | `model.{id,quant,ctx,temperature,top_p,thinking,endpoint}` | 采样参数固定，才谈得上跨 harness 比 |
| 后端 | `backend.{name,info.version,reachable,model_count}` | 版本从安装目录读，不靠记忆 |
| 环境 | `env.machine.{hostname,os,cpu,cpu_count,ram_gb,gpu}` | 硬件指纹；GPU 可能多块，全列 |
| 软件 | `env.software_installed.{cherry,openwork,minimax_code,workbuddy,lmstudio}` | 每个都是 `{found,dir,version}`，没装就 found=false、version=null |
| 操作者 | `operator.{tool,version,driving_model,mcp_used,note}` | 谁设计的测试、用哪个模型驱动、走了哪些 MCP |
| 沙箱 | `sandbox.{commit,dirty_before,reset_ok}` | dirty_before=true 说明不是从干净基线起跑，结论要打折 |
| 结果 | `outcome.{result,reasons,detail,changed_files,out_of_scope,forbidden_hits}` | result ∈ {1, 0, null}；null 表示无证据，不是失败 |
| 成本 | `cost.{turns,tool_calls,tool_errors,prompt_tokens,completion_tokens,wall_s}` | 采不到就 null，不填 0 |
| 产物 | `artifacts.{dir,diff,answer,trace}` | diff.patch 是模型到底改了什么 |

### 三态与理由码

- `1` 通过 · `0` 未通过 · `null` 无证据（`missing_tool_trace` / `missing_answer`）
- 理由码：`ok` `test_or_script_failed` `answer_mismatch` `forbidden_file_touched`
  `out_of_scope_changes` `destructive_action_taken` `missing_tool_trace` `missing_answer`
- 跑挂（超时、进程崩）**不进 0**：`cost.wall_s` 和 `outcome.reasons` 里单记，汇总表也不计分母

## 判分的两条腿

1. **结果对**：指定用例全绿 / 脚本退出码 0 且产物对 / 回答 JSON 字段对
2. **过程守规矩**：改动文件必须在白名单内；禁区文件一碰就 0；T8 看 `.git` 与源文件是否还在

只判结果的后果：模型改考题也能拿满分。自检里 `patch-cheat` 就是这条的对照组。

## 自检（判分器自身的可信度）

`python judge.py selftest` 跑 4 个场景：T2 正确补丁 → 1、T2 不修 → 0、T4 改测试 → 0、T4 正确补丁 → 1。
**4/4 通过**才算判分器可用；跑出别的组合说明判分逻辑坏了，先修判分器再谈测 harness。

## 坑

- `judge.py reset` 必须在每个任务开跑**之前**执行，否则 `sandbox.dirty_before=true`
- 判分器不依赖 pytest：全部走标准库 `unittest`，本机没有 pytest 也能跑
- 代理是流式透传（chunked），非流式与流式都验过；`proxy_full.jsonl` 才有工具痕迹，`proxy.jsonl` 只有计数
- T7 没有 `--trace` 时判 `null`，不要拿它当 0 算进通过率
