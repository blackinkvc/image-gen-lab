"""把被模型服务崩溃污染的行与轮次目录标记为 void，让补跑写入干净结果。

判据：result is None 且 status in {timeout, crash} —— 这类行不是模型能力，
是服务死了。删行不删数据：原文件备份成 log.jsonl.bak，目录改名加 _void。
"""
from __future__ import annotations

import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent

TARGETS = [
    ("runs/ALIGN-2026-12-11/mcode", {"T6", "T8", "T7"}),
    ("runs/ALIGN-2026-12-11/openwork", {"T7"}),
    ("runs/CHERRY-2026-12-11-R5/cherry", {"T1"}),
]

for rel, tasks in TARGETS:
    d = ROOT / rel
    log = d / "log.jsonl"
    if not log.exists():
        print(f"skip {rel}: no log")
        continue
    rows = [json.loads(l) for l in log.read_text(encoding="utf-8").splitlines() if l.strip()]
    keep, drop = [], []
    for r in rows:
        if r.get("task") in tasks and r.get("result") is None:
            drop.append(r)
        else:
            keep.append(r)
    if not drop:
        print(f"{rel}: 无需清理（{len(rows)} 行）")
        continue
    shutil.copy2(log, d / "log.jsonl.bak")
    log.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in keep), encoding="utf-8")
    print(f"{rel}: 删 {len(drop)} 行 ({', '.join(r['task'] + '/' + str(r.get('status')) for r in drop)})，留 {len(keep)} 行")

for rel, tasks in TARGETS:
    d = ROOT / rel
    for t in tasks:
        for sub in sorted(d.glob(f"{t}__r*")):
            if sub.name.endswith("_void"):
                continue
            void = sub.with_name(sub.name + "_void")
            if void.exists():
                shutil.rmtree(void, ignore_errors=True)
            sub.rename(void)
            print(f"  目录 {rel}/{sub.name} -> {void.name}")
print("done")
