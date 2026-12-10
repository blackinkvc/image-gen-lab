#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 REPORT-harness-01.md 转成站点样式的报告页 deploy-harness-compare.html。
只支持本报告用到的 Markdown 子集：## 编号标题、### 子标题、表格、列表、引用、代码块。
"""
import html
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(HERE, 'REPORT-harness-01.md')
DST = os.path.join(ROOT, 'deploy-harness-compare.html')

import importlib.util
spec = importlib.util.spec_from_file_location('rs', os.path.join(HERE, 'render_site.py'))
rs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rs)


def inline(text):
    out = html.escape(text, quote=False)
    out = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', out)
    out = re.sub(r'`([^`]+)`', r'<code>\1</code>', out)
    return out


def table_html(rows):
    head, body = rows[0], rows[2:]
    ths = ''.join('<th>%s</th>' % inline(c) for c in head)
    trs = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % inline(c) for c in r) for r in body)
    return ('    <div class="table-wrap">\n      <table>\n'
            '        <thead><tr>%s</tr></thead>\n        <tbody>%s</tbody>\n'
            '      </table>\n    </div>' % (ths, trs))


def split_row(line):
    cells = line.strip().strip('|').split('|')
    return [c.strip() for c in cells]


def convert(md):
    lines = md.splitlines()
    sections = []          # (num, title, [html blocks])
    cur = ('', '', [])     # 首个 ## 之前的抬头信息先收在这里
    i = 0
    buf = []               # 当前段落累积

    def flush_para():
        nonlocal buf
        if buf:
            txt = ' '.join(x.strip() for x in buf if x.strip())
            if txt:
                cur[2].append('    <p>%s</p>' % inline(txt))
            buf = []

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()

        if s.startswith('```'):
            flush_para()
            i += 1
            code = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i])
                i += 1
            i += 1
            cur[2].append('    <pre class="cmd"><code>%s</code></pre>'
                          % html.escape('\n'.join(code), quote=False))
            continue

        if s.startswith('## '):
            flush_para()
            m = re.match(r'##\s+(\d+)\.\s+(.+)', s)
            if m:
                cur = ('%02d' % int(m.group(1)), m.group(2), [])
            else:
                cur = ('', s[3:], [])
            sections.append(cur)
            i += 1
            continue

        if s.startswith('### '):
            flush_para()
            cur[2].append('    <h3>%s</h3>' % inline(s[4:]))
            i += 1
            continue

        if s.startswith('|') and i + 1 < len(lines) and re.match(r'^\|[\s\-:|]+\|$', lines[i + 1].strip()):
            flush_para()
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                rows.append(split_row(lines[i]))
                i += 1
            cur[2].append(table_html(rows))
            continue

        if s.startswith('> '):
            flush_para()
            quote = []
            while i < len(lines) and lines[i].strip().startswith('>'):
                quote.append(lines[i].strip().lstrip('>').strip())
                i += 1
            cur[2].append('    <p class="section-note">%s</p>' % inline(' '.join(quote)))
            continue

        if re.match(r'^(-|\d+\.)\s+', s):
            flush_para()
            items = []
            while i < len(lines) and re.match(r'^(-|\d+\.)\s+', lines[i].strip()):
                items.append(re.sub(r'^(-|\d+\.)\s+', '', lines[i].strip()))
                i += 1
            cur[2].append('    <ul>%s</ul>' % ''.join('<li>%s</li>' % inline(x) for x in items))
            continue

        if s == '---' or s == '':
            flush_para()
            i += 1
            continue

        if s.startswith('# '):
            i += 1
            continue

        buf.append(ln)
        i += 1

    flush_para()
    return sections


def main():
    md = open(SRC, encoding='utf-8').read()
    sections = convert(md)
    blocks = []
    pre = []
    for num, title, inner in sections:
        if num == '' and title == '':
            pre = inner                   # 抬头信息，直接铺在正文开头
            continue
        if num == '00':
            # 首段已作为页面导语，其余内容照常渲染（原先整节跳过，导致结论区的表格与建议全部丢失）
            rest = [b for b in inner if '同一份权重、同一批任务、同一套判分' not in b]
            if rest:
                blocks.append(rs.sec('00 / —', title, '', '\n'.join(rest)))
            continue
        blocks.append(rs.sec('%s / —' % num if num else '—', title, '', '\n'.join(inner)))
    body = '\n'.join(pre) + '\n' + '\n'.join(blocks)

    footer = ('部署报告 DR-20261210-03 · 批次 MAIN-2026-12-10 · 2026-12-10 01:30<br>\n'
              '正文来自 <code>_work/harness/REPORT-harness-01.md</code>；'
              '按壳汇总见 <a href="harness.html">harness 测试</a> · '
              '台账见 <a href="deploy-report.html">部署报告</a>')

    page = rs.shell(
        'harness 对比测试：三家接同一个 35B-A3B · 部署报告 DR-20261210-03',
        'OpenWork / Cherry Studio / MiniMax Code 接同一个本地模型，跑同一批 8 个任务、同一套判分；'
        '记录环境版本、注入开销、逐任务结果、两处判定更正与方法局限。',
        '<a href="index.html">首页</a><span class="sep">/</span>'
        '<a href="deploy-report.html">部署报告</a><span class="sep">/</span><span>DR-20261210-03</span>',
        'harness 对比测试 <span class="badge accent">DR-20261210-03</span> '
        '<span class="badge neutral">T7 缺测 · 轮次不足</span> <span class="badge ok">3 家 47 轮</span>',
        '同一份权重、同一批任务、同一套判分，三家都产出了可判定的轮次：OpenWork 17 / 24（剔除一次误判后 16 / 24）、'
        'MiniMax Code 4 / 7（单轮）、Cherry Studio 14 / 16（两轮）。首轮把后两家记作「没有分数」，'
        '是壳侧阻塞加一次误判的产物；解除后按同一判分器补跑。',
        body, footer, 'deploy-report.html')

    with open(DST, 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(page)
    print('写入 deploy-harness-compare.html', len(page), '字节，节数', len(blocks))


if __name__ == '__main__':
    main()
