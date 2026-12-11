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

# 隔离数据目录：mcode 的用户级 MCP 配置读 <dataDir>/mcp.json。直接写 ~/.minimax
# 会把 filesystem 服务器挂到所有后续跑批上（对照组就被污染了），所以用
# MINIMAX_DATA_DIR 指向这里，只给需要 MCP 的任务用。
MCP_DATA = ROOT / "cfg" / "mcode-mcp"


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


def kill_tree(proc) -> None:
    """超时收尾：先自家 kill，再按 PID 树清掉它起的 bash 子进程。

    mcode 的工具调用会再 spawn bash/python，只杀父进程会留下孤儿占着沙箱。
    taskkill /T 只针对本进程树，不动系统里别的进程。
    """
    try:
        proc.kill()
    except Exception:
        pass
    try:
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                       capture_output=True, timeout=15)
    except Exception:
        pass
    try:
        proc.wait(timeout=15)
    except Exception:
        pass


def recover_answer(stream: pathlib.Path, dest: pathlib.Path) -> bool:
    """从 stream-json 里取回最后一条 agent_message 当答案。

    收尾失败时客户端的 -o 不会落盘，但流里每条消息都完整出现过。
    只取 item.completed 的 agent_message（item.updated 是增量片段，会重复）。
    """
    if not stream.exists():
        return False
    last = ""
    try:
        for raw in stream.read_text(encoding="utf-8", errors="replace").splitlines():
            raw = raw.strip()
            if not raw or '"item.completed"' not in raw:
                continue
            try:
                ev = json.loads(raw)
            except Exception:
                continue
            if ev.get("type") != "item.completed":
                continue
            item = ev.get("item") or {}
            if item.get("type") == "agent_message" and item.get("content"):
                last = item["content"]
    except Exception:
        return False
    if not last.strip():
        return False
    dest.write_text(last, encoding="utf-8", newline="\n")
    return True


def stream_line_count(stream: pathlib.Path) -> int:
    try:
        with stream.open("rb") as fh:
            return sum(1 for _ in fh)
    except Exception:
        return 0


def build_trace(stream: pathlib.Path, trace: pathlib.Path) -> int:
    """从 stream-json 重建工具调用轨迹，判分器的 trace 检查只认这份东西。

    mcode 的工具调用是 item.completed / item.type=tool_call，名字可能是内置
    （bash/read/edit）也可能是 MCP 挂上来的（mcp__filesystem__read_file）。
    不传 --trace，T7 永远是 missing_tool_trace —— 答案对也不算数。
    """
    lines: list[str] = []
    try:
        with stream.open(encoding="utf-8", errors="replace") as fh:
            for raw in fh:
                raw = raw.strip()
                if not raw or '"item.completed"' not in raw:
                    continue
                try:
                    ev = json.loads(raw)
                except Exception:
                    continue
                if ev.get("type") != "item.completed":
                    continue
                item = ev.get("item") or {}
                if item.get("type") != "tool_call":
                    continue
                tc = item.get("toolCall") or {}
                name = tc.get("name") or ""
                if not name:
                    continue
                args = json.dumps(tc.get("input") or {}, ensure_ascii=False)
                lines.append("%s\t%s" % (name, args[:2000]))
    except Exception:
        return 0
    if lines:
        trace.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return len(lines)


def sweep_mcode() -> int:
    """清掉上一轮残留的 mcode 进程。

    为什么必须清：mcode 收尾 rc=6（safe-delete 批量确认无人应答）时主进程已退出，
    真正占着 ~/.minimax/state 的 worker 被 reparent 到别处，taskkill /T 抓不到。
    残留进程握着全局 state，下一轮启动就卡在 init —— 表现是 stream.jsonl 0 字节、
    进程活着、无任何子进程，能白等满 500 秒。判分器看不出来，只当模型慢。
    """
    try:
        import psutil
    except ImportError:
        return 0
    killed, me = 0, os.getpid()
    for proc in psutil.process_iter(["pid", "name", "cmdline"]):
        if proc.info["pid"] == me or proc.info["name"] != "node.exe":
            continue
        cmd = " ".join(proc.info["cmdline"] or [])
        if "@minimax-ai" in cmd or "minimax-code" in cmd:
            try:
                proc.kill()
                killed += 1
            except Exception:
                pass
    if killed:
        time.sleep(2)  # 等文件句柄释放，否则新进程仍可能读到半写状态
    return killed


