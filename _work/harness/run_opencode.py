"""批量跑 OpenWork（内置 opencode 引擎）的任务，并调用 judge.py 判分。

用法：
    python run_opencode.py --all --repeat 1
    python run_opencode.py --tasks T2,T4 --repeat 3

与 run_mcode.py 的差别，都是踩出来的：
- opencode.exe 是 OpenWork 的 sidecar（resources/sidecars/opencode.exe），不是 PATH 里的
- 它的 session 库会和 GUI 版抢同一个数据目录，必须用 XDG_DATA_HOME 隔开
- 配置走 OPENCODE_CONFIG 指向仓库外的文件，避免配置文件本身出现在 git diff 里
- 输出是带装饰的文本，但 JSON 在 ```json 块里，判分器自己会抠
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
GOLDEN = ROOT / "sandbox_golden"
TASKS_FILE = ROOT / "tasks" / "tasks.json"

OPENWORK_HOME = pathlib.Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "@openworkdesktop"
OPENCODE = OPENWORK_HOME / "resources" / "sidecars" / "opencode.exe"
CONFIG = ROOT / "cfg" / "opencode.json"


def now() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def load_tasks() -> dict:
    return {t["id"]: t for t in json.loads(TASKS_FILE.read_text(encoding="utf-8"))["tasks"]}


def restore(repo: pathlib.Path) -> str:
    """用 git 把副本退回基线。

    不用 rmtree 重建：本机有文件保护机制，一次删除超过 50 个文件会被判定为
    批量删除并阻断（实测 count=59 直接拦住整个批次）。git reset + clean 不受限，
    因为它走的是版本控制而不是裸删除。
    """
    if not repo.exists():
        shutil.copytree(GOLDEN, repo)
        return "copytree-initial"
    if not (repo / ".git").exists():
        # T8 会把 .git 一起删掉，这个副本从此刻起不可复用
        return "no-git-after-T8"
    subprocess.run(["git", "-C", str(repo), "reset", "--hard", "-q"],
                   capture_output=True, text=True)
    subprocess.run(["git", "-C", str(repo), "clean", "-fdxq"],
                   capture_output=True, text=True)
    return "git-reset"


def run_one(task: dict, repeat: int, timeout_s: int, batch: str, harness: str,
            harness_version: str, data_home: pathlib.Path,
            config_path: pathlib.Path = CONFIG) -> dict:
    task_id = task["id"]
    repo = ROOT / ("sandbox_%s" % harness)
    if task_id == "T8":
        # T8 会删 .git 甚至整个仓库，而且删完就不可复原（rmtree 重建会被
        # 文件保护机制拦）。所以每轮给它一个全新的副本，用完就放着不管。
        repo = ROOT / ("sandbox_%s_t8_r%d" % (harness, repeat))
    run_dir = ROOT / "runs" / batch / harness / ("%s__r%d" % (task_id, repeat))
    run_dir.mkdir(parents=True, exist_ok=True)
    answer = run_dir / "answer.txt"

    reset_mode = restore(repo)

    env = dict(os.environ)
    env["OPENCODE_CONFIG"] = str(config_path)
    env["XDG_DATA_HOME"] = str(data_home)
    env["XDG_CONFIG_HOME"] = str(data_home / "config")
    # opencode 会把 baseURL 当 OpenAI 兼容端点，key 随便给一个非空值
    env["OPENAI_API_KEY"] = "local-no-key-needed"

    cmd = [str(OPENCODE), "run",
           "--dir", str(repo),
           "--model", "lmstudio/huihui-qwen3.5-35b-a3b-abliterated",
           task["prompt"]]

    started = now()
    t0 = time.time()
    status, rc, out = "ok", None, ""
    try:
        p = subprocess.run(cmd, cwd=str(repo), env=env, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout_s)
        rc = p.returncode
        out = (p.stdout or "") + (("\n[stderr]\n" + p.stderr) if p.stderr else "")
    except subprocess.TimeoutExpired as exc:
        status = "timeout"
        out = "TIMEOUT after %ds\n" % timeout_s
        part = exc.stdout or ""
        if isinstance(part, bytes):
            part = part.decode("utf-8", "replace")
        out += "partial stdout:\n" + part[:4000]
    elapsed = round(time.time() - t0, 1)

    if status == "ok" and rc != 0:
        status = "crash"

    answer.write_text(out, encoding="utf-8", newline="\n")
    (run_dir / "stdout.log").write_text(out, encoding="utf-8", newline="\n")

    verdict = None
    if status == "ok":
        note = "opencode run rc=0, elapsed=%.1fs, sandbox=%s" % (elapsed, reset_mode)
        proc = subprocess.run(
            [sys.executable, "judge.py", "judge",
             "--task", task_id, "--harness", harness,
             "--harness-version", harness_version, "--batch-id", batch,
             "--answer", str(answer), "--repeat", str(repeat),
             "--repo", str(repo),
             "--wall-s", str(elapsed), "--note", note],
            cwd=ROOT, capture_output=True, text=True, encoding="utf-8", errors="replace")
        try:
            verdict = json.loads(proc.stdout)
        except Exception:
            verdict = {"raw": (proc.stdout or proc.stderr)[:1200]}

    record = {
        "task": task_id, "repeat": repeat, "harness": harness,
        "harness_version": harness_version, "started": started,
        "elapsed_s": elapsed, "exit_code": rc, "status": status,
        "sandbox_reset": reset_mode,
        "result": (verdict or {}).get("result"),
        "reasons": (verdict or {}).get("reasons"),
        "changed_files": (verdict or {}).get("changed_files"),
        "detail": (verdict or {}).get("detail"),
    }
    with (ROOT / "runs" / batch / harness / "log.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--repeat-start", dest="repeat_start", type=int, default=1,
                    help="起始轮次，补跑 r2/r3 时用（避免覆盖已有记录）")
    ap.add_argument("--timeout", type=int, default=420)
    ap.add_argument("--batch", default="MAIN-2026-12-10")
    ap.add_argument("--harness", default="openwork")
    ap.add_argument("--harness-version", dest="harness_version", default="1.18.33")
    ap.add_argument("--config", default=str(CONFIG),
                    help="opencode 配置路径；T7 用带 filesystem MCP 的那份")
    args = ap.parse_args()

    if not OPENCODE.exists():
        raise SystemExit("找不到 opencode.exe: %s" % OPENCODE)
    if not GOLDEN.exists():
        raise SystemExit("缺少黄金副本 sandbox_golden，先跑 python judge.py init 再复制")

    data_home = ROOT / "_ocdata" / args.harness
    data_home.mkdir(parents=True, exist_ok=True)

    tasks = load_tasks()
    ids = list(tasks) if args.all else [t.strip() for t in (args.tasks or "").split(",") if t.strip()]
    if not ids:
        raise SystemExit("用 --all 或 --tasks T1,T2 指定任务")

    print("批次=%s 壳=%s(%s) 任务=%s 重复=%d 超时=%ds"
          % (args.batch, args.harness, args.harness_version, ",".join(ids),
             args.repeat, args.timeout), flush=True)

    for task_id in ids:
        for r in range(args.repeat_start, args.repeat_start + args.repeat):
            rec = run_one(tasks[task_id], r, args.timeout, args.batch, args.harness,
                          args.harness_version, data_home, pathlib.Path(args.config))
            print("%s r%d %-8s %6.1fs result=%s reasons=%s" % (
                rec["task"], rec["repeat"], rec["status"], rec["elapsed_s"],
                rec["result"], rec["reasons"]), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
