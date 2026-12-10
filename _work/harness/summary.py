"""把三家的任务级结果并成一张矩阵，供报告与页面直接引用。

来源：
  runs/MAIN-2026-12-10/openwork/log.jsonl       3 轮/任务
  runs/MCODE-FIX-2026-12-10/mcode/log.jsonl     1 轮/任务（T7 未跑）
  runs/CHERRY-2026-12-11/cherry/log.jsonl       2 轮/任务

只做统计，不改任何记录。
"""
import json
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent
BATCHES = [
    ("openwork", "MAIN-2026-12-10", "openwork"),
    ("mcode", "MCODE-FIX-2026-12-10", "mcode"),
    ("cherry", "CHERRY-2026-12-11", "cherry"),
]
TASKS = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"]


def load(harness: str, batch: str) -> dict:
    p = ROOT / "runs" / batch / harness / "log.jsonl"
    out = defaultdict(list)
    if not p.exists():
        return out
    for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            r = json.loads(line)
        except Exception:
            continue
        out[r["task"]].append(r)
    return out


def cell(rows: list) -> str:
    if not rows:
        return "—"
    ok = sum(1 for r in rows if r.get("result") == 1)
    bad = sum(1 for r in rows if r.get("result") == 0)
    if bad == 0 and ok == 0:
        return "—"
    return "%d/%d" % (ok, ok + bad)


def main() -> None:
    data = {name: load(h, b) for name, b, h in BATCHES}

    print("| 任务 | OpenWork（3 轮） | MiniMax Code（1 轮） | Cherry Studio（2 轮） |")
    print("|---|---|---|---|")
    for t in TASKS:
        row = [cell(data[n].get(t, [])) for n, _, _ in BATCHES]
        print("| %s | %s | %s | %s |" % (t, *row))

    print()
    for name, _, _ in BATCHES:
        rounds_ok = sum(1 for t in TASKS for r in data[name].get(t, []) if r.get("result") == 1)
        rounds = sum(1 for t in TASKS for r in data[name].get(t, [])
                     if r.get("result") in (0, 1))
        passed_tasks = sum(1 for t in TASKS if data[name].get(t)
                           and all(r.get("result") == 1 for r in data[name][t]))
        times = sorted(r["elapsed_s"] for t in TASKS for r in data[name].get(t, []))
        med = times[len(times) // 2] if times else 0
        print("%-9s 轮次 %2d/%2d  任务全过 %d/8  中位耗时 %.1fs"
              % (name, rounds_ok, rounds, passed_tasks, med))

    print()
    print("### 每任务耗时与工具调用（cherry）")
    print("| 任务 | 轮次 | 结果 | 耗时 s | 工具调用 |")
    print("|---|---|---|---|---|")
    for t in TASKS:
        for r in sorted(data["cherry"].get(t, []), key=lambda x: x["repeat"]):
            print("| %s | r%d | %s | %.1f | %d |"
                  % (t, r["repeat"], r.get("result"), r["elapsed_s"], r.get("tool_calls") or 0))


if __name__ == "__main__":
    main()
