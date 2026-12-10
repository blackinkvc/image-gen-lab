"""按每次运行的实测时间窗，从记录代理里统计请求轮数、上下文峰值、压缩痕迹。

为什么按时间窗而不是按会话 id：三家的会话标识格式各不相同，时间窗是唯一
三家都适用的切法。代价是窗口边界靠 started + elapsed 估算，所以要留 5 秒余量。

用法：
    python stats.py                       # 汇总 openwork 批次
    python stats.py --harness mcode --batch MAIN-2026-12-10
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent


def load_jsonl(p: pathlib.Path) -> list[dict]:
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default="MAIN-2026-12-10")
    ap.add_argument("--harness", default="openwork")
    args = ap.parse_args()

    meta = load_jsonl(ROOT / "runs" / args.batch / "proxy" / "proxy.jsonl")
    full = load_jsonl(ROOT / "runs" / args.batch / "proxy" / "proxy_full.jsonl")
    log = load_jsonl(ROOT / "runs" / args.batch / args.harness / "log.jsonl")
    if not meta or not log:
        print("缺数据")
        return 1

    print("%-4s %-3s %-8s %6s %6s %8s %8s %6s  %s"
          % ("任务", "轮", "状态", "耗时", "请求", "最大prompt", "峰值tools", "压缩", "结果"))
    rows = []
    for rec in log:
        start = rec["started"]
        end = (dt.datetime.fromisoformat(start)
               + dt.timedelta(seconds=rec["elapsed_s"] + 5)).isoformat(timespec="seconds")
        win = [d for d in meta if start <= d.get("ts", "") <= end]
        chat = [d for d in win if "/chat/completions" in d.get("path", "")]
        if not chat:
            print("%-4s %-3d %-8s %6.1f %6d %8s %8s %6s  %s"
                  % (rec["task"], rec["repeat"], rec["status"], rec["elapsed_s"],
                     0, "—", "—", "—", rec["result"]))
            continue
        max_prompt = max(d.get("prompt_chars") or 0 for d in chat)
        max_tools = max(d.get("n_tools") or 0 for d in chat)
        # 压缩痕迹：看窗口内的请求体里有没有 summary / compacted 字样
        idx = [i for i, d in enumerate(meta) if start <= d.get("ts", "") <= end]
        compacted = 0
        for i in idx:
            if i < len(full):
                blob = json.dumps(full[i].get("body", {}), ensure_ascii=False)
                if "compacted into the following summary" in blob or "<summary>" in blob:
                    compacted += 1
        rows.append((rec["task"], rec["repeat"], max_prompt, len(chat), rec["result"]))
        print("%-4s %-3d %-8s %6.1f %6d %8d %8d %6s  %s"
              % (rec["task"], rec["repeat"], rec["status"], rec["elapsed_s"],
                 len(chat), max_prompt, max_tools,
                 "是" if compacted else "—", rec["result"]))

    if rows:
        tot = sum(r[3] for r in rows)
        print("\n合计请求 %d 次；单任务平均 %.1f 轮；最大 prompt %d 字符"
              % (tot, tot / len(rows), max(r[2] for r in rows)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
