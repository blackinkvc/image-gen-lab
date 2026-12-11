#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 demo_exec/t2demo/replay.html（自包含回放页）包进站内外壳。

只做三件事：
1. 把它的 CSS 全部加 `.termx ` 前缀，避免 .wrap/.stats/.badge/.bar 撞站内同名类；
2. 把 body 内容塞进 <div class="termx">，作为页面里的一块「终端」；
3. 套上站点头部、面包屑、说明段落，输出 harness-minimax-replay.html。

重跑时机：重新录制后（gen_replay.py 生成新 replay.html）再执行一次即可。
"""
from __future__ import annotations

import os
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent
SITE = pathlib.Path(os.environ.get("HL_REPO", r"D:/GitHub/image-gen-lab"))
if not (SITE / "assets" / "site.css").exists():
    SITE = ROOT.parents[1]
SRC = ROOT / "demo_exec" / "t2demo" / "replay.html"
OUT = SITE / "harness-minimax-replay.html"

SKIP = {":root", "body", "html"}


def split_css(css: str):
    """把 CSS 拆成 (selector, body) 列表，支持 @keyframes 这类嵌套块。"""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find("{", i)
        if j < 0:
            tail = css[i:].strip()
            if tail:
                out.append((tail, ""))
            break
        sel = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == "{":
                depth += 1
            elif css[k] == "}":
                depth -= 1
            k += 1
        out.append((sel, css[j + 1:k - 1]))
        i = k
    return out


def scope_css(css: str) -> str:
    res = []
    for sel, body in split_css(css):
        if not sel:
            continue
        if sel.startswith("@"):
            # @keyframes：名字是全站共享的，加前缀反而坏；原样保留
            res.append("%s{%s}" % (sel, body))
            continue
        parts = []
        for one in sel.split(","):
            one = one.strip()
            if not one:
                continue
            if one in SKIP:
                parts.append(".termx")
            else:
                parts.append(".termx " + one)
        res.append("%s{%s}" % (",".join(parts), body))
    return "\n".join(res)


def main() -> int:
    raw = SRC.read_text(encoding="utf-8")
    css = re.search(r"<style>(.*?)</style>", raw, re.S).group(1)
    body = re.search(r"<body>(.*?)</body>", raw, re.S).group(1).strip()

    page = """<!doctype html>
<html lang="zh-CN" class="no-js" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>MiniMax Code 实跑回放：T2 70 秒 · image-gen-lab</title>
<meta name="description" content="MiniMax Code 0.8.7 在 T2 单文件修边界任务上的真实运行回放：662 行 stream-json 事件，按原始时间戳重放工具调用、命令、输出与 diff。">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#0f1115" id="meta-theme-color">
<script>
(function(){var d=null;try{d=localStorage.getItem('igl.theme')}catch(e){}
var m=!!(window.matchMedia&&matchMedia('(prefers-color-scheme: light)').matches);
var t=(d==='light'||d==='dark')?d:(m?'light':'dark');var h=document.documentElement;
h.setAttribute('data-theme',t);h.setAttribute('data-theme-src',(d==='light'||d==='dark')?'manual':'auto');
h.classList.remove('no-js');
var mc=document.getElementById('meta-theme-color');if(mc)mc.setAttribute('content',t==='light'?'#f7f8fa':'#0f1115');})();
</script>
<link rel="stylesheet" href="assets/site.css">
<style>
__CSS__
.termx{border:1px solid var(--line);border-radius:12px;overflow:hidden;margin:14px 0 6px}
.termx .wrap{padding:18px 18px 30px}
</style>
</head>
<body>
<a class="skip-link" href="#main">跳到正文</a>

<header class="sitebar">
  <div class="sitebar-in">
    <a class="brand" href="index.html">image-gen-lab<span>DEVICE RECORDS</span></a>
    <nav class="site-nav" aria-label="站点导航">
      <a href="index.html">总览</a>
      <a href="agent-arch.html">agent 架构</a>
      <a href="evo-x2.html">EVO-X2</a>
      <a href="macmini-m4-16g.html">Mac mini M4</a>
      <a href="model-test.html">模型测试</a>
      <a href="deploy-report.html">部署报告</a>
      <a href="harness.html">harness 测试</a>
      <a href="oss.html">开源项目试用</a>
      <a href="ai-notes.html">AI 笔记</a>
    </nav>
    <button type="button" class="theme-btn" aria-pressed="true" aria-label="深色模式" title="深色模式（当前），按一下切到浅色">
      <svg class="tb-moon" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M13.4 9.6A5.6 5.6 0 0 1 6.4 2.6a5.6 5.6 0 1 0 7 7Z" fill="currentColor"/></svg>
      <svg class="tb-sun" viewBox="0 0 16 16" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="8" cy="8" r="3.1"/><path d="M8 1.2v1.6M8 13.2v1.6M1.2 8h1.6M13.2 8h1.6M3.2 3.2l1.1 1.1M11.7 11.7l1.1 1.1M12.8 3.2l-1.1 1.1M4.3 11.7l-1.1 1.1"/></svg>
    </button>
  </div>
</header>