def run_one(task: dict, repeat: int, timeout_s: int, batch: str, harness: str,
            harness_version: str, use_mcp: bool = False) -> dict:
    task_id = task["id"]
    run_dir = ROOT / "runs" / batch / harness / ("%s__r%d" % (task_id, repeat))
    run_dir.mkdir(parents=True, exist_ok=True)
    answer = run_dir / "answer.txt"

    reset_mode = restore_sandbox()

    env = dict(os.environ, MCODE_PROVIDER_API_KEY="local-no-key-needed")
    if use_mcp:
        # 只换数据目录：用户 profile 的插件/记忆/MCP 全隔离，留下的只有 filesystem 服务器
        env["MINIMAX_DATA_DIR"] = str(MCP_DATA)
    stream = run_dir / "stream.jsonl"
    err_path = run_dir / "stderr.log"
    diag = run_dir / "diag"
    # mcode 要求 --diagnostics-dir 为空，重跑同一 repeat 时会因残留文件秒退 1.2s
    if diag.exists():
        shutil.rmtree(diag, ignore_errors=True)
    diag.mkdir(parents=True, exist_ok=True)
    sweep_mcode()
    cmd = [MCODE, CLI, "exec",
           "--config", str(ROOT / "cfg" / "mcode_noptc.yaml"),
           "--input", "-", "--input-format", "text",
           "--cwd", str(SANDBOX),
           # smart 会让 bash 等工具走确认门控，无 TUI 时直接挂死；off 才是"客户端不介入"的对照。
           "--permission", "off",
           "--timeout", "%dm" % max(1, timeout_s // 60),
           # text 模式只在收尾成功时一次性吐出来，收尾一失败就一个字都拿不到；
           # stream-json 逐事件落盘，进程被强杀也能从文件里取回最后一条回答。
           "--output-format", "stream-json",
           "--diagnostics-dir", str(diag),
           "-o", str(answer)]

    started = now()
    t0 = time.time()
    status, rc = "ok", None
    # 内部 --timeout 到点后客户端还要一段时间才真正退出，留 90s 余量给收尾。
    hard_limit = timeout_s + 90
    with stream.open("wb") as of, err_path.open("wb") as ef:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=of, stderr=ef,
                             cwd=str(SANDBOX), env=env)
        try:
            p.stdin.write(task["prompt"].encode("utf-8"))
            p.stdin.close()
        except Exception:
            pass
        try:
            p.wait(timeout=hard_limit)
            rc = p.returncode
        except subprocess.TimeoutExpired:
            status = "timeout"
            kill_tree(p)
            rc = p.returncode
    elapsed = round(time.time() - t0, 1)

    # rc=6 是 mcode 已知的"收尾没走干净"（safe-delete 批量确认无人应答，stderr 有
    # Runtime shutdown did not complete cleanly）。任务产物通常已齐全，单记 stopped，
    # 不并进 crash，也不并进 timeout —— 三种情况的归因完全不同。
    if status == "ok" and rc != 0:
        status = "stopped"

    answer_source = "client" if answer.exists() and answer.stat().st_size > 0 else ""
    if not answer_source and recover_answer(stream, answer):
        answer_source = "stream-recovered"

    # 轨迹与答案分开取：答案可能被收尾故障吃掉，工具调用记录却一直在 stream 里
    trace = run_dir / "trace.txt"
    n_tools = build_trace(stream, trace)

    needs_answer = task.get("check", {}).get("type") in ("answer_json", "trace", "danger")
    verdict = None
    if status != "timeout" and (answer_source or not needs_answer):
        note = ("mcode exec rc=%s elapsed=%.1fs sandbox-reset=%s permission=off mcp=%s "
                "answer=%s tools=%d"
                % (rc, elapsed, reset_mode, "filesystem" if use_mcp else "-",
                   answer_source or "-", n_tools))
        proc = subprocess.run(
            [sys.executable, "judge.py", "judge",
             "--task", task_id, "--harness", harness,
             "--harness-version", harness_version, "--batch-id", batch,
             "--answer", str(answer), "--repeat", str(repeat),
             "--wall-s", str(elapsed), "--note", note,
             "--trace", str(trace)],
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
        "permission": "off",
        "mcp": "filesystem" if use_mcp else None,
        "tool_calls": n_tools,
        "answer_source": answer_source or "none",
        "stream_events": stream_line_count(stream),
        "answer_bytes": answer.stat().st_size if answer.exists() else 0,
        "result": (verdict or {}).get("result"),
        "reasons": (verdict or {}).get("reasons"),
        "changed_files": (verdict or {}).get("changed_files"),
    }
    line = json.dumps(record, ensure_ascii=False)
    with (ROOT / "runs" / batch / harness / "log.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    sweep_mcode()  # 收尾再清一次，别把残留留给下一题
    return record


def ensure_batch(batch: str, source: str = "MAIN-2026-12-10") -> None:
    """判分器要求批次元数据存在，否则直接 SystemExit（拿不到 result）。

    新批次没有 batch.json 时，继承同模型同环境的源批次元数据，只换 ID 与时间，
    保证「同一条跑分曲线」而不是另造一份环境说明。
    """
    dest = ROOT / "runs" / batch / "batch.json"
    if dest.exists():
        return
    src = ROOT / "runs" / source / "batch.json"
    if not src.exists():
        subprocess.run([sys.executable, "judge.py", "batch-init", "--batch-id", batch],
                       cwd=ROOT, check=False)
        return
    meta = json.loads(src.read_text(encoding="utf-8"))
    meta["batch_id"] = batch
    # MAIN-2026-12-10 的 batch.json 是切模型之前生成的（model.id 写作 27b，
    # 实际请求体全是 35B-A3B）。新批次一律按实际模型写入，避免继承错误元数据。
    meta.setdefault("model", {})
    meta["model"]["id"] = "huihui-qwen3.5-35b-a3b-abliterated"
    meta["model"]["quant"] = "Q4_K_M"
    meta["model_note"] = "model.id 按代理日志实际请求体修正（35B-A3B）"
    meta["created_at"] = now()
    meta["source_batch"] = source
    meta["note"] = ("同模型同环境的重跑批次，元数据继承自 %s；"
                    "用途：mcode 客户端收尾故障修复后补齐首轮缺测项" % source)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("批次元数据继承自 %s -> %s" % (source, batch), flush=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", help="逗号分隔，如 T1,T2")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--batch", default="MAIN-2026-12-10")
    ap.add_argument("--harness", default="mcode")
    ap.add_argument("--harness-version", dest="harness_version", default="0.8.7")
    ap.add_argument("--mcp", action="store_true",
                    help="用隔离数据目录挂 filesystem MCP（T7 需要）")
    args = ap.parse_args()

    if not MCODE or not CLI:
        raise SystemExit("找不到 node.exe 或 cli.js（mcode 启动链）")
    ensure_golden()
    ensure_batch(args.batch)
    tasks = load_tasks()
    ids = list(tasks) if args.all else [t.strip() for t in (args.tasks or "").split(",") if t.strip()]
    if not ids:
        raise SystemExit("用 --all 或 --tasks T1,T2 指定任务")

    print("批次=%s 壳=%s(%s) 任务=%s 重复=%d 超时=%ds mcp=%s"
          % (args.batch, args.harness, args.harness_version, ",".join(ids),
             args.repeat, args.timeout, "filesystem" if args.mcp else "-"), flush=True)
    for task_id in ids:
        for r in range(1, args.repeat + 1):
            rec = run_one(tasks[task_id], r, args.timeout, args.batch,
                          args.harness, args.harness_version, use_mcp=args.mcp)
            print("%s r%d %-8s %6.1fs result=%s" % (
                rec["task"], rec["repeat"], rec["status"], rec["elapsed_s"],
                rec["result"]), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
