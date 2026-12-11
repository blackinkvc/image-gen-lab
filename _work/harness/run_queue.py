"""按队列依次跑「大题库 240 题」：起模型 → 实测占用 → 跑 12 卷 × 20 题 → 停模型。

为什么不让 bench_all.py 自己循环：它不发控制模型的指令，而换载是否干净
（上一个进程真的退出、显存真的归零）直接决定下一个模型的数据可信度。
这里每一步都留日志，跑完一个就有一份独立小结。

题库口径（已核对 bench_all.py）：每个卷的抽样固定 20 条、SEED=42，
--limit 8 只是取前 8 条。也就是说 96 题那套是大题库的严格前缀，
两套数据天然嵌套、可直接比。

用法：
  python run_queue.py --queue queue240.json --from 1          # 全队
  python run_queue.py --queue queue240.json --only qwen4-...  # 只跑一个
  python run_queue.py --queue queue240.json --list            # 只看队列
"""

from __future__ import annotations

import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
BENCH = pathlib.Path(r"C:\Users\pamphile\AppData\Local\Temp\bench")
RESULTS = BENCH / "results2"
ARCHIVE = RESULTS / "_archive96"
LOGS = ROOT / "runs" / "bench240"

# bench_all.py 依赖 pyarrow，而 PATH 上的 python 是 WorkBuddy 自带的 3.13（没有 pyarrow）。
# 榜单那批数据就是用系统 Python 3.11 跑的，这里钉死同一个解释器，保证环境一致。
BENCH_PY = pathlib.Path(r"C:\Users\pamphile\AppData\Local\Programs\Python\Python311\python.exe")
if not BENCH_PY.exists():
    BENCH_PY = pathlib.Path(sys.executable)


def sh(cmd: list[str], log: pathlib.Path | None = None, cwd: pathlib.Path | None = None) -> int:
    """跑一个子进程，把输出同时写日志和屏幕。"""
    with open(log, "a", encoding="utf-8", errors="ignore") if log else _Null() as f:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, errors="ignore", cwd=str(cwd) if cwd else None,
                             bufsize=1)
        for line in p.stdout:
            sys.stdout.write(line)
            sys.stdout.flush()
            if log:
                f.write(line)
                f.flush()
        p.wait()
        return p.returncode


class _Null:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def write(self, *a):
        pass


def archive_old(alias: str) -> int:
    """把只跑过 96 题的老文件挪进归档目录，之后做干净重跑。"""
    dst = ARCHIVE / alias
    dst.mkdir(parents=True, exist_ok=True)
    n = 0
    for fp in sorted(RESULTS.glob(f"{alias}__*.jsonl")):
        shutil.move(str(fp), dst / fp.name)
        n += 1
    return n


def run_one(item: dict, idx: int, total: int) -> dict:
    alias = item["alias"]
    LOGS.mkdir(parents=True, exist_ok=True)
    log = LOGS / f"{alias}.log"
    log.write_text("", encoding="utf-8")
    t0 = time.time()
    rec = {"alias": alias, "started": time.strftime("%Y-%m-%d %H:%M:%S"), "ok": False}

    if item.get("archive_96"):
        moved = archive_old(alias)
        rec["archived_96_files"] = moved

    print(f"\n===== [{idx}/{total}] {alias} =====", flush=True)
    rc = sh([sys.executable, "serve_model.py", "start", "--model", item["gguf"],
             "--alias", alias, "--ctx", str(item.get("ctx", 32768)),
             "--thinking", item.get("thinking", "auto")] +
            (["--extra", item["extra"]] if item.get("extra") else []), log)
    rec["start_rc"] = rc
    if rc != 0:
        rec["error"] = "模型启动失败"
        rec["elapsed_s"] = round(time.time() - t0)
        return rec

    sh([sys.executable, "memprobe.py", "--alias", alias], log)
    memfp = ROOT / "mem" / f"{alias}.json"
    if memfp.exists():
        m = json.loads(memfp.read_text(encoding="utf-8"))
        rec["mem"] = {k: m.get(k) for k in
                      ("gguf_gib", "vram_idle_gib", "vram_peak_gib", "shared_peak_gib",
                       "rss_gib", "probe_tok_s")}

    rc = sh([str(BENCH_PY), str(BENCH / "bench_all.py"), "--models", alias,
             "--suites", "all", "--limit", str(item.get("limit", 20)),
             "--mode", "nothink"], log, cwd=BENCH)
    rec["bench_rc"] = rc
    rec["ok"] = rc == 0
    sh([sys.executable, "serve_model.py", "stop"], log)
    rec["elapsed_s"] = round(time.time() - t0)
    rec["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    return rec


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--queue", default=str(ROOT / "queue240.json"))
    ap.add_argument("--from", dest="start", type=int, default=1)
    ap.add_argument("--to", dest="end", type=int, default=0, help="0=到队尾")
    ap.add_argument("--only", default="")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()

    q = json.loads(pathlib.Path(a.queue).read_text(encoding="utf-8"))
    items = q["models"] if isinstance(q, dict) else q
    if a.list:
        for i, it in enumerate(items, 1):
            print(f"{i:2d}. {it['alias']:48s} ctx={it.get('ctx', 32768)} "
                  f"limit={it.get('limit', 20)} arch96={bool(it.get('archive_96'))}")
        return 0
    if a.only:
        items = [it for it in items if it["alias"] == a.only]
        if not items:
            print(f"队列里没有 {a.only}", file=sys.stderr)
            return 2
        a.start = 1

    status = LOGS / "status.jsonl"
    LOGS.mkdir(parents=True, exist_ok=True)
    for i, it in enumerate(items, 1):
        if i < a.start:
            continue
        if a.end and i > a.end:
            break
        rec = run_one(it, i, len(items))
        with open(status, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        print(f"<<< {rec['alias']} {'完成' if rec['ok'] else '失败'} "
              f"{rec['elapsed_s']}s", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
