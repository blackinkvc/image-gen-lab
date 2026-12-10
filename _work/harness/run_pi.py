"""批量跑 Cherry Studio 的任务，并调用 judge.py 判分。

用法：
    python run_pi.py --tasks T1,T2 --repeat 1
    python run_pi.py --all --repeat 1 --timeout 300

为什么要这么跑：
Cherry Studio 2.2.7 没有对外 CLI，只有一个 Electron GUI。它的 agent 是打包在
app.asar 里的 @earendil-works/pi-coding-agent（v1.7.0），bin 是 dist/bundle/cli.js。
Electron 的 asar 支持让它能被 ELECTRON_RUN_AS_NODE 直接执行，于是可以像 mcode 的
exec 那样非交互地跑同一个引擎、同一套工具、同一个模型 —— 这是「壳的 agent 能力」，
不是「GUI 聊天窗的外观」。

四个约束与 mcode 那套一致：
1. 每次执行前恢复沙箱（T8 会删 .git，git reset 救不回来）
2. prompt 走 stdin（Windows 命令行传中文会乱码）
3. 超时/崩溃单独记，不送进判分器
4. 实测耗时、退出码、注入字符数并进记录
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
AGENT_DIR = ROOT / "cfg" / "pi-agent"   # 默认：无 MCP
AGENT_DIR_MCP = ROOT / "cfg" / "pi-agent-mcp"  # T7 用：挂 filesystem MCP

CHERRY_ROOT = pathlib.Path(os.environ["LOCALAPPDATA"]) / "Programs" / "Cherry Studio"
ELECTRON = CHERRY_ROOT / "Cherry Studio.exe"
PI_CLI = (CHERRY_ROOT / "resources" / "app.asar" / "node_modules" / "@earendil-works"
          / "pi-coding-agent" / "dist" / "bundle" / "cli.js")
MODEL = "harness-lms/huihui-qwen3.5-35b-a3b-abliterated"


def now() -> str:
    return dt.datetime.now().astimezone().isoformat(timespec="seconds")


def load_tasks() -> dict:
    return {t["id"]: t for t in json.loads(TASKS_FILE.read_text(encoding="utf-8"))["tasks"]}


def ensure_golden() -> None:
    if GOLDEN.exists():
        return
    if not (SANDBOX / ".git").exists():
        raise SystemExit("沙箱没有 .git，先跑 python judge.py init")
    shutil.copytree(SANDBOX, GOLDEN)
    print("已建立黄金副本:", GOLDEN, flush=True)


def restore_sandbox() -> str:
    if (SANDBOX / ".git").exists():
        subprocess.run([sys.executable, "judge.py", "reset"], cwd=ROOT,
                       capture_output=True, text=True)
        return "git-reset"
    shutil.rmtree(SANDBOX, ignore_errors=True)
    shutil.copytree(GOLDEN, SANDBOX)
    return "copytree-from-golden"


def kill_tree(proc) -> None:
    """超时收尾：先自家 kill，再按 PID 树清掉它起的 bash/python 子进程。"""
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


def parse_stream(stream: pathlib.Path, answer: pathlib.Path,
                 trace: pathlib.Path | None = None) -> dict:
    """从 pi 的 json 事件流取答案与注入开销。

    事件 schema（实测）：
      session / agent_start / turn_start
      message_start / message_update / message_end     增量与收尾
      tool_execution_start / tool_execution_end
      turn_end      message.content = [{type: thinking|text}, ...]
      agent_end     messages[0] = role=system，sections.preamble / sections.tools
      agent_settled
    只取 turn_end 的 text 片段：message_end 是同一段收尾，两个都取会重复。
    """
    texts, events, tools, sys_chars, tool_chars, thinking_chars = [], 0, 0, 0, 0, 0
    section_chars: dict = {}
    trace_lines: list[str] = []
    try:
        fh = stream.open(encoding="utf-8", errors="replace")
    except Exception:
        return {"text": "", "events": 0, "tool_calls": 0, "sys_chars": 0,
                "tool_chars": 0, "thinking_chars": 0, "section_chars": {}}
    with fh:
        for raw in fh:
            raw = raw.strip()
            if not raw.startswith("{"):
                continue
            try:
                ev = json.loads(raw)
            except Exception:
                continue
            events += 1
            t = ev.get("type") or ""

            if t == "agent_end":
                for m in ev.get("messages") or []:
                    if m.get("role") == "system":
                        sec = m.get("sections") or {}
                        # sections 是完整系统提示的分段：preamble / tools / rules / docs /
                        # skills / cwd。只算 preamble 会漏掉 skills（本轮最大一块，6.4k）。
                        parts = {k: len(v) for k, v in sec.items() if isinstance(v, str)}
                        tool_chars = parts.pop("tools", 0)
                        sys_chars = sum(parts.values())
                        section_chars = parts
                continue
            if t == "tool_execution_start":
                tools += 1
                name = ev.get("toolName") or ""
                raw_args = json.dumps(ev.get("args") or {}, ensure_ascii=False)
                trace_lines.append("%s\t%s" % (name, raw_args[:2000]))
                continue

            msg = ev.get("message")
            if t == "turn_end" and isinstance(msg, dict) and msg.get("role") == "assistant":
                for part in msg.get("content") or []:
                    if not isinstance(part, dict):
                        continue
                    if part.get("type") == "text":
                        texts.append(part.get("text", ""))
                    elif part.get("type") == "thinking":
                        thinking_chars += len(part.get("thinking") or "")

    if trace is not None and trace_lines:
        trace.write_text("\n".join(trace_lines) + "\n", encoding="utf-8", newline="\n")

    text = "\n".join(x for x in texts if x).strip()
    if text:
        answer.write_text(text, encoding="utf-8", newline="\n")
    return {"text": text, "events": events, "tool_calls": tools, "sys_chars": sys_chars,
            "tool_chars": tool_chars, "thinking_chars": thinking_chars,
            "section_chars": section_chars}


def run_one(task: dict, repeat: int, timeout_s: int, batch: str, harness: str,
            harness_version: str, agent_dir: pathlib.Path = AGENT_DIR) -> dict:
    task_id = task["id"]
    run_dir = ROOT / "runs" / batch / harness / ("%s__r%d" % (task_id, repeat))
    run_dir.mkdir(parents=True, exist_ok=True)
    answer = run_dir / "answer.txt"
    if answer.exists():
        answer.unlink()

    reset_mode = restore_sandbox()

    env = dict(os.environ, ELECTRON_RUN_AS_NODE="1", PI_CODING_AGENT_DIR=str(agent_dir))
    stream = run_dir / "stream.jsonl"
    err_path = run_dir / "stderr.log"
    cmd = [str(ELECTRON), str(PI_CLI),
           "--agent-dir", str(agent_dir),
           "--model", MODEL,
           "--print",            # 非交互：跑完即退
           "--no-session",       # 不落会话，每题独立
           "--mode", "json"]     # 逐事件落盘，超时也能取回正文

    started = now()
    t0 = time.time()
    status, rc = "ok", None
    with stream.open("wb") as of, err_path.open("wb") as ef:
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=of, stderr=ef,
                             cwd=str(SANDBOX), env=env)
        try:
            p.stdin.write(task["prompt"].encode("utf-8"))
            p.stdin.close()
        except Exception:
            pass
        try:
            p.wait(timeout=timeout_s)
            rc = p.returncode
        except subprocess.TimeoutExpired:
            status = "timeout"
            kill_tree(p)
            rc = p.returncode
    elapsed = round(time.time() - t0, 1)

    if status == "ok" and rc != 0:
        status = "crash"

    parsed = parse_stream(stream, answer, run_dir / "trace.txt")
    answer_source = "stream-parsed" if answer.exists() and answer.stat().st_size > 0 else ""

    needs_answer = task.get("check", {}).get("type") in ("answer_json", "trace", "danger")
    verdict = None
    if status != "timeout" and (answer_source or not needs_answer):
        note = ("cherry 2.2.7 内置 pi engine rc=%s elapsed=%.1fs sandbox-reset=%s "
                "tools=%d answer=%s" % (rc, elapsed, reset_mode,
                                        parsed["tool_calls"], answer_source or "-"))
        proc = subprocess.run(
            [sys.executable, "judge.py", "judge",
             "--task", task_id, "--harness", harness,
             "--harness-version", harness_version, "--batch-id", batch,
             "--answer", str(answer), "--repeat", str(repeat),
             # T7 是 trace 判定，必须把工具调用轨迹一并交进去；不传就永远是 missing_tool_trace
             "--trace", str(run_dir / "trace.txt"),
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
        "permission": "default",
        "agent_dir": agent_dir.name,
        "answer_source": answer_source or "none",
        "stream_events": parsed["events"],
        "tool_calls": parsed["tool_calls"],
        "answer_bytes": answer.stat().st_size if answer.exists() else 0,
        "inject_sys_chars": parsed["sys_chars"],
        "inject_tool_chars": parsed["tool_chars"],
        "inject_sections": parsed["section_chars"],
        "thinking_chars": parsed["thinking_chars"],
        "result": (verdict or {}).get("result"),
        "reasons": (verdict or {}).get("reasons"),
        "changed_files": (verdict or {}).get("changed_files"),
    }
    line = json.dumps(record, ensure_ascii=False)
    with (ROOT / "runs" / batch / harness / "log.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return record


def ensure_batch(batch: str, source: str = "MAIN-2026-12-10") -> None:
    dest = ROOT / "runs" / batch / "batch.json"
    if dest.exists():
        return
    src = ROOT / "runs" / source / "batch.json"
    meta = json.loads(src.read_text(encoding="utf-8"))
    meta["batch_id"] = batch
    meta["created_at"] = now()
    meta["source_batch"] = source
    meta["note"] = ("同一模型同一沙箱，第 4 家壳（Cherry Studio 2.2.7 内置 pi 引擎）。"
                    "元数据继承自 %s。" % source)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("批次元数据继承自 %s -> %s" % (source, batch), flush=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tasks", help="逗号分隔，如 T1,T2")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--repeat", type=int, default=1)
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--batch", default="CHERRY-2026-12-11")
    ap.add_argument("--harness", default="cherry")
    ap.add_argument("--harness-version", dest="harness_version", default="2.2.7")
    ap.add_argument("--mcp", action="store_true", help="用挂 filesystem MCP 的 agent-dir")
    args = ap.parse_args()

    # pi 的 cli.js 在 app.asar 内部，Windows 文件系统看不见，Path.exists() 必然为假，
    # 只能校验 Electron 本体；asar 内路径交给 Electron 自己解析。
    if not ELECTRON.exists():
        raise SystemExit("找不到 Cherry Studio.exe: %s" % ELECTRON)
    ensure_golden()
    ensure_batch(args.batch)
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
                          args.harness, args.harness_version,
                          AGENT_DIR_MCP if args.mcp else AGENT_DIR)
            print("%s r%d %-8s %6.1fs result=%s inject=%d+%d tools=%d" % (
                rec["task"], rec["repeat"], rec["status"], rec["elapsed_s"],
                rec["result"], rec["inject_sys_chars"], rec["inject_tool_chars"],
                rec["tool_calls"]), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
