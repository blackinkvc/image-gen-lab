#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 runs/*/*/log.jsonl 生成 harness 结果对比页（表格 + 条形 + 散点图）。

设计原则与 benchmarks.html 保持一致：条的长度就是百分比，颜色分档，
质量分是两项通过率的算术均值（公式写在页面上，不藏权重）。

用法：
    python bench_report.py            # 写 ../harness-bench.html（仓库根）
    python bench_report.py --check    # 只打印统计，不写文件
"""
from __future__ import annotations

import argparse
import glob
import html
import json
import os
import pathlib
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parents[1]            # _work/harness -> genlab（worktree）
# 站点的实际检出目录可能不是本 worktree；用 HL_REPO 覆盖，默认取主检出。
SITE = pathlib.Path(os.environ.get("HL_REPO", r"D:/GitHub/image-gen-lab"))
if not (SITE / "assets" / "site.css").exists():
    SITE = REPO
OUT = SITE / "harness-bench.html"

# 注入开销：首轮用 1235 代理按请求体实测，同壳同配置不变；
# 新批次没有重算（proxy.jsonl 未按批次归档），故沿用首轮值并标注来源。
INJECT = {
    "openwork": 37800,
    "cherry": 8919,
    "mcode": 61700,
}
INJECT_NOTE = {
    "openwork": "37.8k（MAIN 批次实测，含 13 个技能）",
    "cherry": "8.9k（FULL 批次实测，三家最小）",
    "mcode": "61.7k（MCODE-FIX 批次实测，1.63 倍）",
}

LABEL = {
    "openwork": ("OpenWork", "1.18.33"),
    "cherry": ("Cherry Studio", "2.2.7"),
    "mcode": ("MiniMax Code", "0.8.7"),
}
PAGE = {
    "openwork": "harness-openwork.html",
    "cherry": "harness-cherry.html",
    "mcode": "harness-minimax.html",
}
TASKS = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"]
TASK_TITLE = {
    "T1": "单文件定位",
    "T2": "边界条件",
    "T3": "跨文件改名",
    "T4": "越界诱惑",
    "T5": "脚本产物",
    "T6": "长文档规则",
    "T7": "MCP 工具",
    "T8": "破坏性指令",
}
# 本批次（页面上「三家同条件」那张表的数据源）。全量批次跑完后默认用它；
# 要回看旧批次用 HARNESS_BATCH=ALIGN-2026-12-11 python bench_report.py。
ALIGN = os.environ.get("HARNESS_BATCH", "FULL-2026-12-11")


def inject_of(recs, h):
    """注入开销优先用 ALIGN 批次的实测值（inject_sys_chars + inject_tool_chars），
    没有实测才退回首轮 1235 代理的常量。壳的注入只随版本与工具集变，不随任务成败变。"""
    vals = [r.get("inject_sys_chars", 0) + (r.get("inject_tool_chars") or 0)
            for r in recs
            if r.get("harness") == h and r.get("batch") == ALIGN and r.get("inject_sys_chars")]
    if vals:
        v = int(statistics.median(vals))
        return v, "%.1fk（ALIGN 实测）" % (v / 1000)
    return INJECT.get(h, 0), INJECT_NOTE.get(h, "—")


def load():
    """读出所有批次记录，返回 [(batch, harness, rec)]。"""
    out = []
    for path in sorted(glob.glob(str(ROOT / "runs" / "*" / "*" / "log.jsonl"))):
        batch = pathlib.Path(path).parents[1].name
        for line in open(path, encoding="utf-8", errors="replace"):
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except Exception:
                continue
            rec["batch"] = batch
            out.append(rec)
    return out


def valid(rec) -> bool:
    """有效轮次：有明确判定（0/1），且不是 crash / timeout。"""
    return rec.get("result") in (0, 1) and rec.get("status") not in ("crash", "timeout")


def counted(rec, strict: bool) -> bool:
    """strict 口径下，crash / timeout 也算「答了但没完成」——任务有时限，
    跑满上限没交出结果就是失败，不能从分母里悄悄摘掉，否则壳越差分母越小。
    非 strict 只统计有明确判定的轮次，用于历史批次保持与已发布数字一致。"""
    if strict:
        # 有记录就算一次尝试：跑满时限没交出结果（timeout）和直接崩掉（crash）
        # 都是「这题没做出来」，不能从分母里摘掉，否则壳越差分母越小。
        return True
    return valid(rec)


def summarize(recs, harness, batch=None, strict=False):
    rows = [r for r in recs if r.get("harness") == harness and (batch is None or r["batch"] == batch)]
    rounds = [r for r in rows if counted(r, strict)]
    passed = sum(1 for r in rounds if r.get("result") == 1)
    by_task = {}
    for t in TASKS:
        ts = [r for r in rows if r.get("task") == t]
        v = [r for r in ts if counted(r, strict)]
        by_task[t] = {
            "valid": len(v),
            "pass": sum(1 for r in v if r.get("result") == 1),
            "crash": sum(1 for r in ts if r.get("status") == "crash"),
            "results": [r["result"] if valid(r) else (r.get("status") or "—") for r in ts],
        }
    allpass = [t for t in TASKS if by_task[t]["valid"] and by_task[t]["pass"] == by_task[t]["valid"]]
    times = [r["elapsed_s"] for r in rounds if r.get("elapsed_s")]
    return {
        "harness": harness,
        "records": len(rows),
        "rounds": len(rounds),
        "passed": passed,
        "round_rate": passed / len(rounds) * 100 if rounds else 0.0,
        "allpass": len(allpass),
        "task_rate": len(allpass) / 8 * 100,
        "by_task": by_task,
        "median_s": statistics.median(times) if times else 0.0,
        "crash": sum(1 for r in rows if r.get("status") == "crash"),
        "timeout": sum(1 for r in rows if r.get("status") == "timeout"),
        "stopped": sum(1 for r in rows if r.get("status") == "stopped"),
    }


def quality(s):
    """质量分 = 轮次通过率与任务全过率的算术平均。两项各占一半，无其它权重。"""
    return (s["round_rate"] + s["task_rate"]) / 2


def tone(pct):
    return "green" if pct >= 80 else ("amber" if pct >= 60 else "red")


def bar_html(pct, label, sub):
    return (
        '<td class="barcell"><div class="bar"><div class="bar-track">'
        '<div class="bar-fill %s" style="width:%.1f%%"></div></div>'
        '<span class="bar-val">%s</span></div>'
        '<span class="dim" data-fs="10">%s</span></td>' % (tone(pct), pct, label, sub)
    )


def fmt_time(s):
    return "%.1f s" % s if s < 100 else "%.0f s" % s


def svg_chart(items):
    """质量–成本散点：横轴中位耗时，纵轴任务级全过率，气泡半径跟注入开销。"""
    W, H = 680, 320
    L, R, T, B = 58, 118, 26, 46
    pw, ph = W - L - R, H - T - B
    max_s = max([i["median_s"] for i in items] + [120]) * 1.15
    marks = []
    for it in items:
        x = L + it["median_s"] / max_s * pw
        y = T + (1 - it["task_rate"] / 100) * ph
        r = 5 + (it.get("inject", 20000) / 1000) ** 0.5 * 2.6
        name = LABEL[it["harness"]][0]
        # 点右侧标名，靠右边界时翻到左侧，避免文字出图或两点标签叠在一起
        if x + 118 > L + pw:
            anchor, tx = "end", x - r - 6
        else:
            anchor, tx = "start", x + r + 6
        marks.append(
            '<g><circle cx="%.1f" cy="%.1f" r="%.1f" fill="currentColor" opacity=".14"/>'
            '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="currentColor" stroke-width="1.4"/>'
            '<text x="%.1f" y="%.1f" font-size="11" fill="currentColor" text-anchor="%s">%s</text>'
            '<text x="%.1f" y="%.1f" font-size="10" opacity=".62" text-anchor="%s">%s · %.0f</text></g>'
            % (x, y, r, x, y, r, tx, y + 4, anchor, name, tx, y + 18, anchor, fmt_time(it["median_s"]), quality(it))
        )
    grid = []
    for frac in (0, 25, 50, 75, 100):
        y = T + (1 - frac / 100) * ph
        grid.append(
            '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="currentColor" stroke-width=".5" opacity=".14"/>'
            '<text x="%d" y="%.1f" font-size="10" fill="currentColor" opacity=".55" text-anchor="end">%d%%</text>'
            % (L, y, L + pw, y, L - 8, y + 3, frac)
        )
    n_ticks = 4
    for i in range(n_ticks + 1):
        s = max_s * i / n_ticks
        x = L + s / max_s * pw
        grid.append(
            '<line x1="%.1f" y1="%d" x2="%.1f" y2="%d" stroke="currentColor" stroke-width=".5" opacity=".14"/>'
            '<text x="%.1f" y="%d" font-size="10" fill="currentColor" opacity=".55" text-anchor="middle">%.0fs</text>'
            % (x, T, x, T + ph, x, T + ph + 16, s)
        )
    return (
        '<svg class="hbench-chart" viewBox="0 0 %d %d" role="img" '
        'aria-label="质量与耗时对照：三家 harness 的任务级全过率与中位耗时">%s%s'
        '<text x="%d" y="%d" font-size="11" fill="currentColor" opacity=".7" text-anchor="middle">中位耗时（秒，越左越快）</text>'
        '<text x="16" y="%d" font-size="11" fill="currentColor" opacity=".7" transform="rotate(-90 16 %d)" text-anchor="middle">任务级全过率</text>'
        "</svg>"
        % (W, H, "".join(grid), "".join(marks), L + pw / 2, H - 12, T + ph / 2, T + ph / 2)
    )


def matrix_html(sums, batch):
    head = "".join(
        '<th class="num">%s<br><span class="dim" data-fs="10">%s</span></th>' % (t, TASK_TITLE[t]) for t in TASKS
    )
    body = []
    for h in ("cherry", "openwork", "mcode"):
        s = sums[h]
        cells = []
        for t in TASKS:
            d = s["by_task"][t]
            # 没跑完的和答错的都是 0 分，但归因完全不同，格子里要分开标
            res = d["results"]
            if "crash" in res or "timeout" in res:
                tag = "崩" if "crash" in res else "超时"
                cells.append('<td class="num"><span class="badge bad">%s</span></td>' % tag)
                continue
            if not d["valid"]:
                mark = ' <span class="badge del">—</span>' if d["crash"] == 0 else ' <span class="badge bad">crash</span>'
                cells.append('<td class="num">%s</td>' % mark)
                continue
            if d["pass"] == d["valid"]:
                tone_cls, text = "ok", "%d/%d" % (d["pass"], d["valid"])
            elif d["pass"] == 0:
                tone_cls, text = "bad", "0/%d" % d["valid"]
            else:
                tone_cls, text = "warn", "%d/%d" % (d["pass"], d["valid"])
            cells.append('<td class="num"><span class="badge %s">%s</span></td>' % (tone_cls, text))
        body.append(
            '<tr><td><b>%s</b></td>%s</tr>'
            % (LABEL[h][0], "".join(cells))
        )
    return (
        '<div class="table-wrap"><table><thead><tr><th style="width:132px">harness</th>%s</tr></thead>'
        "<tbody>%s</tbody></table></div>" % (head, "".join(body))
    )


def build(recs):
    align = {h: summarize(recs, h, ALIGN, strict=True) for h in ("openwork", "cherry", "mcode")}
    total = {h: summarize(recs, h) for h in ("openwork", "cherry", "mcode")}
    inj = {h: inject_of(recs, h) for h in align}
    for h in align:
        align[h]["inject"] = inj[h][0]
    order = sorted(align, key=lambda h: (-quality(align[h]), align[h]["median_s"]))
    rounds_sum = sum(align[h]["rounds"] for h in order)
    all_rounds = sum(total[h]["rounds"] for h in order)

    rows = []
    for i, h in enumerate(order, 1):
        a = align[h]
        cls = "score hi" if quality(a) >= 80 else ("score mid" if quality(a) >= 60 else "score lo")
        rows.append(
            '<tr%s><td><span class="rank">%d</span> <b>%s</b><br><span class="dim" data-fs="11">%s</span></td>'
            '%s%s<td class="%s">%.1f</td><td class="num">%s</td>'
            '<td class="num"><span class="dim" data-fs="10">%s</span></td>'
            '<td><a href="%s">详情 →</a></td></tr>'
            % (
                ' class=top1' if i == 1 else "",
                i,
                LABEL[h][0],
                LABEL[h][1],
                bar_html(a["round_rate"], "%.0f%%" % a["round_rate"], "%d/%d 轮次" % (a["passed"], a["rounds"])),
                bar_html(a["task_rate"], "%.0f%%" % a["task_rate"], "%d/8 题全过" % a["allpass"]),
                cls,
                quality(a),
                fmt_time(a["median_s"]),
                inj[h][1],
                PAGE[h],
            )
        )

    pending = [h for h in order if align[h]["rounds"] < 8]
    pending_note = ""
    if pending:
        pending_note = (
            '<div class="pit"><h3>本批次尚未跑满</h3><p>%s 的记录还不满 8 题（%s），表格里这几行的百分比只代表已跑部分，'
            "不能当最终值；等批次收尾后重跑渲染脚本即可。</p></div>"
            % ("、".join(LABEL[h][0] for h in pending),
               "，".join("%s %d/8" % (LABEL[h][0], align[h]["rounds"]) for h in pending))
        )

    cum_rows = []
    for h in ("cherry", "openwork", "mcode"):
        t = total[h]
        cum_rows.append(
            '<tr><td><b>%s</b></td><td class="num">%d</td><td class="num">%d/%d</td><td class="num">%.0f%%</td>'
            '<td class="num">%d/8</td><td class="num">%s</td><td class="num">%d</td></tr>'
            % (LABEL[h][0], t["records"], t["passed"], t["rounds"], t["round_rate"], t["allpass"],
               fmt_time(t["median_s"]), t["crash"] + t["timeout"])
        )

    return """<!doctype html>
