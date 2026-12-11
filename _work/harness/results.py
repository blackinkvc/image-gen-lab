"""把 runs/ 下散落的 record.json 汇总成两张表：逐任务矩阵 + harness 级汇总。

不用 judge.py index 的原因：index 按批次口径输出，这里还要按"三次里的通过数"
和"是否同结果"两个维度切，而且要把 crash/timeout 单独拎出来。

用法：python results.py [--batch MAIN-2026-12-10]
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent


def load_records(batch: str) -> dict[str, dict[str, dict[int, dict]]]:
    out: dict[str, dict[str, dict[int, dict]]] = defaultdict(lambda: defaultdict(dict))
    base = ROOT / "runs" / batch
    for rec_path in sorted(base.glob("*/*__r*/record.json")):
        harness = rec_path.parent.parent.name
        if harness == "proxy":
            continue
        try:
            d = json.loads(rec_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        # record 里的 task 是整份任务定义（dict），不能当键用；从目录名取
        task = rec_path.parent.name.split("__")[0]
        # 目录名形如 T1__r1、T1__r2、T1__r1_blocked-ptc（后一种是跑挂的次，带后缀），
        # 所以不能在 "__r" 后面直接 int()——要把紧跟的数字抠出来，后缀忽略。
        repeat_m = re.search(r"__r(\d+)(?:_|$)", rec_path.parent.name)
        if not repeat_m:
            continue
        repeat = int(repeat_m.group(1))
        out[harness][task][repeat] = d
    return out


def cell(rec: dict | None) -> str:
    if rec is None:
        return "—"
    o = rec.get("outcome", {})
    res = o.get("result")
    status = rec.get("status", "ok")
    if status != "ok":
        return status          # timeout / crash 单列，不混进分数
    if res is None:
        return "未判"
    return "1" if res == 1 else "0"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default="MAIN-2026-12-10")
    args = ap.parse_args()

    data = load_records(args.batch)
    tasks = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"]
    harnesses = list(data)

    for h in harnesses:
        print("\n=== harness: %s ===" % h)
        header = "%-4s" % "任务" + "".join("%8s" % ("r%d" % i) for i in (1, 2, 3)) + "%10s %10s" % ("通过数", "是否同结果")
        print(header)
        for t in tasks:
            recs = data[h].get(t, {})
            if not recs:
                continue
            cells = [cell(recs.get(i)) for i in (1, 2, 3)]
            scored = [c for c in cells if c in ("0", "1")]
            passed = sum(1 for c in scored if c == "1")
            same = "是" if len(set(scored)) == 1 and len(scored) > 1 else ("—" if len(scored) < 2 else "否")
            print("%-4s" % t + "".join("%8s" % c for c in cells)
                  + "%10s %10s" % ("%d/%d" % (passed, len(scored)) if scored else "—", same))

    # 汇总写一份 json，页面直接引用
    out = {}
    for h in harnesses:
        agg = {}
        for t in tasks:
            recs = data[h].get(t, {})
            cells = [cell(recs.get(i)) for i in (1, 2, 3)]
            scored = [c for c in cells if c in ("0", "1")]
            elapsed = [recs[i].get("elapsed_s") for i in sorted(recs) if recs[i].get("elapsed_s")]
            agg[t] = {"cells": cells, "passed": sum(1 for c in scored if c == "1"),
                      "scored": len(scored),
                      "same": (len(set(scored)) == 1 and len(scored) > 1) if scored else None,
                      "elapsed": elapsed,
                      "reasons": [recs[i].get("outcome", {}).get("reasons") for i in sorted(recs)]}
        out[h] = agg
    p = ROOT / "runs" / args.batch / "summary.json"
    p.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")
    print("\n汇总写入", p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
