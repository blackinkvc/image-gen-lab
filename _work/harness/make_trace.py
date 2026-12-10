"""从记录代理的 proxy_full.jsonl 里截取某次运行的窗口，提取工具调用痕迹。

为什么要单独做这一步：T7 判的是"它有没有走 MCP 取数"，证据只在请求体里。
判分器需要一份 trace 文本（含工具名与参数），否则只能判"未判定"。

用法：
    python make_trace.py --from 120 --to 137 --out runs/.../trace.txt
"""

from __future__ import annotations

import argparse
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--full", default=str(ROOT / "runs/MAIN-2026-12-10/proxy/proxy_full.jsonl"))
    ap.add_argument("--from", dest="start", type=int, default=1, help="起始行（1 起）")
    ap.add_argument("--to", dest="end", type=int, default=0, help="结束行，0 表示到末尾")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    lines = [l for l in pathlib.Path(args.full).read_text(encoding="utf-8",
                                                         errors="ignore").splitlines() if l.strip()]
    end = args.end or len(lines)
    window = lines[max(0, args.start - 1):end]

    out: list[str] = []
    for n, raw in enumerate(window, start=args.start):
        try:
            body = json.loads(raw).get("body", {})
        except Exception:
            continue
        for msg in body.get("messages", []):
            for call in (msg.get("tool_calls") or []):
                fn = call.get("function", {}) or {}
                out.append("[line %d] tool_call %s args=%s" % (
                    n, fn.get("name"), (fn.get("arguments") or "")[:600]))
            if msg.get("role") == "tool":
                c = msg.get("content")
                text = c if isinstance(c, str) else json.dumps(c, ensure_ascii=False)
                out.append("[line %d] tool_result %s" % (n, (text or "")[:800]))
        # PTC/Responses 风格：顶层可能带 function_call 项
        for item in (body.get("input") or []):
            if isinstance(item, dict) and item.get("type") in ("function_call", "tool_use"):
                out.append("[line %d] %s %s" % (n, item.get("name"), json.dumps(item, ensure_ascii=False)[:600]))

    p = pathlib.Path(args.out)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print("trace 条数=%d 窗口=%d..%d -> %s" % (len(out), args.start, end, p))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
