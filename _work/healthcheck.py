#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""genlab 部署记录站体检：链接 / 锚点 / 资源 / 导航 / 可达性 / HTML 结构 / 元信息"""
import json
import os
import re
from html.parser import HTMLParser
from urllib.parse import unquote

ROOT = os.environ.get("HL_ROOT") or os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ROOT = os.path.abspath(ROOT)
SITE = "https://blackinkvc.github.io/image-gen-lab/"
SKIP_DIRS = {"_work", ".git", ".audit", ".demonotes", ".github", "node_modules", "build", "_build"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input",
        "link", "meta", "param", "source", "track", "wbr"}

issues = []
stats = {}


def add(level, kind, where, detail):
    issues.append({"level": level, "kind": kind, "where": where, "detail": detail})


class Doc(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.ids = []
        self.stack = []
        self.imbalance = []
        self.title = ""
        self.description = None
        self._in_title = False
        self._in_script = 0
        self.lang = None
        self.has_viewport = False
        self.has_charset = False
        self.refresh = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "meta":
            if a.get("charset"):
                self.has_charset = True
            if (a.get("name") or "").lower() == "viewport":
                self.has_viewport = True
            if (a.get("name") or "").lower() == "description":
                self.description = a.get("content") or ""
            if (a.get("http-equiv") or "").lower() == "refresh":
                m = re.search(r"url=([^;]+)", a.get("content") or "", re.I)
                if m:
                    self.refresh = m.group(1).strip().strip("'\"")
        if tag == "title":
            self._in_title = True
        if tag in ("script", "style"):
            self._in_script += 1
        if tag in ("a", "link", "img", "script", "source", "iframe", "use", "area", "video"):
            for attr in ("href", "src", "poster", "xlink:href"):
                if a.get(attr):
                    self.links.append((tag, attr, a[attr]))
            if a.get("srcset"):
                for part in a["srcset"].split(","):
                    u = part.strip().split(" ")[0]
                    if u:
                        self.links.append((tag, "srcset", u))
        if a.get("id"):
            self.ids.append(a["id"])
        raw = self.get_starttag_text() or ""
        if tag not in VOID and not raw.rstrip().endswith("/>"):
            self.stack.append((tag, self.getpos()))

    def handle_startendtag(self, tag, attrs):
        # 自闭合标签（如 <path/>）：按 starttag 记录属性，但绝不入栈/出栈
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        if tag in ("script", "style") and self._in_script:
            self._in_script -= 1
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                if i != len(self.stack) - 1:
                    dangling = [t for t, _ in self.stack[i + 1:]]
                    self.imbalance.append(
                        (tag, self.getpos()[0], "未闭合: " + ", ".join(dangling)))
                del self.stack[i:]
                return
        self.imbalance.append((tag, self.getpos()[0], "多余闭合"))

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def walk_html():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in sorted(filenames):
            if f.endswith(".html"):
                out.append(os.path.join(dirpath, f))
    return sorted(out)


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def parse(path):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        html = fh.read()
    d = Doc()
    d.feed(html)
    d.close()
    d.raw = html
    if d.stack:
        d.imbalance.append(("body", 0, "文档结束未闭合: " + ", ".join(t for t, _ in d.stack)))
    return d


def resolve(base_page, url):
    tp = os.path.normpath(os.path.join(os.path.dirname(base_page),
                                       unquote(url.partition("#")[0].split("?")[0])))
    return tp


def main():
    files = walk_html()
    docs = {p: parse(p) for p in files}
    stats["html_pages"] = len(files)
    stats["files"] = [rel(p) for p in files]

    # 1) 链接 / 资源 / 锚点
    for p, d in docs.items():
        for tag, attr, url in d.links:
            u = url.strip()
            if not u or u.startswith(("javascript:", "mailto:", "tel:", "data:", "http")):
                continue
            if u == "#":
                add("warn", "placeholder-link", rel(p), f"<{tag}> 空链接 #")
                continue
            if u.startswith("#"):
                if u[1:] and u[1:] not in d.ids:
                    add("warn", "dead-anchor", rel(p), f"同页锚点 {u} 不存在")
                continue
            tp = resolve(p, u)
            if not os.path.exists(tp):
                add("error", "dead-link", rel(p), f"<{tag} {attr}=\"{u}\"> 不存在")
            elif u.partition("#")[2] and tp.endswith(".html") and tp in docs:
                frag = u.partition("#")[2]
                if frag not in docs[tp].ids:
                    add("warn", "dead-anchor", rel(p), f"{u} 锚点 #{frag} 不存在")

    # 2) HTML 结构 / 元信息
    titles = {}
    for p, d in docs.items():
        n = rel(p)
        for tag, line, why in d.imbalance[:3]:
            add("error", "tag-balance", n, f"第 {line} 行 </{tag}> {why}")
        dup = {i for i in d.ids if d.ids.count(i) > 1}
        if dup:
            add("warn", "dup-id", n, "重复 id: " + ", ".join(sorted(dup)))
        t = d.title.strip()
        if not t:
            add("error", "meta", n, "缺 <title>")
        else:
            titles.setdefault(t, []).append(n)
        if not d.has_viewport:
            add("warn", "meta", n, "缺 viewport")
        if not d.has_charset:
            add("warn", "meta", n, "缺 charset")
        if d.lang != "zh-CN":
            add("info", "meta", n, f"lang={d.lang}")
        if not d.description and not d.refresh:
            add("warn", "meta", n, "缺 description")
        h1 = len(re.findall(r"<h1[ >]", d.raw))
        if h1 == 0 and not d.refresh:
            add("warn", "heading", n, "无 h1")
        elif h1 > 1:
            add("warn", "heading", n, f"h1 数量 {h1}")

    for t, pages in titles.items():
        if len(pages) > 1:
            add("warn", "dup-title", pages[0], f"标题「{t}」与 {len(pages)-1} 个页面重复: {pages}")

    # 3) 导航一致性
    nav_re = re.compile(r'<nav class="site-nav"[^>]*>(.*?)</nav>', re.S)
    navs = {}
    for p, d in docs.items():
        m = nav_re.search(d.raw)
        if not m:
            if d.refresh:
                add("info", "redirect", rel(p), f"跳转页 → {d.refresh}")
                tp = resolve(p, d.refresh)
                if not os.path.exists(tp):
                    add("error", "redirect-target", rel(p), f"跳转目标 {d.refresh} 不存在")
                elif d.refresh.partition("#")[2] and tp in docs:
                    frag = d.refresh.partition("#")[2]
                    if frag not in docs[tp].ids:
                        add("warn", "redirect-anchor", rel(p), f"跳转锚点 #{frag} 不存在")
                continue
            add("warn", "shell", rel(p), "缺 site-nav 导航")
            continue
        items = []
        for attrs, label in re.findall(r"<a([^>]*)>([^<]*)</a>", m.group(1)):
            href = re.search(r'href="([^"]*)"', attrs)
            items.append({"href": href.group(1) if href else "",
                          "label": label.strip(),
                          "current": "aria-current" in attrs})
        navs[rel(p)] = items
    if navs:
        ref = navs.get("index.html") or list(navs.values())[0]
        ref_hrefs = [i["href"] for i in ref]
        stats["nav_items"] = len(ref_hrefs)
        for n, items in navs.items():
            hrefs = [i["href"] for i in items]
            if hrefs != ref_hrefs:
                extra = [h for h in hrefs if h not in ref_hrefs]
                miss = [h for h in ref_hrefs if h not in hrefs]
                add("warn", "nav", n, f"导航项与总览不一致 多{extra} 少{miss}")
            cur = [i["href"] for i in items if i["current"]]
            if len(cur) > 1:
                add("warn", "nav", n, f"多个 aria-current: {cur}")
            elif not cur:
                add("info", "nav", n, "导航无 aria-current 高亮")

    # 4) 可达性
    reach, queue = set(), ["index.html"]
    while queue:
        cur = queue.pop()
        if cur in reach:
            continue
        cp = os.path.normpath(os.path.join(ROOT, cur))
        if not os.path.exists(cp) or cp not in docs:
            continue
        reach.add(cur)
        for tag, attr, url in docs[cp].links:
            u = url.strip()
            if tag != "a" or not u or u.startswith(("#", "http", "mailto:", "javascript:", "data:")):
                continue
            tp = resolve(cp, u)
            if tp.endswith(".html") and os.path.exists(tp):
                queue.append(rel(tp))
    orphans = [rel(p) for p in files if rel(p) not in reach]
    stats["orphans"] = orphans
    for o in orphans:
        op = os.path.normpath(os.path.join(ROOT, o))
        if op in docs and docs[op].refresh:
            continue
        add("warn", "orphan", o, "从总览页点不到（无入链）")

    # 5) 未被引用的资源
    used = set()
    for p, d in docs.items():
        for tag, attr, url in d.links:
            u = url.strip()
            if not u or u.startswith(("#", "http", "data:", "mailto:")):
                continue
            used.add(resolve(p, u))
    unused = []
    for dirpath, dirnames, filenames in os.walk(os.path.join(ROOT, "assets")):
        dirnames[:] = [x for x in dirnames if x not in SKIP_DIRS]
        for f in filenames:
            fp = os.path.normpath(os.path.join(dirpath, f))
            if fp not in used:
                unused.append((rel(fp), os.path.getsize(fp)))
    stats["unused_assets"] = len(unused)
    for u, s in sorted(unused, key=lambda x: -x[1])[:10]:
        add("info", "unused-asset", u, f"未直接引用（{s/1024:.0f} KB）")

    # 6) 样式内 url() 与 css 引用的站内文件
    for p, d in docs.items():
        for m in re.finditer(r"url\((['\"]?)([^)'\"]+)\1\)", d.raw):
            u = m.group(2).strip()
            if u.startswith(("http", "data:", "#")):
                continue
            if not os.path.exists(resolve(p, u)):
                add("error", "dead-asset", rel(p), f"url({u}) 不存在")

    # 输出
    order = {"error": 0, "warn": 1, "info": 2}
    issues.sort(key=lambda i: (order[i["level"]], i["kind"], i["where"]))
    report = {"stats": stats, "issues": issues}
    with open(os.path.join(os.path.dirname(__file__), "health.json"), "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=1)

    cnt = {l: sum(1 for i in issues if i["level"] == l) for l in ("error", "warn", "info")}
    print(f"页面 {stats['html_pages']} · 导航 {len(navs)} · 孤儿 {len(orphans)} · "
          f"error {cnt['error']} / warn {cnt['warn']} / info {cnt['info']}")
    print("-" * 78)
    for i in issues:
        print(f"[{i['level']:5}] {i['kind']:16} {i['where']:26} {i['detail']}")


if __name__ == "__main__":
    main()
