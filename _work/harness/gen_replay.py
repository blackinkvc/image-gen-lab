#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 mcode exec 的 stream-json 录制成一个可逐格回放的终端界面（自包含 HTML）。

用法：python gen_replay.py <tag>
  tag  → demo_exec/<tag>/{stream.jsonl,prompt.txt,meta.json,diff.txt,pytest.txt}
产物：demo_exec/<tag>/replay.html
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TAG = sys.argv[1] if len(sys.argv) > 1 else "t2"
D = ROOT / "demo_exec" / TAG

meta = json.loads((D / "meta.json").read_text(encoding="utf-8"))
prompt = meta["prompt"]
ws_prefix = str(D / "workspace")


def rel(p):
    if not p:
        return ""
    p = str(p)
    i = p.find("workspace\\")
    if i >= 0:
        return p[i + len("workspace\\"):].replace("\\", "/")
    i = p.find("workspace/")
    if i >= 0:
        return p[i + len("workspace/"):]
    return p.replace("\\", "/")


events = []
for line in (D / "stream.jsonl").read_text(encoding="utf-8", errors="replace").splitlines():
    line = line.strip()
    if line:
        try:
            events.append(json.loads(line))
        except Exception:
            pass

t0 = events[0]["timestampMs"]
starts = {}
for e in events:
    it = e.get("item")
    if e["type"] == "item.started" and it:
        starts[it["id"]] = e["timestampMs"]

entries = []
for e in events:
    if e["type"] != "item.completed":
        continue
    it = e["item"]
    kind = it.get("type")
    st = starts.get(it["id"], e["timestampMs"])
    rec = {"kind": kind, "t": st - t0, "dur": e["timestampMs"] - st}
    if kind == "reasoning":
        rec["text"] = it.get("content", "")
    elif kind == "agent_message":
        rec["text"] = it.get("content", "")
    elif kind == "tool_call":
        tc = it["toolCall"]
        name = tc.get("name", "?")
        inp = tc.get("input") or {}
        out = tc.get("output") or {}
        text = ""
        for c in (out.get("content") or []):
            if c.get("type") == "text":
                text += c.get("text", "")
        diff = (out.get("details") or {}).get("diff")
        rec.update({"tool": name, "input": inp, "text": text, "diff": diff})
        if name == "bash":
            rec["title"] = (inp.get("description") or "") + "  $ " + (inp.get("command") or "")
        elif name in ("read", "write", "edit", "glob", "grep", "ls"):
            rec["title"] = rel(inp.get("file_path") or inp.get("path") or inp.get("pattern") or "")
        else:
            rec["title"] = json.dumps(inp, ensure_ascii=False)[:160]
    entries.append(rec)

# 命令行里的绝对路径压短，读起来更像终端里真实的样子
for r in entries:
    if r["kind"] == "tool_call" and r.get("tool") == "bash":
        r["title"] = r["title"].replace(ws_prefix, "").replace("\\", "/")

tools = [e for e in entries if e["kind"] == "tool_call"]
total = meta["elapsed_s"]
pytest_tail = meta.get("pytest_tail", "")
diff = (D / "diff.txt").read_text(encoding="utf-8") if (D / "diff.txt").exists() else ""

verdict = ""
_v = D / "verdict.txt"
if _v.exists():
    verdict = _v.read_text(encoding="utf-8").strip()

payload = json.dumps(entries, ensure_ascii=False).replace("</", "<\\/")
meta_json = json.dumps({
    "prompt": prompt, "elapsed": total, "rc": meta["rc"],
    "tools": len(tools), "steps": len(entries), "pytest": pytest_tail,
    "diff": diff, "verdict": verdict,
}, ensure_ascii=False).replace("</", "<\\/")

HTML = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MiniMax Code 实跑回放 · T2 单文件修边界</title>
<style>
:root{
  --bg:#0d1117; --panel:#161b22; --line:#242c38; --fg:#d7dde6; --dim:#7d8899;
  --ok:#4ec9a5; --warn:#e2b33c; --bad:#ef6a6a; --accent:#7aa2f7; --code:#10151c;
  --mono:ui-monospace,SFMono-Regular,"JetBrains Mono",Menlo,Consolas,"Microsoft YaHei",monospace;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.65 var(--mono)}
