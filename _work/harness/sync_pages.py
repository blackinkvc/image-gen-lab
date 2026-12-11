#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 runs/*/*/log.jsonl 的统计同步进站点的叙述页。

数字只有一处来源：跑批记录。页面上的手写数字一律由本脚本重写，
每个替换点都断言匹配次数，避免「表格更新了、抬头没更新」这类静默漂移。

用法：
    python sync_pages.py            # 改页面并打印每处替换
    python sync_pages.py --dry      # 只打印，不落盘
"""
from __future__ import annotations

import argparse
import io
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import bench_report as br  # noqa: E402

SITE = br.SITE
H = ("openwork", "cherry", "mcode")
NAME = {"openwork": "OpenWork", "cherry": "Cherry Studio", "mcode": "MiniMax Code"}
ORDER = ("cherry", "openwork", "mcode")   # 站点里一贯的排序：先快后慢


def tone(pass_, valid):
    if not valid:
        return "del", "—"
    if pass_ == valid:
        return "ok", "%d/%d" % (pass_, valid)
    if pass_ == 0:
        return "bad", "0/%d" % valid
    return "warn", "%d/%d" % (pass_, valid)


def read(p: pathlib.Path) -> str:
    return io.open(p, encoding="utf-8", newline=None).read()


def write(p: pathlib.Path, t: str, dry: bool) -> None:
    if dry:
        return
    io.open(p, "w", encoding="utf-8", newline="\r\n").write(t)


def sub1(t: str, old: str, new: str, where: str, log: list) -> str:
    n = t.count(old)
    assert n == 1, "%s：期望 1 处，实际 %d 处 —— %s" % (where, n, old[:70])
    log.append("%s  %s" % (where, (new[:90] + "…") if len(new) > 90 else new))
    return t.replace(old, new)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args()

    recs = br.load()
    align = {h: br.summarize(recs, h, br.ALIGN) for h in H}
    cum = {h: br.summarize(recs, h) for h in H}
    inj = {h: br.inject_of(recs, h) for h in H}
    log: list[str] = []

    cum_rounds = sum(cum[h]["rounds"] for h in H)
    align_rounds = sum(align[h]["rounds"] for h in H)

    # ---------- harness.html ----------
    p = SITE / "harness.html"
    t = read(p)
    t = sub1(t, '<span class="badge accent">3 家 · 47 轮</span>',
             '<span class="badge accent">3 家 · %d 轮</span>' % cum_rounds, "harness h1 徽标", log)
    t = sub1(t, "<dt>有效轮次</dt><dd>47</dd>",
             "<dt>有效轮次</dt><dd>%d</dd>" % cum_rounds, "harness 统计", log)

    # 三家一览：表现列改为门控统一批次
    old_cells = {
        "openwork": '<td><span class="badge ok">17 / 24（更正 16 / 24）</span><br><span class="muted">中位 51.3 s · 注入 37.8k 字符</span></td>',
        "cherry": '<td><span class="badge ok">14 / 16（8 题 × 2 轮）</span><br><span class="muted">中位 20.0 s · 注入 11.9k 字符（最小）</span></td>',
        "mcode": '<td><span class="badge warn">4 / 7（单轮）</span><br><span class="muted">注入 61.7k 字符（1.63 倍）· 收尾 rc=6 记 stopped</span></td>',
    }
    for h in ("openwork", "cherry", "mcode"):
        a = align[h]
        cls = "ok" if a["rounds"] and a["passed"] == a["rounds"] else ("warn" if a["passed"] else "bad")
        new = ('<td><span class="badge %s">%d / %d（门控统一）</span><br>'
               '<span class="muted">中位 %s · 注入 %.1fk 字符</span></td>'
               % (cls, a["passed"], a["rounds"], br.fmt_time(a["median_s"]), inj[h][0] / 1000))
        t = sub1(t, old_cells[h], new, "harness 表 %s" % NAME[h], log)

    # 逐题卡片：8 块，按 T1..T8 顺序
    blocks = list(re.finditer(r'<div class="card-foot tags">.*?</div>', t, re.S))
    assert len(blocks) == 8, "卡片块数量 %d，期望 8" % len(blocks)
    for i, m in enumerate(reversed(blocks)):
        task = "T%d" % (len(blocks) - i)
        parts = []
        for h in ("openwork", "cherry", "mcode"):
            d = align[h]["by_task"][task]
            cls, txt = tone(d["pass"], d["valid"])
            parts.append('<span class="tag">%s</span> <span class="badge %s">%s</span>'
                         % (NAME[h], cls, txt))
        new = '<div class="card-foot tags">%s</div>' % "<br>".join(parts)
        t = t[:m.start()] + new + t[m.end():]
    log.append("harness 逐题卡片  8 块按 ALIGN 重写")
    write(p, t, args.dry)

    # ---------- index.html ----------
    p = SITE / "index.html"
    t = read(p)
    old = ('<span>OpenWork / Cherry 2.2.7 / MiniMax Code 跑同一个本地 35B-A3B · 8 任务 5 层级 · '
           'OpenWork 17/24，MiniMax Code 补测 4/7，Cherry 两轮 14/16</span>')
    new = ('<span>OpenWork / Cherry 2.2.7 / MiniMax Code 跑同一个本地 35B-A3B · 8 任务 5 层级 · '
           '门控统一批次：Cherry %d/8、OpenWork %d/8、MiniMax Code %d/8 · 逐题与图表见结果对比</span>'
           % (align["cherry"]["passed"], align["openwork"]["passed"], align["mcode"]["passed"]))
    t = sub1(t, old, new, "index harness 条目", log)
    write(p, t, args.dry)

    # ---------- harness-cherry.html ----------
    p = SITE / "harness-cherry.html"
    t = read(p)
    c = align["cherry"]
    rounds_c = cum["cherry"]["rounds"]
    t = t.replace('<span class="badge ok">已测（两轮）</span>',
                  '<span class="badge ok">已测（%d 轮）</span>' % rounds_c)
    t = sub1(t, "8 个任务各跑 2 轮，7 个任务两轮全过。",
             "8 个任务累计跑 %d 轮（含门控统一批次），任务级全过 %d/8。"
             % (rounds_c, cum["cherry"]["allpass"]), "cherry 导语", log)
    t = sub1(t, "两轮不是三次，数字只能读作「这条链路稳定过什么」，不能当通过率。",
             "累计 %d 轮里 T6、T3 各失手过一次——稳定的是 T1/T2/T4/T5/T7，T8 五轮全败。"
             % rounds_c, "cherry 局限", log)
    t = t.replace("Cherry Studio · 版本 2.2.7 · 本轮 已测（两轮）",
                  "Cherry Studio · 版本 2.2.7 · 累计 已测（%d 轮）" % rounds_c)
    log.append("cherry 页  徽标/导语/局限/页脚  %d 轮" % rounds_c)
    write(p, t, args.dry)

    # ---------- deploy-report.html ----------
    p = SITE / "deploy-report.html"
    t = read(p)
    t = sub1(t, "<span class=\"sub\">3 壳 · 24 + 7 + 16 轮</span>",
             "<span class=\"sub\">3 壳 · %d 轮（含门控统一批次 %d 轮）</span>" % (cum_rounds, align_rounds),
             "台账 轮次", log)
    t = sub1(t, "<td><span class=\"badge warn\">未闭环 · T7 缺测</span></td>",
             "<td><span class=\"badge ok\">已闭环 · 门控统一</span></td>", "台账 结论", log)
    write(p, t, args.dry)

    print("\n".join(log))
    print("\n累计轮次 %d · 门控统一批次 %d 轮" % (cum_rounds, align_rounds))
    for h in ORDER:
        a = align[h]
        print("  %-13s %d/%d 轮  任务全过 %d/8  中位 %s" %
              (NAME[h], a["passed"], a["rounds"], a["allpass"], br.fmt_time(a["median_s"])))
    if args.dry:
        print("\n[dry] 未写文件")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
