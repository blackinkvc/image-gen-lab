"""冒烟：用 Cherry 打包的 pi 引擎跑单个任务，确认链路通。

只用标准库。沙箱、任务集、判分都复用 harness 现有件。
"""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SANDBOX = ROOT / "sandbox"
EXE = Path(os.environ["LOCALAPPDATA"]) / "Programs/Cherry Studio/Cherry Studio.exe"
CLI = Path(os.environ["LOCALAPPDATA"]) / "Programs/Cherry Studio/resources/app.asar/node_modules/@earendil-works/pi-coding-agent/dist/bundle/cli.js"
AGENT_DIR = ROOT / "cfg" / "pi-agent"
MODEL = "harness-lms/huihui-qwen3.5-35b-a3b-abliterated"


def load_prompt(task_id: str) -> str:
    data = json.loads((ROOT / "tasks" / "tasks.json").read_text(encoding="utf-8"))
    for t in data["tasks"]:
        if t["id"] == task_id:
            return t["prompt"]
    raise SystemExit("no such task: " + task_id)


def main() -> int:
    task_id = sys.argv[1] if len(sys.argv) > 1 else "T1"
    timeout = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    out_dir = ROOT / "probe" / "cherry"
    out_dir.mkdir(parents=True, exist_ok=True)

    subprocess.run([sys.executable, "judge.py", "reset"], cwd=str(ROOT),
                   capture_output=True, text=True)

    env = dict(os.environ, ELECTRON_RUN_AS_NODE="1", PI_CODING_AGENT_DIR=str(AGENT_DIR))
    cmd = [str(EXE), str(CLI),
           "--agent-dir", str(AGENT_DIR),
           "--model", MODEL,
           "--print", "--no-session",
           "--mode", "json"]

    t0 = time.time()
    try:
        p = subprocess.run(cmd, input=load_prompt(task_id), cwd=str(SANDBOX), env=env,
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        rc, out, err = p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired as exc:
        rc, out, err = None, (exc.stdout or ""), "TIMEOUT"
    elapsed = round(time.time() - t0, 1)

    (out_dir / f"{task_id}.stdout.log").write_text(out or "", encoding="utf-8", newline="\n")
    (out_dir / f"{task_id}.stderr.log").write_text(err or "", encoding="utf-8", newline="\n")

    # 从 json 事件流里取 assistant 的正文。
    # pi 的 schema：turn_end / message_end 携带 message.content = [{type: text|thinking}, ...]，
    # 正文是 type=text 的那些片段；thinking 不算答案。
    texts, events, sys_chars, tool_chars = [], 0, 0, 0
    for line in (out or "").splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            d = json.loads(line)
        except Exception:
            continue
        events += 1
        t = d.get("type") or ""

        if t == "agent_end":
            for m in d.get("messages") or []:
                if m.get("role") == "system":
                    sec = m.get("sections") or {}
                    sys_chars = len(sec.get("preamble") or "")
                    tool_chars = len(sec.get("tools") or "")
            continue

        msg = d.get("message")
        # 只取 turn_end：message_end 是同一段的增量收尾，两个都收会得到重复正文。
        if t == "turn_end" and isinstance(msg, dict) and msg.get("role") == "assistant":
            for part in msg.get("content") or []:
                if isinstance(part, dict) and part.get("type") == "text":
                    texts.append(part.get("text", ""))
    answer = "\n".join(x for x in texts if x).strip()
    (out_dir / f"{task_id}.answer.txt").write_text(answer, encoding="utf-8", newline="\n")

    print(f"task={task_id} rc={rc} elapsed={elapsed}s events={events} answer_bytes={len(answer)}")
    print("--- stderr tail ---")
    print((err or "")[-600:])
    print("--- answer head ---")
    print(answer[:600])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