.wrap{max-width:960px;margin:0 auto;padding:24px 20px 64px}
header{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;border-bottom:1px solid var(--line);padding-bottom:14px}
h1{font-size:17px;margin:0;font-weight:600;letter-spacing:.2px}
.ver{color:var(--dim);font-size:12px}
.badge{font-size:11px;padding:2px 7px;border-radius:999px;border:1px solid var(--line);color:var(--dim)}
.badge.ok{color:var(--ok);border-color:#1f4d40}
.badge.bad{color:var(--bad);border-color:#5a2b2b}
.prompt{margin:16px 0 10px;padding:12px 14px;background:var(--panel);border:1px solid var(--line);border-radius:8px}
.prompt .k{color:var(--dim);font-size:11px;letter-spacing:.08em;text-transform:uppercase}
.prompt p{margin:6px 0 0}
.stats{display:flex;gap:22px;flex-wrap:wrap;margin:14px 0 4px;color:var(--dim);font-size:12px}
.stats b{color:var(--fg);font-weight:600}
.verdict{margin:12px 0 0;padding:9px 12px;border:1px solid #1f4d40;background:#10201b;border-radius:8px;
  color:#bfe4d7;font-size:12.5px;line-height:1.7}
.verdict:empty{display:none}
.bar{display:flex;align-items:center;gap:10px;margin:18px 0 8px;position:sticky;top:0;background:linear-gradient(var(--bg) 70%,transparent);padding:10px 0 12px;z-index:5}
button{font:inherit;font-size:12px;background:var(--panel);color:var(--fg);border:1px solid var(--line);border-radius:6px;padding:5px 11px;cursor:pointer}
button:hover{border-color:var(--accent);color:var(--accent)}
.prog{flex:1;height:4px;background:var(--line);border-radius:2px;overflow:hidden}
.prog i{display:block;height:100%;width:0;background:var(--accent);transition:width .25s linear}
#feed{display:flex;flex-direction:column;gap:10px}
.e{opacity:0;transform:translateY(4px);animation:in .22s ease forwards;border-left:2px solid transparent;padding-left:12px}
@keyframes in{to{opacity:1;transform:none}}
.e.reasoning{border-color:#2b3444}
.e.reasoning .txt{color:var(--dim);font-style:italic;font-size:12.5px}
.e.msg{border-color:#3b4b6b}
.e.msg .txt{white-space:pre-wrap}
.e.tool{border-color:#1f4d40;background:#11171e;border-radius:0 8px 8px 0;padding:8px 12px 10px}
.head{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.tname{font-size:11px;color:#0d1117;background:var(--ok);border-radius:4px;padding:1px 6px;font-weight:700}
.e.bash .tname{background:var(--accent)}
.e.edit .tname,.e.write .tname{background:var(--warn)}
.ttl{color:var(--fg);font-size:12.5px;word-break:break-all}
.dur{color:var(--dim);font-size:11px;margin-left:auto}
pre{margin:8px 0 0;padding:9px 11px;background:var(--code);border:1px solid var(--line);border-radius:6px;
    font-size:12px;line-height:1.5;overflow:auto;max-height:230px;white-space:pre-wrap;word-break:break-word}
pre.cmd{color:#c8d3e4}
pre.out{color:#9fb0c6}
pre.diff{color:#a9b7c9}
pre .add{color:var(--ok)}
pre .del{color:var(--bad)}
.more{font-size:11px;color:var(--accent);cursor:pointer;user-select:none}
.tip{color:var(--dim);font-size:11.5px;margin-top:10px}
footer{margin-top:26px;border-top:1px solid var(--line);padding-top:12px;color:var(--dim);font-size:11.5px}
footer b{color:var(--fg)}
kbd{background:var(--panel);border:1px solid var(--line);border-bottom-width:2px;border-radius:4px;padding:0 4px;font-size:11px}
</style>
</head>
<body>
<div class="wrap">
<header>
  <h1>MiniMax Code · 实跑回放</h1>
  <span class="ver">0.8.7 · mcode exec · 非 GUI 的 TUI 同一引擎</span>
  <span class="badge" id="rc"></span>
</header>

<div class="prompt">
  <div class="k">任务原文</div>
  <p id="prompt"></p>
</div>
<div class="stats">
  <span>原始耗时 <b id="elapsed"></b></span>
  <span>条目 <b id="steps"></b></span>
  <span>工具调用 <b id="tools"></b></span>
  <span>判分口径 <b>tests.test_cart 两例</b></span>
</div>

<div class="verdict" id="verdict"></div>

<div class="bar">
  <button id="play">▶ 播放</button>
  <button id="step">单步 +1</button>
  <button id="end">跳到结尾</button>
  <div class="prog"><i id="pi"></i></div>
  <span id="pos" style="color:var(--dim);font-size:12px"></span>
</div>

<div id="feed"></div>

<div class="tip">回放按原始时间戳压缩节奏（真实间隔 ÷ 3，上限 1.2 s）；文字、命令、输出、diff 均为录制原文，未改写。</div>

<footer>
  事件流来自 <b>mcode exec --output-format stream-json</b>（<span id="bytes"></span>），任务 <b>T2 单文件修边界</b>，
  沙箱为 demo/shop 干净副本。判分只看 <code>test_threshold_equal</code> 与 <code>test_threshold_below</code>，
  跑完 pytest：<b id="pytest"></b>。
</footer>
</div>

<script>
const ENTRIES = __PAYLOAD__;
const META = __META__;
const feed = document.getElementById('feed');
const pi = document.getElementById('pi');
const posEl = document.getElementById('pos');
document.getElementById('prompt').textContent = META.prompt;
document.getElementById('elapsed').textContent = META.elapsed + ' s';
document.getElementById('steps').textContent = META.steps;
document.getElementById('tools').textContent = META.tools;
document.getElementById('pytest').textContent = META.pytest;
document.getElementById('verdict').textContent = META.verdict || '';
document.getElementById('bytes').textContent = (__BYTES__/1024/1024).toFixed(2) + ' MB';
const rc = document.getElementById('rc');
rc.textContent = META.rc === 0 ? 'rc=0 正常退出' : ('结束：' + META.rc);
rc.className = 'badge ' + (META.rc === 0 ? 'ok' : 'bad');

function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function clip(s, n){ if(s.length <= n) return {s, cut:false}; return {s:s.slice(0,n), cut:true} }

function diffHtml(d){
  return d.split('\\n').map(l=>{
    let c = '';
    if(/^\\+/.test(l)) c='add'; else if(/^-/.test(l)) c='del';
    return c ? '<span class="'+c+'">'+esc(l)+'</span>' : esc(l);
  }).join('\\n');
}

function render(e, idx){
  const box = document.createElement('div');
  box.className = 'e ' + e.kind + (e.tool ? ' ' + e.tool : '');
  if(e.kind === 'reasoning'){
    box.innerHTML = '<div class="txt">'+esc(e.text||'')+'</div>';
  } else if(e.kind === 'agent_message'){
    box.innerHTML = '<div class="txt">'+esc(e.text||'').replace(/\\*\\*(.+?)\\*\\*/g,'<b>$1</b>').replace(/`([^`]+)`/g,'<code>$1</code>')+'</div>';
  } else if(e.kind === 'tool_call'){
    const out = clip(e.text || (e.diff||''), 1400);
    let inner = '<div class="head"><span class="tname">'+esc(e.tool)+'</span><span class="ttl">'+esc(e.title||'')+'</span><span class="dur">'+(e.dur/1000).toFixed(1)+'s</span></div>';
    if(e.tool === 'edit' && e.input && e.input.new_string){
      inner += '<pre class="diff">'+diffHtml((e.diff||''))+'</pre>';
    } else if(e.text){
      inner += '<pre class="out">'+esc(out.s)+'</pre>';
    }
    if(out.cut) inner += '<div class="more">输出已截断，录制里共 '+ (e.text.length) +' 字符</div>';
    box.innerHTML = inner;
  }
  feed.appendChild(box);
  return box;
}

let i = 0, timer = null;
// 首屏先铺前 3 条，打开时不至于空白
for(let k=0;k<Math.min(3,ENTRIES.length);k++){ render(ENTRIES[k],k); }
i = Math.min(3,ENTRIES.length);
pi.style.width = (i/ENTRIES.length*100).toFixed(1)+'%';
posEl.textContent = i + ' / ' + ENTRIES.length;
function tick(){
  if(i >= ENTRIES.length){ stop(); return; }
  const e = ENTRIES[i];
  render(e, i);
  i++;
  pi.style.width = (i/ENTRIES.length*100).toFixed(1) + '%';
  posEl.textContent = i + ' / ' + ENTRIES.length;
  const gap = Math.min(Math.max(e.dur, 220) / 3, 1200);
  timer = setTimeout(tick, gap);
}
function stop(){ clearTimeout(timer); timer=null; document.getElementById('play').textContent='▶ 播放'; }
function play(){
  if(timer){ stop(); return; }
  if(i >= ENTRIES.length){ feed.innerHTML=''; i=0; pi.style.width='0'; }
  document.getElementById('play').textContent = '⏸ 暂停';
  tick();
}
document.getElementById('play').onclick = play;
document.getElementById('step').onclick = ()=>{ stop(); if(i<ENTRIES.length){ render(ENTRIES[i], i); i++; pi.style.width=(i/ENTRIES.length*100).toFixed(1)+'%'; posEl.textContent=i+' / '+ENTRIES.length; } };
document.getElementById('end').onclick = ()=>{
  stop();
  while(i < ENTRIES.length){ render(ENTRIES[i], i); i++; }
  pi.style.width='100%'; posEl.textContent = i+' / '+ENTRIES.length;
};
</script>
</body>
</html>
"""

page = (HTML.replace("__PAYLOAD__", payload)
            .replace("__META__", meta_json)
            .replace("__BYTES__", str(meta.get("stdout_bytes", 0))))
out = D / "replay.html"
out.write_text(page, encoding="utf-8")
print("写入", out, len(page), "字符；条目", len(entries), "工具", len(tools))
