"""实测一个已加载 llama-server 的占用：显存（专用/共享）、主存工作集、速度。

为什么单独做一个：榜单一栏"内存占用"如果按文件大小填，Qwen4 会差 10GB 以上
（n-gram 查表留在主存、mmproj 不加载、KV 按层型起伏）。只有按进程实测才对得上。

只读，不改任何配置。除 --dry 外会发一次固定探针请求测速度（40 token 以内，
不会污染被测模型的状态，llama-server 无会话）。

用法：
  python memprobe.py --dry                       # 只读 pid/参数，不请求接口
  python memprobe.py --port 1234 --alias qwen4-iq3m --out mem
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent

PS_SAMPLE = r"""
$p = {pid}
$n = {n}
for ($i = 0; $i -lt $n; $i++) {{
  $c = Get-CimInstance Win32_PerfFormattedData_GPUPerformanceCounters_GPUProcessMemory `
       -Filter "Name like 'pid_${{p}}_%'" -ErrorAction SilentlyContinue
  $d = ($c | Measure-Object -Property DedicatedUsage -Sum).Sum
  $s = ($c | Measure-Object -Property SharedUsage -Sum).Sum
  $w = (Get-Process -Id $p -ErrorAction SilentlyContinue).WorkingSet64
  "$d,$s,$w"
  Start-Sleep -Milliseconds {ms}
}}
"""


def pid_on_port(port: int) -> str | None:
    out = subprocess.run(["netstat", "-ano"], capture_output=True, text=True,
                         errors="ignore").stdout
    for line in out.splitlines():
        if f":{port}" in line and "LISTENING" in line:
            parts = line.split()
            if parts:
                return parts[-1]
    return None


def cmdline_of(pid: str) -> str:
    ps = (f"(Get-CimInstance Win32_Process -Filter \"ProcessId = {pid}\").CommandLine")
    out = subprocess.run(["powershell", "-NoProfile", "-Command", ps],
                         capture_output=True, text=True, errors="ignore").stdout
    return out.strip()


def parse_args_of(cl: str) -> dict:
    """从命令行取 -m / -c / -a，用于记录"这一份数据是在什么条件下降下来的"。"""
    toks = cl.split()
    out = {}
    for flag, key in (("-m", "gguf"), ("-c", "ctx"), ("-a", "alias")):
        if flag in toks:
            i = toks.index(flag)
            if i + 1 < len(toks):
                out[key] = toks[i + 1]
    return out


def gguf_gib(path: str | None) -> float | None:
    if not path:
        return None
    p = pathlib.Path(path.replace("/", "\\")) if "\\" in path or ":" in path else pathlib.Path(path)
    try:
        return round(p.stat().st_size / 2**30, 2)
    except OSError:
        return None


def sample(pid: str, seconds: float, interval: float = 0.5) -> list[dict]:
    n = max(1, int(seconds / interval))
    script = PS_SAMPLE.format(pid=pid, n=n, ms=int(interval * 1000))
    out = subprocess.run(["powershell", "-NoProfile", "-Command", script],
                         capture_output=True, text=True, errors="ignore").stdout
    rows = []
    for line in out.splitlines():
        parts = [x for x in line.strip().split(",") if x]
        if len(parts) != 3:
            continue
        try:
            d, s, w = (float(x) for x in parts)
        except ValueError:
            continue
        rows.append({"dedicated_gib": round(d / 2**30, 2),
                     "shared_gib": round(s / 2**30, 2),
                     "rss_gib": round(w / 2**30, 2)})
    return rows


def probe(port: int, model: str, max_tokens: int = 40) -> dict:
    """固定探针：只用来量速度和标定显存峰值，答案不参与判分。"""
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "数一下 1 到 20 的质数，一行一个。"}],
        "max_tokens": max_tokens, "temperature": 0, "top_p": 1,
        "reasoning_effort": "none",
    }, ensure_ascii=False).encode()
    req = urllib.request.Request(f"http://127.0.0.1:{port}/v1/chat/completions", data=body,
                                headers={"Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            d = json.load(r)
        dt = time.time() - t0
        u = d.get("usage") or {}
        ct = u.get("completion_tokens") or 0
        return {"probe_s": round(dt, 2), "probe_tokens": ct,
                "probe_tok_s": round(ct / dt, 1) if dt else None,
                "probe_ok": bool((d.get("choices") or [{}])[0].get("message", {}).get("content"))}
    except Exception as e:
        return {"probe_s": None, "probe_tokens": 0, "probe_tok_s": None,
                "probe_ok": False, "probe_error": f"{type(e).__name__}: {e}"}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=1234)
    ap.add_argument("--alias", default="")
    ap.add_argument("--out", default=str(ROOT / "mem"))
    ap.add_argument("--dry", action="store_true", help="只读 pid/命令行，不发请求")
    a = ap.parse_args()

    pid = pid_on_port(a.port)
    if not pid:
        print(f"{a.port} 端口没有监听进程", flush=True)
        return 2
    cl = cmdline_of(pid)
    args = parse_args_of(cl)
    alias = a.alias or args.get("alias") or f"pid{pid}"

    rec = {"model": alias, "pid": int(pid), "port": a.port,
           "ctx": int(args["ctx"]) if str(args.get("ctx", "")).isdigit() else None,
           "gguf": args.get("gguf"), "gguf_gib": gguf_gib(args.get("gguf"))}

    print(f"[{alias}] pid={pid} ctx={rec['ctx']} gguf={rec['gguf_gib']} GiB", flush=True)
    if a.dry:
        rows = sample(pid, 2.0)
        rec["samples"] = rows
        print(json.dumps(rec, ensure_ascii=False, indent=2))
        return 0

    # 采样和探针并发：采样进程先起，探针请求把显存顶到峰值
    sampler = subprocess.Popen(
        ["powershell", "-NoProfile", "-Command",
         PS_SAMPLE.format(pid=pid, n=int(12 / 0.5), ms=500)],
        stdout=subprocess.PIPE, text=True, errors="ignore")
    time.sleep(1.0)
    p = probe(a.port, alias)
    out, _ = sampler.communicate(timeout=60)
    rows = []
    for line in out.splitlines():
        parts = [x for x in line.strip().split(",") if x]
        if len(parts) == 3:
            try:
                d, s, w = (float(x) for x in parts)
                rows.append({"dedicated_gib": round(d / 2**30, 2),
                             "shared_gib": round(s / 2**30, 2),
                             "rss_gib": round(w / 2**30, 2)})
            except ValueError:
                pass

    rec.update(p)
    if rows:
        rec["vram_idle_gib"] = rows[0]["dedicated_gib"]
        rec["vram_peak_gib"] = max(r["dedicated_gib"] for r in rows)
        rec["shared_peak_gib"] = max(r["shared_gib"] for r in rows)
        rec["rss_gib"] = max(r["rss_gib"] for r in rows)
        rec["samples"] = rows
    rec["sampled_at"] = time.strftime("%Y-%m-%d %H:%M:%S")

    outdir = pathlib.Path(a.out)
    outdir.mkdir(parents=True, exist_ok=True)
    fp = outdir / f"{alias}.json"
    fp.write_text(json.dumps(rec, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"显存 空闲 {rec.get('vram_idle_gib')} / 峰值 {rec.get('vram_peak_gib')} GiB | "
          f"共享 {rec.get('shared_peak_gib')} | 主存 {rec.get('rss_gib')} GiB | "
          f"{rec.get('probe_tok_s')} tok/s -> {fp}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
