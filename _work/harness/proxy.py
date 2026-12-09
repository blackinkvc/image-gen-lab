"""记录代理：:1235 → :1234，原样转发并逐请求记账。

被测 harness 全部指向 1235。它不参与生成，只做两件事：
1. 原样转发（流式也原样透传）
2. 每个请求写一行 proxy.jsonl（system 字符数、tools 个数、消息条数、max_tokens）
   以及 proxy_full.jsonl（整包请求体，供 T7 查工具调用痕迹）

    python proxy.py --port 1235 --upstream http://127.0.0.1:1234 --out runs/<batch>/proxy

没有这一步，「壳往 prompt 里塞了多少东西」就只能靠猜。
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import sys
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CFG = {"upstream": "http://127.0.0.1:1234", "meta": Path("proxy.jsonl"), "full": Path("proxy_full.json")}


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def _record(self, body: bytes) -> None:
        try:
            d = json.loads(body or b"{}")
        except Exception:
            return
        msgs = d.get("messages", [])

        def _txt(m: dict) -> str:
            """content 可能是 str，也可能是 [{type:text,text:...}] 的数组。"""
            c = m.get("content")
            if isinstance(c, str):
                return c
            if isinstance(c, list):
                return "".join(p.get("text", "") for p in c
                               if isinstance(p, dict) and isinstance(p.get("text"), str))
            return ""

        # 三家壳对 system prompt 的投递方式不同：OpenAI 走 role=system，
        # mcode 走 role=developer，Responses 风格走顶层 instructions。三者都算。
        sys_text = "".join(_txt(m) for m in msgs if m.get("role") == "system")
        dev_text = "".join(_txt(m) for m in msgs if m.get("role") == "developer")
        inst_text = d.get("instructions") or ""
        tools = d.get("tools", []) or []
        meta = {
            "ts": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
            "path": self.path,
            "model": d.get("model"),
            "stream": bool(d.get("stream")),
            "sys_chars": len(sys_text),
            "dev_chars": len(dev_text),
            "inst_chars": len(inst_text) if isinstance(inst_text, str) else 0,
            "sys_total": len(sys_text) + len(dev_text) + (len(inst_text) if isinstance(inst_text, str) else 0),
            "roles": [m.get("role") for m in msgs],
            "n_tools": len(tools),
            "tools_chars": len(json.dumps(tools, ensure_ascii=False)),
            "n_msgs": len(msgs),
            "max_tokens": d.get("max_tokens"),
            "temperature": d.get("temperature"),
            "prompt_chars": len(json.dumps(msgs, ensure_ascii=False)),
        }
        with CFG["meta"].open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(meta, ensure_ascii=False) + "\n")
        with CFG["full"].open("a", encoding="utf-8") as fh:
            fh.write(json.dumps({"path": self.path, "body": d}, ensure_ascii=False) + "\n")

    def do_GET(self):
        self._forward(b"", method="GET")

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n) if n else b""
        self._record(body)
        self._forward(body, method="POST")

    def _forward(self, body: bytes, method: str):
        url = CFG["upstream"].rstrip("/") + self.path
        headers = {k: v for k, v in self.headers.items()
                   if k.lower() not in ("host", "content-length", "connection")}
        req = urllib.request.Request(url, data=body if method == "POST" else None,
                                     headers=headers, method=method)
        try:
            resp = urllib.request.urlopen(req, timeout=600)
        except urllib.error.HTTPError as e:
            payload = e.read()
            self.send_response(e.code)
            self.send_header("Content-Type", e.headers.get("Content-Type", "application/json"))
            self.send_header("Content-Length", str(len(payload)))
            self.end_headers()
            self.wfile.write(payload)
            return
        except Exception as e:
            msg = json.dumps({"error": {"message": "proxy upstream failed: %s" % e}}).encode()
            self.send_response(502)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(msg)))
            self.end_headers()
            self.wfile.write(msg)
            return

        ctype = resp.headers.get("Content-Type", "application/json")
        if "event-stream" in ctype:
            self.send_response(resp.status)
            self.send_header("Content-Type", ctype)
            self.send_header("Cache-Control", "no-cache")
            self.send_header("Transfer-Encoding", "chunked")
            self.end_headers()
            try:
                while True:
                    chunk = resp.read1(2048)
                    if not chunk:
                        break
                    self.wfile.write(b"%x\r\n" % len(chunk) + chunk + b"\r\n")
                    self.wfile.flush()
                self.wfile.write(b"0\r\n\r\n")
            except (BrokenPipeError, ConnectionResetError):
                pass
            return

        payload = resp.read()
        self.send_response(resp.status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=1235)
    ap.add_argument("--upstream", default="http://127.0.0.1:1234")
    ap.add_argument("--out", default=".")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    CFG.update(upstream=a.upstream, meta=out / "proxy.jsonl", full=out / "proxy_full.jsonl")
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
    print("proxy %d -> %s | 记录 %s" % (a.port, a.upstream, CFG["meta"]), flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
    return 0


if __name__ == "__main__":
    sys.exit(main())