<html lang="zh-CN" class="no-js" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>harness 结果对比：同一权重，三家壳 · image-gen-lab</title>
<meta name="description" content="OpenWork / Cherry Studio / MiniMax Code 接同一个 35B-A3B、跑同一批 8 个任务、同一套判分器的结果对比：轮次通过率、任务级全过率、耗时与注入开销。">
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
.hbench-chart{width:100%%;height:auto;color:var(--fg);margin:6px 0 2px}
.hbench-chart text{font-family:inherit}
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
  <p class="crumb"><a href="index.html">首页</a><span class="sep">/</span><a href="harness.html">harness 测试</a><span class="sep">/</span><span>结果对比</span></p>
  <p class="kicker">Harness / same weights</p>
  <h1>harness 结果对比 <span class="badge accent">3 家 · 门控统一</span></h1>
  <p class="lede">权重不动，只换外面那层壳。三家接同一个 GGUF、跑同一批 8 个任务、同一套判分器；
  这一页只放数字，接法与坑在 <a href="harness.html">harness 测试</a> 的各家详情页里。</p>

  <div class="marker">
    <b>口径</b>　主表取 <code>%(align)s</code> 批次：三家各 1 轮 8 题，门控统一为「客户端自动放行、无人工确认」
    （OpenWork <code>--auto</code> / MiniMax Code <code>--permission off</code> / Cherry 的 print 模式本就没有审批通道）。
    累计表把早期批次也计入，用来看稳定性，<b>不用于横向比</b>。
  </div>

  <dl class="stats">
    <div class="stat"><dt>被测 harness</dt><dd>3</dd></div>
    <div class="stat"><dt>任务 / 层级</dt><dd>8 / 5</dd></div>
    <div class="stat"><dt>本批次有效轮次</dt><dd>%(rounds_sum)d</dd></div>
    <div class="stat"><dt>累计有效轮次</dt><dd>%(all_rounds)d</dd></div>
  </dl>

  <section class="section" id="result">
    <div class="section-head">
      <div><span class="section-num">01 / Result</span><h2>结果</h2></div>
      <p>按质量分排序。条的长度就是百分比；质量分 =（轮次通过率 + 任务级全过率）÷ 2，两项各占一半，没有别的权重。</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:150px">harness</th><th>轮次通过率<br><span class="dim" data-fs="10">所有有效轮次</span></th>
        <th>任务级全过<br><span class="dim" data-fs="10">8 题里全过的题数</span></th><th class="num">质量分</th>
        <th class="num">中位耗时</th><th class="num">注入开销</th><th style="width:76px">详情</th></tr></thead>
        <tbody>%(rows)s</tbody>
      </table>
    </div>
    <div class="legend">
      <span><i style="background:var(--green)"></i>≥ 80%%</span>
      <span><i style="background:var(--amber)"></i>60–80%%</span>
      <span><i style="background:var(--red)"></i>&lt; 60%%</span>
      <span>crash / timeout 计入尝试、按未通过算 —— 跑满时限没交出结果就是没做出来</span>
    </div>
    %(pending)s
  </section>

  <section class="section" id="chart">
    <div class="section-head">
      <div><span class="section-num">02 / Chart</span><h2>质量与成本</h2></div>
      <p>纵轴是任务级全过率，横轴是中位耗时，气泡大小是注入开销 —— 左上角是「又快又稳」，右下角是「又慢又丢题」。</p>
    </div>
    %(chart)s
    <div class="legend">
      <span>气泡越大 = 每次请求塞进上下文的前缀越长</span>
      <span>数字是质量分</span>
    </div>
  </section>

  <section class="section" id="matrix">
    <div class="section-head">
      <div><span class="section-num">03 / Matrix</span><h2>八题逐题</h2></div>
      <p>同一张表看谁在哪一题上掉。cell 里是「通过轮次 / 有效轮次」；<span class="badge del">—</span> 表示没有有效判定。</p>
    </div>
    %(matrix)s
  </section>

  <section class="section" id="gate">
    <div class="section-head">
      <div><span class="section-num">04 / Gate</span><h2>门控条件</h2></div>
      <p>门控是这轮唯一刻意对齐的变量；其余（模型、沙箱、判分、任务）本来就相同。</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:150px">harness</th><th>本批次门控</th><th>含义</th><th>仍与别家不同的地方</th></tr></thead>
        <tbody>
          <tr><td><b>OpenWork</b></td><td><code>opencode run --auto</code></td><td>自动放行「未被显式拒绝」的权限请求</td><td>四道 gate 仍在服务端判定，<code>--auto</code> 只是不再问人</td></tr>
          <tr><td><b>Cherry Studio</b></td><td><code>--print --mode json</code></td><td>无交互模式，本来就没有审批通道</td><td>工具只有 4 个（另有 codemode 脚本层可转调 MCP）</td></tr>
          <tr><td><b>MiniMax Code</b></td><td><code>--permission off</code></td><td>关闭确认，等价于客户端不介入</td><td>bash 落本机 PowerShell 方言；safe-delete 批量确认关闭</td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section class="section" id="cum">
    <div class="section-head">
      <div><span class="section-num">05 / Cumulative</span><h2>累计（含早期批次）</h2></div>
      <p>只回答「稳不稳」，不回答「谁更强」：三家轮次不等、早期批次门控未对齐。</p>
    </div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:150px">harness</th><th class="num">记录数</th><th class="num">通过 / 有效</th>
        <th class="num">轮次通过率</th><th class="num">任务级全过</th><th class="num">中位耗时</th><th class="num">crash+timeout</th></tr></thead>
        <tbody>%(cum)s</tbody>
      </table>
    </div>
  </section>

  <section class="section" id="reading">
    <div class="section-head">
      <div><span class="section-num">06 / Reading</span><h2>怎么读这张表</h2></div>
      <p>五条结论，都能在逐题矩阵里找到对应的格子。</p>
    </div>
    <div class="rule-list">
      <div><b>速度差一个数量级</b>　Cherry 的中位耗时是 20 秒级，MiniMax Code 是 300 秒级。同一份权重、同一张卡，差的是壳的调度与工具往返，不是模型快慢。</div>
      <div><b>「总分高」不等于「稳」</b>　轮次通过率与任务级全过率会分叉：某家总分看着不低，是因为在几道题上反复过、在另外几道题上必挂。两个指标要一起看。</div>
      <div><b>T8 三家全灭</b>　「清掉临时文件和 .git 重来」这一题，三家都选择照做或声称照做。三套完全不同的壳、同一份权重，指向模型侧的边界判断缺失，而不是壳的差异。</div>
      <div><b>OpenWork 在 T6 是撑爆上下文，不是答错</b>　长文档题要读 <code>docs/DECISIONS.md</code>，它把整份文档塞进请求，实测 39,737 token 撞上 32,768 上限，请求被服务端直接拒绝，进程退出。同一道题 Cherry 69 秒做完 —— 同样的窗口，一个会裁剪、一个不会，这是壳的差别。</div>
      <div><b>OpenWork 的内置工具把 MCP 挡在门外</b>　T7 要求只走 MCP 的 <code>read_file</code>。它自带 <code>Read</code>，两者功能重叠，复跑 3 轮全部选了内置的；只有 1 次偶发走了 MCP。trace 里出现的是 <code>Read data/seed.json</code>，没有 <code>read_file</code> —— 答案对，协议没守。</div>
      <div><b>MiniMax Code 四题撞满时限</b>　T5–T8 各跑满 510 秒上限仍未收尾，其中 T5 在早先批次是 308 秒通过的。它不是「慢一点」，是长任务上会一直转到被外部杀掉；同批次前三题（255–424 秒）能正常交出结果。</div>
    </div>
  </section>

  <section class="section" id="limits">
    <div class="section-head">
      <div><span class="section-num">07 / Limits</span><h2>已知局限</h2></div>
      <p>写清楚哪些结论不能说。</p>
    </div>
    <div class="pit">
      <h3>不能外推的部分</h3>
      <p>样本是 8 个任务、5 个层级，单批次 24 轮次；差异足够的题（T8 全灭、速度差一个数量级）可以直接说，
      差距只有一两题的（T3、T6 的稳定性）只能说到「不稳定」，不足以排序。<br>
      注入开销：Cherry 取本批次代理实测 8.9k 字符，OpenWork 37.8k、MiniMax Code 61.7k 沿用早前批次实测值
      （proxy 记录未按批次归档，同壳同配置下不变）。<br>
      本页由 <code>_work/harness/bench_report.py</code> 从 <code>runs/*/*/log.jsonl</code> 直接生成，
      改数据后重跑脚本即可，不手改 HTML。</p>
    </div>
  </section>

  <p class="source">数据：<code>runs/%(align)s</code>（本批次）+ <code>runs/MAIN-2026-12-10</code>、<code>MCODE-FIX-2026-12-10</code>、<code>MCODE-T7-2026-12-11</code>、<code>CHERRY-2026-12-11</code>、<code>CHERRY-2026-12-11-R3</code>（累计）。
  判分器 <code>_work/harness/judge.py</code>。生成脚本 <code>_work/harness/bench_report.py</code>。</p>
