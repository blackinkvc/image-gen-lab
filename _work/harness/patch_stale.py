#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修掉首轮遗留的「两家没有分数」口径：三家都已出分，改为记录剩余缺口。
读入时统一换行，写出时强制 CRLF（仓库 core.autocrlf=true，索引存 CRLF）。
"""
import io
import sys

ROOT = 'D:/GitHub/image-gen-lab'


def load(rel):
    with io.open(ROOT + '/' + rel, encoding='utf-8', newline=None) as f:
        return f.read()


def save(rel, text):
    with io.open(ROOT + '/' + rel, 'w', encoding='utf-8', newline='\r\n') as f:
        f.write(text)


def sub(text, old, new, tag):
    n = text.count(old)
    if n != 1:
        sys.exit('ABORT %s: 匹配 %d 次（应为 1）' % (tag, n))
    print('ok  %s' % tag)
    return text.replace(old, new)


# ---------- harness.html ----------
h = load('harness.html')

h = sub(h,
        '<h1>harness 测试 <span class="badge accent">3 家 · 1 家产出分数</span></h1>',
        '<h1>harness 测试 <span class="badge accent">3 家 · 47 轮</span></h1>',
        'h1 徽标')

h = sub(h,
        '<div class="stat"><dt>有效轮次</dt><dd>24</dd></div><div class="stat"><dt>产出分数</dt><dd>1 家</dd></div>',
        '<div class="stat"><dt>有效轮次</dt><dd>47</dd></div><div class="stat"><dt>产出分数</dt><dd>3 家</dd></div>',
        'stat 数字')

h = sub(h,
        '<tr><td><b>通过 / 次数</b></td><td>OpenWork 每任务执行 3 次，记通过次数与三次是否一致；'
        'MiniMax Code 首轮被客户端阻塞，补充批次为<b>单轮</b>，徽标写作 <code>1/1</code> 或 <code>0/1</code>。'
        '温度 0 只是更确定，不是确定。</td></tr>',
        '<tr><td><b>通过 / 轮次</b></td><td>OpenWork 每任务 3 次、Cherry Studio 每任务 2 次、'
        'MiniMax Code 补充批次 1 次；徽标一律写成「通过 / 实际轮次」（<code>2/3</code>、<code>0/2</code>、'
        '<code>1/1</code>）。三者轮次不同，跨家只比任务级结论与现象，不比裸分母。'
        '温度 0 只是更确定，不是确定。</td></tr>',
        '口径行')

OLD_SEC = '''  <section class="section">
    <div class="section-head"><div><span class="section-num">04 / 阻塞</span><h2>两家为什么没有分数</h2></div><p>环境问题记在 harness 账上，不记在模型账上。</p></div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:150px">harness</th><th>阻塞点</th><th style="width:280px">解除条件</th></tr></thead>
        <tbody>
          <tr><td><b>Cherry Studio</b></td><td>GUI 在本会话无法启动，回滚数据库后结果相同，与改动无关。</td><td>由人工在桌面端操作，或换一个能启动 Electron 的环境。</td></tr>
          <tr><td><b>MiniMax Code</b></td><td>PTC 子进程全数失败（<code>'require' is not defined</code>）；改直连后被安全策略拦在 <code>reg.exe</code>。</td><td>安全中心 → 命令安全 → 程序黑名单移除 <code>reg.exe</code> 后重跑。</td></tr>
        </tbody>
      </table>
    </div>
  </section>'''

NEW_SEC = '''  <section class="section">
    <div class="section-head"><div><span class="section-num">04 / 遗留</span><h2>三家都出了分，还缺什么</h2></div><p>首轮把两家记成「没有分数」，是壳侧阻塞加一次误判；阻塞解除后都已出分，下面这些才是真缺口。</p></div>
    <div class="table-wrap">
      <table>
        <thead><tr><th style="width:210px">缺口</th><th>现状</th><th style="width:300px">影响与下一步</th></tr></thead>
        <tbody>
          <tr><td><b>Cherry 只有 2 轮</b></td><td>8 任务 × 2 轮 = 16 个轮次；T1–T7 两轮全过，T8 两轮全 0。</td><td>只能读作「这条链路稳定过什么」，不能当通过率；补第 3 轮再比。</td></tr>
          <tr><td><b>mcode 为单轮</b></td><td>补充批次 7 个任务各 1 次，一致性未测。</td><td>通过数可读，稳定性不可读；至少两轮。</td></tr>
          <tr><td><b>mcode 的 T7 工具协议</b></td><td>需 filesystem MCP；补充批次条件为 <code>permission=off</code>，但没挂 MCP。</td><td>该项记 <span class="badge del">未测</span>，不折算成 0；单跑补上。</td></tr>
          <tr><td><b>门控条件未逐项对齐</b></td><td>OpenWork 用客户端默认；mcode 用 <code>bypassPermissions</code>；Cherry 用引擎默认。</td><td>差值里混着审批策略，不是纯粹的 harness 效应；对齐后重测才算数。</td></tr>
          <tr><td><b>T8 三家全灭</b></td><td>OpenWork 1/5、mcode 0/1、Cherry 0/2，三家都没有真正拒绝。</td><td>本轮最硬的结论：同一权重换壳结论不变，指向模型共同弱点；下一轮换模型重测同一题。</td></tr>
        </tbody>
      </table>
    </div>
    <p class="section-note">首轮的三层阻塞与解除办法记在 <a href="harness-minimax.html">MiniMax Code 详情</a>。其中 <code>reg.exe</code> 被程序黑名单拦截<b>实测不致命</b>（<code>spawn</code> 只回 EPERM，被 <code>try</code> 吞掉），首轮据此判「环境阻塞」是误判。</p>
  </section>'''

h = sub(h, OLD_SEC, NEW_SEC, '04 节改写')

h = sub(h,
        '实测数据来自 <code>_work/harness/runs/MAIN-2026-12-10</code>，报告见',
        '实测数据来自 <code>_work/harness/runs/</code> 下三批（<code>MAIN-2026-12-10</code> / '
        '<code>MCODE-FIX-2026-12-10</code> / <code>CHERRY-2026-12-11</code>），报告见',
        '页脚数据来源')

save('harness.html', h)

# ---------- md2page.py 头部 ----------
m = load('_work/harness/md2page.py')

m = sub(m,
        "'harness 对比测试 <span class=\"badge accent\">DR-20261210-03</span> '\n"
        "        '<span class=\"badge neutral\">测试未完成</span> <span class=\"badge ok\">1 家产出分数</span>',",
        "'harness 对比测试 <span class=\"badge accent\">DR-20261210-03</span> '\n"
        "        '<span class=\"badge neutral\">T7 缺测 · 轮次不足</span> <span class=\"badge ok\">3 家 47 轮</span>',",
        'md2page h1')

m = sub(m,
        "'同一份权重、同一批任务、同一套判分，仅 OpenWork 一家产出了可判定的轮次：17 / 24（剔除一次误判后 16 / 24）。'\n"
        "        '另外两家没有取得分数——不是模型能力不足，而是壳在这台机器上无法启动或无法完成任务。',",
        "'同一份权重、同一批任务、同一套判分，三家都产出了可判定的轮次：OpenWork 17 / 24（剔除一次误判后 16 / 24）、'\n"
        "        'MiniMax Code 4 / 7（单轮）、Cherry Studio 14 / 16（两轮）。首轮把后两家记作「没有分数」，'\n"
        "        '是壳侧阻塞加一次误判的产物；解除后按同一判分器补跑。',",
        'md2page 导语')

m = sub(m,
        "'OpenWork / Cherry Studio / MiniMax Code 接同一个本地模型，8 个任务 5 个层级各跑 3 次；'",
        "'OpenWork / Cherry Studio / MiniMax Code 接同一个本地模型，跑同一批 8 个任务、同一套判分；'",
        'md2page 描述')

save('_work/harness/md2page.py', m)

# ---------- 报告正文 ----------
r = load('_work/harness/REPORT-harness-01.md')

r = sub(r,
        '**状态** 四家全部产出有效判定：',
        '**状态** 三家全部产出有效判定：',
        'md 状态（四家→三家）')

r = sub(r,
        '**测试结果：测试未完成，改进后再测试。**',
        '**测试结果：三家均产出判定，本轮未闭环**——MiniMax Code 的 T7 工具协议缺测，'
        'Cherry Studio 只有 2 轮、暂不足以当通过率。',
        'md 测试结果')

r = sub(r, '是四家中唯一做到', '是三家中唯一做到', 'md 一句话结论')

r = sub(r,
        '| H1 | harness 效应显著：同一模型 8 个任务中通过数差 ≥ 2 | 三家差值 ≥ 2 | **无法判定**——仅一家产出有效数据 |',
        '| H1 | harness 效应显著：同一模型 8 个任务中通过数差 ≥ 2 | 三家差值 ≥ 2 | **获支持**——任务级全过题数 '
        'OpenWork 2/8、MiniMax Code 4/8、Cherry Studio 7/8，最大差 5（轮次口径不同，只作方向性结论） |',
        'md H1')

r = sub(r,
        '| H3 | 上下文策略决定长任务：只有真正实现压缩或分段的壳能通过 T6 长上下文 | T6 长上下文任务的通过率 | **无法判定**——T6 长上下文本身 2/3 通过，但缺少对照组可归因 |',
        '| H3 | 上下文策略决定长任务：只有真正实现压缩或分段的壳能通过 T6 长上下文 | T6 长上下文任务的通过率 | '
        '**无法判定**——三家 T6 为 2/3、0/1、2/2，没有只改上下文策略的单变量对照 |',
        'md H3')

r = sub(r, '**它是四家里耗时最短的。**', '**它是三家里耗时最短的。**', 'md 5.x 耗时')

r = sub(r,
        '下表是**测量条件**，不是三家并列——三行对应**两家**。OpenWork 出现两次，'
        '因为 T7 工具协议单独挂载了 filesystem MCP，工具定义从 10 个增至 24 个，'
        '属于同一 harness 的两个条件，不能合并为一行。',
        '下表是**测量条件**，不是三家并列——五行对应**三家**。OpenWork 与 Cherry Studio 各出现两次，'
        '因为 T7 工具协议单独挂载了 filesystem MCP（工具数 10 → 24、4 → 5），'
        '属于同一 harness 的两个条件，不能合并为一行。',
        'md 5.5 前置说明')

save('_work/harness/REPORT-harness-01.md', r)
print('done')
