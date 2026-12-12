# -*- coding: utf-8 -*-
"""开源项目试用：批量生成 oss-<slug>.html 详情页。
骨架固定（五块 + 06 待测），内容按项目填。改内容只改 PROJECTS / STATE，再重跑。
"""
import os, io, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

HEAD = """<!doctype html>
<html lang="zh-CN" class="no-js" data-theme="dark">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#0f1115" id="meta-theme-color">
<script>
(function(){{var d=null;try{{d=localStorage.getItem('igl.theme')}}catch(e){{}}
var m=!!(window.matchMedia&&matchMedia('(prefers-color-scheme: light)').matches);
var t=(d==='light'||d==='dark')?d:(m?'light':'dark');var h=document.documentElement;
h.setAttribute('data-theme',t);h.setAttribute('data-theme-src',(d==='light'||d==='dark')?'manual':'auto');
h.classList.remove('no-js');
var mc=document.getElementById('meta-theme-color');if(mc)mc.setAttribute('content',t==='light'?'#f7f8fa':'#0f1115');}})();
</script>
<link rel="stylesheet" href="assets/site.css">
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
      <a href="oss.html" aria-current="page">开源项目试用</a>
      <a href="ai-notes.html">AI 笔记</a>
    </nav>

    <button type="button" class="theme-btn" aria-pressed="true" aria-label="深色模式" title="深色模式（当前），按一下切到浅色">
      <svg class="tb-moon" viewBox="0 0 16 16" aria-hidden="true" focusable="false"><path d="M13.4 9.6A5.6 5.6 0 0 1 6.4 2.6a5.6 5.6 0 1 0 7 7Z" fill="currentColor"/></svg>
      <svg class="tb-sun" viewBox="0 0 16 16" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="8" cy="8" r="3.1"/><path d="M8 1.2v1.6M8 13.2v1.6M1.2 8h1.6M13.2 8h1.6M3.2 3.2l1.1 1.1M11.7 11.7l1.1 1.1M12.8 3.2l-1.1 1.1M4.3 11.7l-1.1 1.1"/></svg>
    </button>
  </div>
</header>

<main class="wrap page" id="main" tabindex="-1">

  <p class="crumb"><a href="index.html">首页</a><span class="sep">/</span><a href="oss.html">开源项目试用</a><span class="sep">/</span><span>{name}</span></p>
  <p class="kicker">{kicker}</p>
  <h1>{name} {badges}</h1>
  <p class="lede">{lede}</p>

  <div class="chips">
{chips}
  </div>

  <div class="marker">
    {marker}
  </div>
"""

FOOT = """
  <footer>
    开源项目试用 · {name} {ver} · {footnote} · 数据仓库 blackinkvc/image-gen-lab
  </footer>

</main>
  <script src="assets/site.js" defer></script>
</body>
</html>
"""


def section(num, slug, title, note, body):
    return """
  <section class="section" id="{slug}">
    <div class="section-head">
      <div><span class="section-num">{num}</span><h2>{title}</h2></div>
      <p>{note}</p>
    </div>
{body}
  </section>
""".format(num=num, slug=slug, title=title, note=note, body=body)


def spec_table(rows):
    out = ['    <div class="table-wrap">', '      <table class="spec">', '        <tbody>']
    for k, v in rows:
        out.append('          <tr><th>%s</th><td>%s</td></tr>' % (k, v))
    out += ['        </tbody>', '      </table>', '    </div>']
    return "\n".join(out)


def plain_table(head, rows, cls=""):
    c = ' class="%s"' % cls if cls else ""
    out = ['    <div class="table-wrap">', '      <table%s>' % c, '        <thead><tr>' +
           ''.join('<th>%s</th>' % h for h in head) + '</tr></thead>', '        <tbody>']
    for r in rows:
        out.append('          <tr>' + ''.join('<td>%s</td>' % x for x in r) + '</tr>')
    out += ['        </tbody>', '      </table>', '    </div>']
    return "\n".join(out)


def rule_list(items):
    return '    <ul class="rule-list">\n' + "\n".join('      <li>%s</li>' % i for i in items) + '\n    </ul>'


def shots(figs):
    out = ['    <div class="shots">']
    for f in figs:
        cls = ' class="span-2"' if f.get("span2") else ""
        out.append('      <figure%s>' % cls)
        out.append('        <span class="shot-frame"><img src="%s" alt="%s" width="%d" height="%d" loading="lazy"></span>'
                   % (f["src"], f["alt"], f.get("w", 640), f.get("h", 400)))
        out.append('        <figcaption>%s</figcaption>' % f["cap"])
        out.append('      </figure>')
    out.append('    </div>')
    return "\n".join(out)


def render(p):
    chips = "\n".join('    <span class="chip">%s</span>' % c for c in p["chips"])
    body = []
    s1 = spec_table(p["spec"])
    if p.get("measure"):
        s1 += "\n\n" + plain_table(p["measure"][0], p["measure"][1])
    if p.get("s1note"):
        s1 += '\n    <p class="source">→ %s</p>' % p["s1note"]
    body.append(section("01 / Spec", "spec", "项目简介", p["s1note2"], s1))
    body.append(section("02 / Author", "author", "作者与地址", p["s2note"], spec_table(p["author"])))
    b3 = rule_list(p["features"])
    if p.get("s3note"):
        b3 += '\n    <p class="source">→ %s</p>' % p["s3note"]
    body.append(section("03 / Features", "features", "主要功能", p["s3note2"], b3))
    body.append(section("04 / Shots", "shots", "试用截图", p["s4note2"], shots(p["figs"]) +
                        ("\n    <p class=\"source\">→ %s</p>" % p["s4note"] if p.get("s4note") else "")))
    b5 = p["internals"]
    body.append(section("05 / Internals", "how", "原理拆解", p["s5note2"], b5))
    b6 = plain_table(p["todo"][0], p["todo"][1])
    if p.get("s6extra"):
        b6 += "\n" + p["s6extra"]
    body.append(section("06 / Test plan", "todo", "待测清单", p["s6note2"], b6))
    return (HEAD.format(title=p["title"], desc=p["desc"], name=p["name"], kicker=p["kicker"],
                        badges=p["badges"], lede=p["lede"], chips=chips, marker=p["marker"])
            + "".join(body)
            + FOOT.format(name=p["name"], ver=p["ver"], footnote=p["footnote"]))


def main():
    only = sys.argv[1:] or None
    n = 0
    for p in PROJECTS:
        if only and p["slug"] not in only:
            continue
        path = os.path.join(ROOT, "oss-%s.html" % p["slug"])
        with io.open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(render(p))
        print("wrote", path)
        n += 1
    print("total", n)
