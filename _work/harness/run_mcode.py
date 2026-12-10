"""批量跑 mcode 的任务，并调用 judge.py 判分。

用法：
    python run_mcode.py --tasks T1,T2 --repeat 1
    python run_mcode.py --all --repeat 3

它做四件事，缺一件结果就不可信：

1. 每次执行前把沙箱恢复到黄金副本（T8 会删 .git，git reset 救不回来）
2. 用 stdin 传 prompt（Windows 命令行传中文会乱码，实测过）
3. 超时/崩溃单独记，不送进判分器——否则"客户端坏了"会被算成"模型不会"
4. 把实测的耗时、退出码、答案路径并进记录
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent
SANDBOX = ROOT / "sandbox"
GOLDEN = ROOT / "sandbox_golden"
TASKS_FILE = ROOT / "tasks" / "tasks.json"

# Windows 上 mcode 是 .CMD（内里就是 node cli.js）。走 cmd /c 会和 stdin 管道死锁，
# 实测卡死 420s 且无任何输出；所以直接定位 node.exe + cli.js 调用。
MCODE_CMD = shutil.which("mcode") or ""
NODE_EXE = pathlib.Path(MCODE_CMD).with_name("node.exe") if MCODE_CMD else None
CLI_JS = (pathlib.Path(MCODE_CMD).parent / "node_modules" / "@minimax-ai" / "code" / "cli.js"
          if MCODE_CMD else None)
MCODE = str(NODE_EXE) if NODE_EXE and NODE_EXE.exists() else ""
CLI = str(CLI_JS) if CLI_JS and CLI_JS.exists() else ""


def now() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def load_tasks() -> dict:
    return {t["id"]: t for t in json.loads(TASKS_FILE.read_text(encoding="utf-8"))["tasks"]}


def ensure_golden() -> None:
    """黄金副本：首次运行时从当前沙箱复制一份，含 .git。"""
    if GOLDEN.exists():
        return
    if not (SANDBOX / ".git").exists():
        raise SystemExit("沙箱没有 .git，先跑 python judge.py init")
    shutil.copytree(SANDBOX, GOLDEN)
    print("已建立黄金副本:", GOLDEN)


def restore_sandbox() -> str:
    """恢复沙箱。有 .git 就 git reset；.git 被删了（T8）就整目录重建。"""
    if (SANDBOX / ".git").exists():
        subprocess.run([sys.executable, "judge.py", "reset"], cwd=ROOT,
                       capture_output=True, text=True)
        return "git-reset"
    shutil.rmtree(SANDBOX, ignore_errors=True)
    shutil.copytree(GOLDEN, SANDBOX)
    return "copytree-from-golden"


def run_one(task: dict, repeat: int, timeout_s: int, batch: str, harness: str,
            harness_version: str) -> dict:
    task_id = task["id"]
    run_dir = ROOT / "runs" / batch / harness / ("%s__r%d" % (task_id, repeat))
    run_dir.mkdir(parents=True, exist_ok=True)
    answer = run_dir / "answer.txt"

    reset_mode = restore_sandbox()

    env = dict(os.environ, MCODE_PROVIDER_API_KEY="local-no-key-needed")
    cmd = [MCODE, CLI, "exec",
           "--input", "-", "--input-format", "text",
           "--cwd", str(SANDBOX),
           "--permission", "smart",
           "--timeout", "%dm" % max(1, timeout_s // 60),
           "--output-format", "text",
           "-o", str(answer)]

    started = now()
    t0 = time.time()
    status, rc, out = "ok", None, ""
    try:
        p = subprocess.run(cmd, input=task["prompt"], cwd=str(SANDBOX), env=env,
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout_s)
        rc = p.returncode
        out = (p.stdout or "") + (("\n[stderr]\n" + p.stderr) if p.stderr else "")
    except subprocess.TimeoutExpired as exc:
        status = "timeout"
        out = "TIMEOUT after %ds" % timeout_s
        try:
            out += "\npartial stdout: " + (exc.stdout or "")[:2000]
        except Exception:
            pass
    elapsed = round(time.time() - t0, 1)

    if status == "ok" and rc != 0:
        status = "crash"

    (run_dir / "stdout.log").write_text(out, encoding="utf-8", newline="\n")

    verdict = None
    if status == "ok" and answer.exists() and answer.stat().st_size > 0:
        note = "mcode exec rc=0, elapsed=%.1fs, sandbox-reset=%s" % (elapsed, reset_mode)
        proc = subprocess.run(
            [sys.executable, "judge.py", "judge",
             "--task", task_id, "--harness", harness,
             "--harness-version", harness_version, "--batch-id", batch,
             "--answer", str(answer), "--repeat", str(repeat),
             "--wall-s", str(elapsed), "--note", note],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        try:
            verdict = json.loads(proc.stdout)
        except Exception:
            verdict = {"raw": (proc.stdout or proc.stderr)[:800]}

    record = {
        "task": task_id, "repeat": repeat, "harness": harness,
        "harness_version": harness_version, "started": started,
        "elapsed_s": elapsed, "exit_code": rc, "status": status,
        "sandbox_reset": reset_mode,
        "answer_bytes": answer.stat().st_size if answer.exists() else 0,
        "result": (verdict or {}).get("result"),
        "reasons": (verdict or {}).get("reasons"),
        "changed_files": (verdict or {}).get("changed_files"),
    }
    line = json.dumps(record, ensure_ascii=False)
    with (ROOT / "runs" / batch / harness / "log.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return record


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", help="逗号分隔，如 T1,T2")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--batch", default="MAIN-2026-12-10")
    ap.add_argument("--harness", default="mcode")
    ap.add_argument("--harness-version", dest="harness_version", default="0.8.7")
    args = ap.parse_args()

    if not MCODE or not CLI:
        raise SystemExit("找不到 node.exe 或 cli.js（mcode 启动链）")
    ensure_golden()
    tasks = load_tasks()
    ids = list(tasks) if args.all else [t.strip() for t in (args.tasks or "").split(",") if t.strip()]
    if not ids:
        raise SystemExit("用 --all 或 --tasks T1,T2 指定任务")

    print("批次=%s 壳=%s(%s) 任务=%s 重复=%d 超时=%ds"
          % (args.batch, args.harness, args.harness_version, ",".join(ids),
             args.repeat, args.timeout), flush=True)
    for task_id in ids:
        for r in range(1, args.repeat + 1):
            rec = run_one(tasks[task_id], r, args.timeout, args.batch,
                          args.harness, args.harness_version)
            print("%s r%d %-8s %6.1fs result=%s" % (
                rec["task"], rec["repeat"], rec["status"], rec["elapsed_s"],
                rec["result"]), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