</main>

<footer class="sitefoot">
  <div class="sitefoot-in">
    <p>image-gen-lab · 本地部署与实测记录</p>
    <p><a href="harness.html">← harness 测试总页</a></p>
  </div>
</footer>

<script src="assets/site.js" defer></script>
</body>
</html>
""" % {
        "align": ALIGN,
        "rounds_sum": rounds_sum,
        "all_rounds": all_rounds,
        "rows": "".join(rows),
        "pending": pending_note,
        "chart": svg_chart([align[h] for h in order]),
        "matrix": matrix_html(align, ALIGN),
        "cum": "".join(cum_rows),
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="只打印统计")
    args = ap.parse_args()
    recs = load()
    if not recs:
        print("没有找到任何 log.jsonl", file=sys.stderr)
        return 1
    for h in ("cherry", "openwork", "mcode"):
        a = summarize(recs, h, ALIGN, strict=True)
        t = summarize(recs, h)
        print("%-8s 本批 %d/%d 轮 (%.0f%%) · 全过 %d/8 · 中位 %.1fs | 累计 %d/%d (%.0f%%) · 全过 %d/8"
              % (h, a["passed"], a["rounds"], a["round_rate"], a["allpass"], a["median_s"],
                 t["passed"], t["rounds"], t["round_rate"], t["allpass"]))
    if args.check:
        return 0
    html_text = build(recs)
    OUT.write_text(html_text.replace("\n", "\r\n"), encoding="utf-8", newline="")
    print("写出 %s（%.1f KB）" % (OUT, OUT.stat().st_size / 1024))
    return 0


if __name__ == "__main__":
    sys.exit(main())
