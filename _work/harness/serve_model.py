"""起停被测模型，保证每次的加载参数一字不差。

为什么需要它：6 个模型要依次换载，手工敲 --jinja --chat-template-kwargs 这类
长参数很容易漏一项，漏了就等于两轮测试不同配置，数据直接不可比。

用法：
  python serve_model.py status
  python serve_model.py stop
  python serve_model.py start --model <gguf 绝对路径> --alias <短名>
  python serve_model.py start --model ... --alias ... --ctx 131072 --thinking on
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
BIN = pathlib.Path(r"C:\Users\pamphile\.lmstudio\extensions\backends"
                   r"\llama.cpp-win-x86_64-vulkan-avx2-2.86.1\llama-server.exe")
ENDPOINT = "http://127.0.0.1:1234"

# 固定下来的运行参数。改这里就等于改实验条件，改完必须重跑基线。
BASE_ARGS = [
    "-ngl", "999",
    "-fa", "on",
    "--host", "127.0.0.1",
    "--port", "1234",
    "--jinja",
]


def running_pids() -> list[str]:
    """1234 端口上的监听进程（llama-server）。"""
    out = subprocess.run(["netstat", "-ano"], capture_output=True, text=True,
                         errors="ignore").stdout
    pids = set()
    for line in out.splitlines():
        if ":1234" in line and "LISTENING" in line:
            parts = line.split()
            if parts:
                pids.add(parts[-1])
    return sorted(pids)


def stop() -> None:
    pids = running_pids()
    if not pids:
        print("1234 上没有监听进程")
        return
    for pid in pids:
        subprocess.run(["taskkill", "/PID", pid, "/F"], capture_output=True)
    # 等 RSS 真的掉下去再返回，否则接着起新模型会撞显存。
    for _ in range(30):
        time.sleep(1)
        if not running_pids():
            print(f"已停（pid={','.join(pids)}）")
            return
    print(f"警告：pid={','.join(pids)} 仍未退出", file=sys.stderr)


def models() -> list[str]:
    try:
        with urllib.request.urlopen(f"{ENDPOINT}/v1/models", timeout=3) as r:
            return [m["id"] for m in json.load(r).get("data", [])]
    except Exception:
        return []


def gpu_gb() -> str:
    """当前 llama-server 的显存占用（专用内存），采不到就返回 ?"""
    pids = running_pids()
    if not pids:
        return "?"
    # InstanceName 形如 pid_110424_luid_0x..._phys_0，按 pid 精确匹配，
    # 否则会把别的进程（虚拟显示器之类）的占用一起扫进来。
    pat = "^pid_(" + "|".join(pids) + ")_"
    try:
        out = subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             "(Get-Counter '\\GPU Process Memory(*)\\Dedicated Usage' "
             "-ErrorAction SilentlyContinue).CounterSamples | "
             f"Where-Object {{$_.InstanceName -match '{pat}'}} | "
             "ForEach-Object { [math]::Round($_.CookedValue/1GB,1) }"],
            capture_output=True, text=True, errors="ignore").stdout
        vals = [v.strip() for v in out.split() if v.strip()]
        return "/".join(vals) if vals else "?"
    except Exception:
        return "?"


def start(model: str, alias: str, ctx: int, thinking: str, timeout: int,
          extra: str = "") -> int:
    if not pathlib.Path(model).exists():
        print(f"模型不存在：{model}", file=sys.stderr)
        return 2
    if running_pids():
        stop()

    # auto = 一个模板参数都不传，跟榜单既有 10 个模型完全同构（它们全靠
    # 请求体里的 reasoning_effort:"none" 关思考）。要跟榜单比就必须用这个，
    # 传 enable_thinking 是另一套条件。
    cmd = [str(BIN), "-m", model, "-c", str(ctx), *BASE_ARGS, "-a", alias]
    if thinking != "auto":
        kwargs = {"enable_thinking": thinking == "on"}
        cmd += ["--chat-template-kwargs", json.dumps(kwargs, separators=(",", ":"))]
    # 少数架构（如扩散式的 llada）要额外的 --diffusion-* 参数，由队列原样传进来
    if extra:
        cmd += extra.split()
    print("启动:", " ".join(cmd[:6]), f"... -a {alias}")
    log = ROOT / "runs" / f"serve-{alias}.log"
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "w", encoding="utf-8", errors="ignore") as f:
        proc = subprocess.Popen(cmd, stdout=f, stderr=subprocess.STDOUT)

    t0 = time.time()
    while time.time() - t0 < timeout:
        if proc.poll() is not None:
            print(f"进程已退出，rc={proc.returncode}，看日志：{log}", file=sys.stderr)
            return 1
        if models():
            took = round(time.time() - t0, 1)
            print(f"就绪：{models()} | 加载 {took}s | 显存 {gpu_gb()} GB")
            return 0
        time.sleep(2)
    print(f"超时 {timeout}s 仍未就绪，看日志：{log}", file=sys.stderr)
    return 1


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    sub.add_parser("stop")
    st = sub.add_parser("start")
    st.add_argument("--model", required=True)
    st.add_argument("--alias", required=True)
    st.add_argument("--ctx", type=int, default=32768)
    st.add_argument("--thinking", choices=["auto", "off", "on"], default="auto")
    st.add_argument("--timeout", type=int, default=300)
    st.add_argument("--extra", default="", help="附加给 llama-server 的参数，原样追加")
    a = ap.parse_args()

    if a.cmd == "status":
        print("pids:", running_pids() or "无")
        print("models:", models() or "无")
        print("gpu:", gpu_gb(), "GB")
        return 0
    if a.cmd == "stop":
        stop()
        return 0
    return start(a.model, a.alias, a.ctx, a.thinking, a.timeout, a.extra)


if __name__ == "__main__":
    raise SystemExit(main())