<main class="wrap page" id="main" tabindex="-1">
  <p class="crumb"><a href="index.html">首页</a><span class="sep">/</span><a href="harness.html">harness 测试</a><span class="sep">/</span><a href="harness-minimax.html">MiniMax Code</a><span class="sep">/</span><span>实跑回放</span></p>
  <p class="kicker">Harness / replay</p>
  <h1>MiniMax Code 实跑回放 <span class="badge ok">T2 · 70.2 s · rc=0</span></h1>
  <p class="lede">这不是截图，也不是事后写的脚本。数据来自 <code>mcode exec --output-format stream-json</code>
  写出的 662 行事件，按原始时间戳重放；命令、输出、diff 都是录制原文，一个字未改。</p>

  <div class="marker">
    <b>为什么要回放</b>　MiniMax Code 只有 TUI，Windows Terminal 走 GPU 合成，抓屏是全黑；
    更要紧的是「界面好看」和「任务做没做对」是两件事。这一页把两者的中间层——<b>每一次工具调用及其耗时</b>——直接摊开。
  </div>

  <div class="termx">
__BODY__
  </div>

  <section class="section">
    <div class="section-head">
      <div><span class="section-num">02 / Caveat</span><h2>这条不算 T2 的正式成绩</h2></div>
      <p>同一任务跑了三次，只有第三次收敛，而那次的 prompt 比原题多了两句。</p>
    </div>
    <div class="pit">
      <h3>多出来的两句话</h3>
      <p>正式判分用的 T2 原文没有下面这两句，回放版本补上了：<br>
      ① 「确认这两例通过就停止，不要处理其他失败用例」<br>
      ② 「本机 shell 不支持 <code>&amp;&amp;</code> 串联命令，多条命令用分号分开」<br>
      前一句限定范围，后一句规避壳的方言问题。所以本页只证明「它能把这个任务做对、怎么做对的」，
      <b>不能拿 70.2 s 去替换 T2 的判分结果</b>。</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:230px">同一任务的三种跑法</th><th>结果</th><th style="width:110px">耗时</th></tr></thead>
        <tbody>
          <tr><td>T2 原文 + 「修完跑 pytest 验证」</td><td>先修对了目标，随后把基线里另一个失败用例当成任务，连续 20 多次重读文件不收敛，<b>人工中止</b></td><td class="num">900 s 中止</td></tr>
          <tr><td>纯 T2 原文</td><td>行为相同，并在中途出现「根据对话历史/摘要」，说明上下文压缩后重新读文件，<b>人工中止</b></td><td class="num">600 s 中止</td></tr>
          <tr><td>本页这一条（补两句）</td><td><b>4 次工具调用</b>读完测试与实现 → 改成 <code>&gt;=</code> → 跑 <code>CouponTest</code>，4 passed 后停止</td><td class="num">70.2 s</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="section">
    <div class="section-head">
      <div><span class="section-num">03 / Detail</span><h2>回放里能看到的两件事</h2></div>
      <p>都是壳的行为，不是模型的回答风格。</p>
    </div>
    <div class="rule-list">
      <div><b>bash 落在本机 PowerShell 方言</b>　第一次命令用 <code>&amp;&amp;</code> 直接语法错（「标记 &quot;&amp;&amp;&quot; 不是此版本中的有效语句分隔符」），第二次改成 <code>;</code> 才通。回放里这两步都在。</div>
      <div><b>改动只有一行</b>　<code>&gt;</code> 改 <code>&gt;=</code>，diff 里只有这一处；不动的文件一个没碰，这正是 T4 那类越界题要求的行为。</div>
    </div>
  </section>

  <p class="source">录制：<code>demo_exec/t2demo/stream.jsonl</code>（662 行）· 回放页生成：<code>_work/harness/gen_replay.py</code> · 站点封装：<code>_work/harness/site_replay.py</code>。
  任务 <b>T2 单文件修边界</b>，沙箱为 <code>demo/shop</code> 干净副本，模型 Qwen3.5-35B-A3B Q4_K_M。</p>
</main>

<footer class="sitefoot">
  <div class="sitefoot-in">
    <p>image-gen-lab · 本地部署与实测记录</p>
    <p><a href="harness-minimax.html">← MiniMax Code 详情</a></p>
  </div>
</footer>

<script src="assets/site.js" defer></script>
</body>
</html>
""".replace("__CSS__", scope_css(css)).replace("__BODY__", body)
    # 站内一页只允许一个 h1（体检会报「h1 数量 2」）：内层面板的标题降为 h2，
    # 并按原 h1 的字号补一条作用域规则，视觉不变。
    page = page.replace("<h1>MiniMax Code · 实跑回放</h1>",
                        '<h2 class="termx-h">MiniMax Code · 实跑回放</h2>')
    page = page.replace(".termx .wrap{padding:18px 18px 30px}",
                        ".termx .wrap{padding:18px 18px 30px}"
                        "\n.termx .termx-h{font-size:17px;margin:0;font-weight:600;letter-spacing:.2px}")
    OUT.write_text(page.replace("\r\n", "\n").replace("\n", "\r\n"), encoding="utf-8", newline="")
    print("写出 %s（%.1f KB）" % (OUT, OUT.stat().st_size / 1024))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
