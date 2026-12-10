# -*- coding: utf-8 -*-
"""genlab AI 笔记同步器

把 content/_ai_notes/*.md 登记进站点 ai-notes.html：02 节列表行、03 节未完成清单、
两级详情页 note-<slug>.html。投料区 _drop/ 里的 md 会被收进来（补 frontmatter）。

用法：
  python tools/notes_sync.py status            # 体检：md 数 / 已登记 / 待登记 / 未完成
  python tools/notes_sync.py ingest [--dry]    # _drop/*.md → _ai_notes/*.md
  python tools/notes_sync.py sync   [--dry]    # 未登记 md → 列表行 + 详情页 + 筛选按钮
  python tools/notes_sync.py todo list
  python tools/notes_sync.py todo add --note <slug|标题> --type 待测 --text "..." --next "..." [--anchor s8]
  python tools/notes_sync.py todo done --id 7
  python tools/notes_sync.py publish "说明"
  python tools/notes_sync.py all               # ingest + sync
公共参数：--dry 只打印不落盘；--json 输出机器可读结果。
环境变量：GENLAB_ROOT（默认 D:\\GitHub\\image-gen-lab）
"""
from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(os.environ.get("GENLAB_ROOT", r"D:\GitHub\image-gen-lab")).resolve()
NOTES = ROOT / "content" / "_ai_notes"
DROP = NOTES / "_drop"
# 拖进 Cherry 的文件会改名成 <uuid>.<ext> 落在这个目录；drop 命令靠它认出「刚才拖的那份」
CHERRY_FILES = Path(os.environ.get(
    "CHERRY_FILES_DIR",
    str(Path(os.environ.get("APPDATA", Path.home())) / "CherryStudio" / "Data" / "Files")))
PAGE = ROOT / "ai-notes.html"
STATE = NOTES / ".synced.json"

NAV = [
    ("index.html", "总览"),
    ("evo-x2.html", "EVO-X2"),
    ("macmini-m4-16g.html", "Mac mini M4"),
    ("agent-arch.html", "agent 架构"),
    ("model-test.html", "模型测试"),
    ("ai-notes.html", "AI 笔记"),
]

TYPES = {"待测": "warn", "待补": "warn", "改进": "plan", "已完成": "done"}
CN_NUM = "〇一二三四五六七八九十"


# ------------------------------------------------------------------ 基础工具

def esc(s) -> str:
    return html.escape(str(s if s is not None else ""), quote=True)


def pad(n: int) -> str:
    return str(n).zfill(2)


def today() -> str:
    return datetime.now().strftime("%Y-%m-%d")


def now_hm() -> str:
    return datetime.now().strftime("%H:%M")


def dia(s: str) -> str:
    """2026-12-09 → 2026.12.09"""
    s = str(s or "").strip()
    return s.replace("-", ".") if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s) else (s or "—")


def cn_index(i: int) -> str:
    """1 → 一, 8 → 八（够用到 20）"""
    if i <= 10:
        return CN_NUM[i]
    return "十" + CN_NUM[i - 10] if i < 20 else str(i)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(p)


def load_page() -> str:
    if not PAGE.exists():
        raise SystemExit(f"找不到页面：{PAGE}")
    text = PAGE.read_text(encoding="utf-8")
    # 2026-12-09：AI 笔记搬到了独立站（D://AI笔记），这个页面换成了指路页。
    # 那道闸门留着——以后谁再拿这份脚本对这个站跑同步，也不会把指路页改成一锅粥。
    if 'id="tbl-notes"' not in text:
        raise SystemExit(
            f"{PAGE.name} 里没有笔记表（id=tbl-notes），说明这一页已经迁出。\n"
            "AI 笔记现在在 D:\\AI笔记\\，那边的 tools/notes_sync.py 才是管它的那份。")
    return text


def save_page(text: str, dry: bool, log: list) -> None:
    if dry:
        log.append(f"[dry] ai-notes.html 将写入 {len(text)} 字节")
        return
    PAGE.write_text(text, encoding="utf-8")


# ------------------------------------------------------------------ frontmatter

def parse_front(raw: str):
    meta, body = {}, raw
    lines = raw.split("\n")
    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end:
            body = "\n".join(lines[end + 1:])
            key = None
            for ln in lines[1:end]:
                if not ln.strip():
                    continue
                m = re.match(r"^\s+-\s*(.*)$", ln)
                if m and key:
                    if not isinstance(meta.get(key), list):
                        meta[key] = []
                    meta[key].append(unquote(m.group(1)))
                    continue
                m = re.match(r"^([A-Za-z_][\w-]*)\s*:\s*(.*)$", ln)
                if not m:
                    continue
                key, val = m.group(1), m.group(2).strip()
                if val == "":
                    meta[key] = []
                elif val.startswith("[") and val.endswith("]"):
                    meta[key] = [unquote(x) for x in val[1:-1].split(",") if x.strip()]
                else:
                    meta[key] = unquote(val)
    return meta, body.strip("\n")


def unquote(s: str) -> str:
    s = str(s).strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "'\"":
        s = s[1:-1]
    return s.strip()


def tags_of(meta) -> list:
    v = meta.get("tags")
    if isinstance(v, list):
        out = v
    else:
        out = re.split(r"[,，\s]+", str(v or ""))
    return [t for t in (x.strip() for x in out) if t]


def section_of(body: str, keys=("未完成", "待办", "还没", "没做", "TODO", "ToDo", "todo")) -> dict | None:
    """找「还没做」那一节：返回 {heading, index, rows:[{type,text,next}], anchor}"""
    lines = body.split("\n")
    start = None
    for i, ln in enumerate(lines):
        m = re.match(r"^##\s+(.*)$", ln)
        if m and any(k in m.group(1) for k in keys):
            start = i
            heading = m.group(1).strip()
            break
    if start is None:
        return None
    seg = []
    for ln in lines[start + 1:]:
        if re.match(r"^##\s+", ln):
            break
        seg.append(ln)
    rows = []
    # 1) pipe 表：类型 | 事 | 下一步
    pipe = [l.strip() for l in seg if l.strip().startswith("|")]
    if len(pipe) >= 3:
        cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in pipe]
        for r in cells[1:]:
            if all(re.fullmatch(r":?-{2,}:?", c) for c in r):
                continue
            if len(r) < 2:
                continue
            typ = r[0] or "待测"
            rows.append({
                "type": typ if typ in TYPES else "待测",
                "text": r[1],
                "next": r[2] if len(r) > 2 else "",
            })
    if not rows:
        # 2) 复选框 / 破折号列表，用 ｜ 分段
        for ln in seg:
            m = re.match(r"^\s*[-*]\s*(?:\[( |x|X)\]\s*)?(.*)$", ln)
            if not m:
                continue
            parts = [p.strip() for p in re.split(r"[｜|]", m.group(2)) if p.strip()]
            if not parts:
                continue
            typ = parts[0] if parts[0] in TYPES else "待测"
            rows.append({
                "type": typ,
                "text": parts[1] if len(parts) > 1 else parts[0],
                "next": parts[2] if len(parts) > 2 else "",
                "done": m.group(1).lower() == "x",
            })
    idx = sum(1 for ln in lines[:start] if re.match(r"^##\s+", ln)) + 1
    return {"heading": heading, "index": idx, "rows": rows}


# ------------------------------------------------------------------ 读笔记

def slug_of(stem: str) -> str:
    s = re.sub(r"\d{4}-\d{2}-\d{2}", "", stem)
    s = s.strip("-_ ")
    s = s.lower().replace(" ", "-")
    s = re.sub(r"[^0-9a-z\u4e00-\u9fff-]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s or "note"


def read_note(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    meta, body = parse_front(raw)
    title = str(meta.get("title") or "").strip()
    h1 = re.search(r"^#\s+(.+)$", body, re.M)
    if not title and h1:
        title = h1.group(1).strip()
        body = re.sub(r"^#\s+.+\n?", "", body, count=1, flags=re.M)
    if not title:
        title = path.stem
    date = str(meta.get("date") or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
        m = re.search(r"\d{4}-\d{2}-\d{2}", path.stem)
        date = m.group(0) if m else today()
    sec = section_of(body)
    todos = list(sec["rows"]) if sec else []
    fm_todo = meta.get("todo")
    if isinstance(fm_todo, list):
        for item in fm_todo:
            parts = [p.strip() for p in re.split(r"[｜|]", str(item)) if p.strip()]
            if parts:
                typ = parts[0] if parts[0] in TYPES else "待测"
                todos.append({"type": typ,
                              "text": parts[1] if len(parts) > 1 else parts[0],
                              "next": parts[2] if len(parts) > 2 else ""})
    summary = str(meta.get("summary") or "").strip()
    if not summary:
        para = next((l.strip() for l in body.split("\n")
                     if l.strip() and not l.strip().startswith(("#", "|", "```", "-", "*"))), "")
        para = re.sub(r"[*`_\[\]]", "", para)
        first = re.split(r"[。！？]", para)[0].strip() or para
        summary = first if len(first) <= 60 else first[:58] + "…"
    page = str(meta.get("page") or "").strip()
    return {
        "file": path.name,
        "path": path,
        "stem": path.stem,
        "slug": slug_of(path.stem),
        "page": page or f"note-{slug_of(path.stem)}.html",
        "title": title,
        "date": date,
        "time": str(meta.get("time") or "").strip(),
        "project": str(meta.get("project") or "未分类").strip(),
        "tags": tags_of(meta),
        "status": str(meta.get("status") or "inbox").strip(),
        "summary": summary,
        "body": body,
        "meta": meta,
        "todos": [t for t in todos if t.get("type") != "已完成" and not t.get("done")],
        "todo_section": sec["index"] if sec else None,
    }


def all_notes() -> list:
    if not NOTES.exists():
        return []
    st = load_state()
    out = []
    for f in sorted(NOTES.glob("*.md")):
        if re.match(r"^readme", f.name, re.I):
            continue
        try:
            n = read_note(f)
        except Exception as e:  # 单条坏掉不该拖垮全部
            print(f"[skip] {f.name}: {e}", file=sys.stderr)
            continue
        if st.get(f.name, {}).get("page"):
            n["page"] = st[f.name]["page"]  # 页面名以登记表为准（手建页可能另起名）
        out.append(n)
    return out


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_state(st: dict, dry: bool, log: list) -> None:
    if dry:
        return
    NOTES.mkdir(parents=True, exist_ok=True)
    STATE.write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ Markdown → HTML

def inline(s: str) -> str:
    s = esc(s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = s.replace("&quot;", '"')
    return s


def render_md(md: str) -> str:
    lines, out = md.split("\n"), []
    i, n, in_code, buf = 0, len(md.split("\n")), False, []
    while i < n:
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            if in_code:
                out.append('<pre class="cmd"><code>' + esc("\n".join(buf)) + "</code></pre>")
                buf, in_code = [], False
            else:
                in_code = True
            i += 1
            continue
        if in_code:
            buf.append(ln)
            i += 1
            continue
        if not s:
            i += 1
            continue
        m = re.match(r"^(#{3,4})\s+(.*)$", s)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{inline(m.group(2))}</h{lvl}>")
            i += 1
            continue
        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
            body = [r for r in cells[1:] if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            t = ['<div class="table-wrap"><table>', "<thead><tr>"]
            t += [f"<th>{inline(c)}</th>" for c in cells[0]]
            t.append("</tr></thead><tbody>")
            for r in body:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("\n".join(t))
            continue
        m = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", s)
        if m:
            ordered = bool(re.match(r"^\s*\d+\.", s))
            items = []
            while i < n:
                cur = lines[i].strip()
                mm = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", cur)
                if not mm:
                    break
                items.append(mm.group(2))
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        if s.startswith(">"):
            buf2 = []
            while i < n and lines[i].strip().startswith(">"):
                buf2.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append('<div class="marker">' + inline(" ".join(buf2)) + "</div>")
            continue
        para = []
        while i < n and lines[i].strip() and not re.match(r"^\s*(#{1,4}\s|[-*]\s|\d+\.\s|\||```|>)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
        else:
            i += 1
    return "\n".join(out)


def sections_of(note: dict) -> list:
    """按 ## 切节：[(序号, 标题, 正文 html, 锚点)]"""
    body = note["body"]
    parts = re.split(r"^##\s+(.*)$", body, flags=re.M)
    head = parts[0]
    secs = []
    for k in range(1, len(parts), 2):
        title = parts[k].strip()
        content = parts[k + 1] if k + 1 < len(parts) else ""
        secs.append((len(secs) + 1, title, render_md(content), f"s{len(secs) + 1}"))
    lead = render_md(head) if head.strip() else ""
    return lead, secs


def detail_html(note: dict) -> str:
    lead, secs = sections_of(note)
    def navlink(href: str, label: str) -> str:
        cur = ' aria-current="page"' if href == "ai-notes.html" else ""
        return f'<a href="{href}"{cur}>{esc(label)}</a>'

    nav = "\n      ".join(navlink(h, l) for h, l in NAV)
    def toclink(i: int, title: str, anchor: str) -> str:
        clean = re.sub(r"^[一二三四五六七八九十]+[、.]\s*", "", title)
        return f'<a href="#{anchor}">{pad(i)} {esc(clean)}</a>'

    toc = ""
    if len(secs) >= 2:
        items = "\n    ".join(toclink(i, t, a) for i, t, _, a in secs)
        toc = f'  <nav class="toc" aria-label="本页目录">\n    <b>目录</b>\n    {items}\n  </nav>\n'
    body = []
    if lead:
        plain = re.sub(r"<[^>]+>", "", lead).strip()
        if plain[:40] != note["summary"][:40]:
            body.append(lead)
    for i, t, html, anchor in secs:
        body.append(f"""  <section class="section" id="{anchor}">
    <div class="section-head">
      <div><span class="section-num">{pad(i)} / Note</span><h2>{esc(t)}</h2></div>
    </div>

{html}
  </section>""")
    if not secs:
        body.append('  <div class="empty"><h3>这条笔记还没有正文</h3><p>源文件：<code>' + esc(rel(note["path"])) + "</code></p></div>")
    badge = f' <span class="badge accent">{esc(note["project"])}</span>'
    if note["todos"]:
        badge += f' <a class="badge warn" href="ai-notes.html#open">未完成 {len(note["todos"])} 项</a>'
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in note["tags"])
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(note['title'])} · {esc(note['date'])} · image-gen-lab</title>
<meta name="description" content="{esc(note['summary'])}">
<meta name="generator" content="tools/notes_sync.py">
<link rel="icon" type="image/svg+xml" href="assets/favicon.svg">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>

<header class="sitebar">
  <div class="sitebar-in">
    <a class="brand" href="index.html">image-gen-lab<span>DEVICE RECORDS</span></a>
    <nav class="site-nav" aria-label="站点导航">
      {nav}
    </nav>
  </div>
</header>

<main class="wrap page">

  <p class="crumb"><a href="index.html">首页</a><span class="sep">/</span><a href="ai-notes.html">AI 笔记</a><span class="sep">/</span><span>{esc(note['title'][:24])}</span></p>
  <p class="kicker">Note / {esc(note['date'])}{(' · ' + esc(note['time'])) if note['time'] else ''} · {esc(note['project'])}</p>
  <h1>{esc(note['title'])}{badge}</h1>
  <p class="lede">{esc(note['summary'])}</p>

{toc}
  <div class="marker">
    <b>这条笔记的出处</b>　源文件 <code>{esc(rel(note['path']))}</code>；正文由 <code>tools/notes_sync.py</code> 渲染，改内容改 md，别手改本页。
  </div>

{chr(10).join(body)}

  <footer>
    {esc(note['title'])} · {esc(dia(note['date']))}<br>
    <a href="ai-notes.html">← 回 AI 笔记</a> · <a href="index.html">回设备总览</a>
  </footer>

</main>

  <script src="assets/site.js" defer></script>
</body>
</html>
"""


# ------------------------------------------------------------------ 页面登记

def note_row(note: dict) -> str:
    n_open = len(note["todos"])
    secs = len(re.findall(r"^##\s+", note["body"], re.M))
    tables = len(re.findall(r"^\|.*\|$", note["body"], re.M)) and len(
        re.findall(r"^\|\s*-{2,}", note["body"], re.M)) or 0
    status = " ".join(dict.fromkeys([note["project"]] + note["tags"] + (["todo"] if n_open else [])))
    badge = (f'<a class="badge warn" href="#open" aria-label="这条笔记还有 {n_open} 项没做完，跳到未完成清单">未完成 {n_open}</a>'
             if n_open else '<span class="badge ok">已完成</span>')
    tags = "".join(f'<span class="tag">{esc(t)}</span>' for t in note["tags"])
    cls = ' class="row-open"' if n_open else ""
    return f"""          <tr{cls} data-src="{esc(note['file'])}" data-status="{esc(status)}">
            <td class="num">{esc(dia(note['date']))}</td>
            <td>{esc(note['project'])}</td>
            <td><a href="{esc(note['page'])}">{esc(note['title'])}<span class="sub">{esc(note['summary'][:90])}</span></a></td>
            <td>{badge}</td>
            <td><div class="tags">{tags}</div></td>
            <td class="num">{secs} 节<br><small>{tables} 张表</small></td>
            <td><a href="{esc(note['page'])}">→</a></td>
          </tr>"""


def open_rows(note: dict) -> list:
    rows = []
    anchor = f"#{'s' + str(note['todo_section'])}" if note["todo_section"] else ""
    for t in note["todos"]:
        typ = t["type"] if t["type"] in TYPES else "待测"
        rows.append(f"""          <tr data-status="{esc(typ)}" data-src="{esc(note['file'])}">
            <td class="num">00</td>
            <td><a href="{esc(note['page'])}">{esc(note['title'][:22])}</a><span class="sub">{esc(dia(note['date']))}</span></td>
            <td><span class="tag {TYPES[typ]}">{esc(typ)}</span></td>
            <td>{esc(t['text'])}</td>
            <td>{esc(t['next'])}</td>
            <td class="num"><a href="{esc(note['page'] + anchor)}">{'第 ' + str(note['todo_section']) + ' 节' if anchor else '见正文'}</a></td>
          </tr>""")
    return rows


def join_rows(rows: list) -> str:
    """行之间统一 10 空格缩进，凑成 <tbody> 内的一段"""
    if not rows:
        return "\n        "
    return "\n          " + "\n          ".join(r.strip() for r in rows) + "\n        "


TBL_NOTES = re.compile(r'(<table[^>]*id="tbl-notes"[^>]*>.*?<tbody>)(.*?)(</tbody>)', re.S)
TBL_OPEN = re.compile(r'(<table[^>]*id="tbl-open"[^>]*>.*?<tbody>)(.*?)(</tbody>)', re.S)


def register(text: str, note: dict, log: list, with_open: bool = True) -> str:
    # 02 列表行：按日期倒序插到合适位置
    m = TBL_NOTES.search(text)
    if not m:
        log.append("!! 找不到 #tbl-notes，跳过列表行")
    else:
        tbody = m.group(2)
        rows = [x.strip() for x in re.findall(r"\s*<tr.*?</tr>", tbody, re.S)]
        new = note_row(note)
        pos, dates = 0, []
        for r in rows:
            d = re.search(r'<td class="num">([\d.]+)</td>', r)
            dates.append(d.group(1) if d else "")
        target = dia(note["date"])
        for i, d in enumerate(dates):
            if d >= target:
                pos = i + 1
        body_rows = [r.strip() for r in rows[:pos]] + [new.strip()] + [r.strip() for r in rows[pos:]]
        text = text[:m.start()] + m.group(1) + join_rows(body_rows) + m.group(3) + text[m.end():]
        log.append(f"+ 列表行 {note['title'][:30]}")

    # 03 未完成清单
    orows = open_rows(note) if with_open else []
    if orows:
        m = TBL_OPEN.search(text)
        if not m:
            log.append("!! 找不到 #tbl-open，未完成项未登记")
        else:
            tbody = m.group(2)
            text = text[:m.start()] + m.group(1) + tbody.rstrip() + "\n" + "\n".join(orows) + "\n        " + m.group(3) + text[m.end():]
            log.append(f"+ 未完成 {len(orows)} 项")

    return text


def add_filters(text: str, names: list, log: list) -> str:
    m = re.search(r'(<div class="filters" data-filter-bar data-filter-target="tbl-notes".*?)(\n\s*<span class="count")', text, re.S)
    if not m:
        return text
    block = m.group(1)
    for name in dict.fromkeys(names):
        if not name or name in ("未分类", "AI笔记") or f'data-filter="{esc(name)}"' in block:
            continue
        btn = f'\n      <button type="button" data-filter="{esc(name)}" aria-pressed="false">{esc(name)} <span data-n="{esc(name)}">0</span></button>'
        block += btn
        log.append(f"+ 筛选按钮 {name}")
    return text[:m.start()] + block + m.group(2) + text[m.end():]


def renumber_open(text: str) -> tuple:
    m = TBL_OPEN.search(text)
    if not m:
        return text, 0
    tbody = m.group(2)
    count = [0]

    def rep(mo):
        count[0] += 1
        return mo.group(1) + pad(count[0]) + mo.group(3)

    new = re.sub(r'(<tr[^>]*>\s*<td class="num">)(\d{1,3})(</td>)', rep, tbody)
    return text[:m.start()] + m.group(1) + new + m.group(3) + text[m.end():], count[0]


def prune_filters(text: str) -> str:
    """按当前行重算筛选按钮：删掉指向空集的，补上项目与「≥2 条笔记」的新标签。

    已经手工挑好的按钮，只要还有行命中就留着——不因为只被一条笔记用就撤掉。
    """
    m = re.search(r'(<div class="filters" data-filter-bar data-filter-target="tbl-notes".*?)(\n\s*<span class="count")', text, re.S)
    tbm = TBL_NOTES.search(text)
    if not m or not tbm:
        return text
    tokens = Counter()
    for ds in re.findall(r'data-status="([^"]*)"', tbm.group(2)):
        tokens.update(ds.split())
    projects = {n["project"] for n in all_notes()}
    keep = {"all", "todo", "已完成"} | {t for t, c in tokens.items() if c > 0}

    block = m.group(1)
    block = re.sub(r'\n\s*<button type="button" data-filter="([^"]*)"[^>]*>.*?</button>',
                   lambda mo: mo.group(0) if mo.group(1) in keep else "", block, flags=re.S)

    add = [p for p in sorted(projects) if tokens.get(p)]
    add += sorted(t for t, c in tokens.items() if c >= 2 and t not in projects and t != "todo")
    for name in add:
        if f'data-filter="{esc(name)}"' not in block:
            block += f'\n      <button type="button" data-filter="{esc(name)}" aria-pressed="false">{esc(name)} <span data-n="{esc(name)}">0</span></button>'
    return text[:m.start()] + block + m.group(2) + text[m.end():]


def refresh_counts(text: str) -> str:
    m = TBL_NOTES.search(text)
    total = len(re.findall(r"<tr", m.group(2))) if m else 0
    projects = set(re.findall(r"<tr.*?<td>(.*?)</td>", m.group(2), re.S)) if m else set()
    projects = {re.sub(r"<[^>]+>", "", p).strip() for p in projects}
    projects.discard("")
    dates = re.findall(r'<td class="num">(\d{4}\.\d{2}\.\d{2})</td>', m.group(2)) if m else []
    latest = max(dates) if dates else "—"

    text = re.sub(r'(id="n-total">)\d+(<)', rf"\g<1>{total}\g<2>", text)
    text = re.sub(r'(id="n-projects">)\d+(<)', rf"\g<1>{len(projects)}\g<2>", text)
    text = re.sub(r'(id="n-latest">)[^<]*(<)', rf"\g<1>{latest}\g<2>", text)
    text = re.sub(r"看全部笔记 · \d+ 条", f"看全部笔记 · {total} 条", text)
    text = re.sub(r"(<h2>全部笔记 <span class=\"badge neutral\">)\d+ 条", rf"\g<1>{total} 条", text)
    return text


# ------------------------------------------------------------------ 命令

def cmd_status(args, log):
    notes = all_notes()
    st = load_state()
    page = load_page()
    m = TBL_NOTES.search(page)
    rows = len(re.findall(r"<tr", m.group(2))) if m else 0
    mo = TBL_OPEN.search(page)
    open_total = len(re.findall(r"<tr", mo.group(2))) if mo else 0
    open_live = len([1 for r in re.findall(r"<tr.*?</tr>", mo.group(2), re.S) if "is-done" not in r]) if mo else 0
    pending = [n["file"] for n in notes if n["file"] not in st]
    dropped = [p.name for p in DROP.glob("*.md")
               if DROP.exists() and not re.match(r"^readme", p.name, re.I)] if DROP.exists() else []
    out = {
        "root": str(ROOT),
        "page": str(PAGE),
        "notes_md": len(notes),
        "notes_rows": rows,
        "registered": len(st),
        "pending": pending,
        "drop_queue": dropped,
        "open_rows": open_total,
        "open_live": open_live,
    }
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
    else:
        print(f"仓库      {out['root']}")
        print(f"笔记 md   {out['notes_md']} 个 | 页面列表 {out['notes_rows']} 行 | 已登记 {out['registered']}")
        print(f"待登记    {len(pending)} 个" + ("" if not pending else "：" + "、".join(pending)))
        print(f"投料队列  {len(dropped)} 个" + ("" if not dropped else "：" + "、".join(dropped)))
        print(f"未完成    {open_live} 项未关 / {open_total} 行（含已关）")
        if not pending and not dropped:
            print("链路一致，没有待处理的东西。")


def cmd_list(args, log):
    notes = all_notes()
    st = load_state()
    data = [{
        "file": n["file"], "title": n["title"], "date": n["date"], "project": n["project"],
        "tags": n["tags"], "page": n["page"], "todos": len(n["todos"]),
        "registered": n["file"] in st,
    } for n in notes]
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return
    for d in data:
        flag = "已登记" if d["registered"] else "待登记"
        print(f"{d['date']}｜{d['project']}｜{d['title']}｜{d['todos']} 项未完成｜{flag}｜{d['page']}")


def cmd_new(args, log):
    """直接在笔记目录里新建一条（用于对话里口述的短笔记，不必先落投料区）"""
    body = (args.body or "").strip()
    if not body:
        raise SystemExit("正文是空的：用 --body 传 markdown")
    title = (args.title or "").strip() or body.splitlines()[0].lstrip("# ").strip()[:60]
    date = args.date or today()
    stem = f"{date}-{slug_of(title)}"
    dest = NOTES / f"{stem}.md"
    n = 2
    while dest.exists():
        dest = NOTES / f"{stem}-{n}.md"
        n += 1
    tags = args.tags or "AI笔记"
    sec = section_of(body)
    open_n = len(sec["rows"]) if sec else 0
    head = ["---", f"title: {title}", f"date: {date}", f"time: {now_hm()}",
            f"project: {args.project or '未分类'}", f"tags: [{tags}]",
            "status: inbox", f"open: {open_n}", "---"]
    NOTES.mkdir(parents=True, exist_ok=True)
    if not args.dry:
        dest.write_text("\n".join(head) + "\n\n" + body + "\n", encoding="utf-8")
        log.append(f"+ 新笔记 {rel(dest)}（{open_n} 项未完成）")
    else:
        log.append(f"[dry] 新笔记 {rel(dest)}")
    cmd_sync(args, log)


def vocabulary() -> tuple:
    """只用 frontmatter 的词：项目与标签各出现几次。不读正文。"""
    notes = all_notes()
    proj = Counter(n["project"] for n in notes if n["project"])
    tags = Counter(t for n in notes for t in n["tags"])
    return ([{"name": k, "count": v} for k, v in proj.most_common()],
            [{"name": k, "count": v} for k, v in tags.most_common()])


def cmd_tags(args, log):
    proj, tags = vocabulary()
    if args.json:
        print(json.dumps({"projects": proj, "tags": tags}, ensure_ascii=False, indent=2))
        return
    print("项目：" + "、".join(f"{x['name']}({x['count']})" for x in proj))
    print("标签：" + "、".join(f"{x['name']}({x['count']})" for x in tags))


def cmd_tag(args, log):
    notes = all_notes()
    key = (args.file or "").lower()
    hit = next((n for n in notes if key and (key in n["file"].lower() or key in n["slug"].lower()
                                             or key in n["title"].lower())), None)
    if not hit:
        raise SystemExit(f"找不到笔记：{args.file}")
    meta = dict(hit["meta"])
    meta.setdefault("title", hit["title"])
    meta.setdefault("date", hit["date"])
    if args.project:
        meta["project"] = args.project
    if args.tags is not None:
        meta["tags"] = split_tags(args.tags)
    head = ["---"]
    for k, v in meta.items():
        head.append(f"{k}: [{', '.join(str(x) for x in v)}]" if isinstance(v, list) else f"{k}: {v}")
    head.append("---")
    if not args.dry:
        hit["path"].write_text("\n".join(head) + "\n\n" + hit["body"].strip() + "\n", encoding="utf-8")
        log.append(f"~ 改分类 {hit['file']} → {meta.get('project')} / {', '.join(meta['tags']) if isinstance(meta.get('tags'), list) else meta.get('tags')}")
    cmd_sync(args, log)


def body_digest(text: str) -> str:
    """正文指纹：剥掉 frontmatter、统一换行、去首尾空白后的 sha256 前 16 位。

    用来证明「收料过程没改过正文」——落盘副本与源文件算出来的这个值必须一样。
    """
    _, body = parse_front(text)
    norm = body.replace("\r\n", "\n").replace("\r", "\n").strip()
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:16]


def split_tags(raw: str) -> list:
    """切标签。小模型常把 `模型测试、评测` 或空格分隔地塞进来，都要认。"""
    return [t.strip() for t in re.split(r"[,，、;；/|]+|\s{2,}", raw or "") if t.strip()]


def serial_front(meta: dict) -> str:
    """frontmatter 序列化，字段顺序稳定，免得每次同步都抖一遍。"""
    order = ["title", "date", "time", "project", "tags", "summary",
             "status", "open", "page", "id"]
    keys = [k for k in order if k in meta] + [k for k in meta if k not in order]
    lines = ["---"]
    for k in keys:
        v = meta[k]
        if isinstance(v, list):
            lines.append(f"{k}: [{', '.join(str(x) for x in v)}]")
        elif v is not None and str(v).strip() != "":
            lines.append(f"{k}: {v}")
    lines.append("---")
    return "\n".join(lines)


def resolve_source(raw: str):
    """把模型给的路径认成真实文件；认不出返回 None，让调用方决定怎么兜。

    支持：绝对路径、引号包着、file:// 前缀、@前缀、纯文件名
    （纯文件名会去 Cherry 的附件目录 %APPDATA%\\CherryStudio\\Data\\Files 里找，
    因为拖进 Cherry 的文件会被改名成 <uuid>.md 放在那里）。
    小模型常把 "latest"、"待提供具体文件路径"、空串填进 paths——这些不当路径，返回 None。
    """
    s = (raw or "").strip().strip('"').strip("'").lstrip("@")
    s = re.sub(r"^file:/*", "", s)
    if not s or not re.search(r"\.(md|markdown)$", s, re.I):
        return None
    p = Path(s)
    cands = [p] if p.is_absolute() else [ROOT / p, DROP / p, CHERRY_FILES / p.name, Path.home() / p]
    for c in cands:
        try:
            if c.is_file():
                return c
        except OSError:
            continue
    return None


def newest_attachments(n: int = 1) -> list:
    """Cherry 附件目录里最新的 N 份 md（按修改时间倒序）。"""
    if not CHERRY_FILES.exists():
        return []
    files = [p for p in CHERRY_FILES.glob("*.md") if p.is_file()]
    files.sort(key=lambda p: p.stat().st_mtime, reverse=True)
    return files[:n]


def cmd_drop(args, log):
    """收一条「已经落盘的 md」：只认路径，原样复制正文，绝不让调用方传正文。

    这是给助手用的入口。拖进 Cherry 的 md 会变成 <uuid>.md，文件名丢了，
    所以标题取 frontmatter > 一级标题 > --title（uuid 不当标题）。
    写盘之后用 sha256 比对正文，把「没改过一个字」变成可验证的事实。
    """
    paths = list(args.path or [])
    if getattr(args, "latest", 0):
        recent = newest_attachments(args.latest)
        paths += [str(p) for p in recent]
        log.append(f"按时间取 Cherry 附件里最新的 {len(recent)} 份 md")
    if not paths:
        raise SystemExit("要传 --path（可重复，一次多篇），或用 --latest 取最近拖进来的")
    NOTES.mkdir(parents=True, exist_ok=True)
    out = []
    for raw in paths:
        src = resolve_source(raw)
        if src is None:
            # 小模型常把占位符、"latest"、空串填进 paths。别让一句胡话卡住整批：
            # 附件目录里最新的那份通常就是要收的那份，收下并在日志里说清楚。
            cand = newest_attachments(1)
            if not cand:
                log.append(f"! 跳过「{raw}」：认不出路径，附件目录也是空的")
                continue
            src = cand[0]
            log.append(f"! 路径「{raw}」不可用，改收附件目录里最新的一份：{src.name}")
        text = src.read_text(encoding="utf-8")
        meta, body = parse_front(text)
        before = body_digest(text)
        h1 = re.search(r"^#\s+(.+)$", body, re.M)
        title = str(meta.get("title") or (h1.group(1).strip() if h1 else "")
                    or args.title or "").strip()
        if not title:
            log.append(f"! 跳过 {src.name}：既没有 frontmatter title 也没有一级标题，"
                       f"需要 --title 给一个（不会拿正文首句凑）")
            out.append({"file": src.name, "title": "", "error": "缺标题",
                        "intact": None, "hint": "让用户给一个标题，再收一次"})
            continue
        date = str(meta.get("date") or "").strip()
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            m = re.search(r"\d{4}-\d{2}-\d{2}", src.stem)
            date = m.group(0) if m else today()
        project = str(meta.get("project") or args.project or "").strip()
        tags = tags_of(meta)
        if not tags and args.tags:
            tags = split_tags(args.tags)
        sec = section_of(body)
        fm = dict(meta)
        fm["title"] = title
        fm["date"] = date
        fm.setdefault("time", now_hm())
        fm["project"] = project or "未分类"
        fm["tags"] = tags
        if not str(fm.get("summary") or "").strip():
            fm.pop("summary", None)
        fm.setdefault("status", "inbox")
        fm["open"] = len(sec["rows"]) if sec else 0

        stem = f"{date}-{slug_of(title)}"
        dest = NOTES / f"{stem}.md"
        n = 2
        while dest.exists():
            old = body_digest(dest.read_text(encoding="utf-8"))
            if old == before:  # 同一篇又拖了一次：认成已存在，不产生重复
                log.append(f"= 已存在（正文一致，跳过）：{rel(dest)}")
                out.append({"file": dest.name, "title": title, "project": fm["project"],
                            "tags": tags, "authored": False, "intact": True,
                            "sha256": before, "open": fm["open"]})
                dest = None
                break
            dest = NOTES / f"{stem}-{n}.md"
            n += 1
        if dest is None:
            continue
        if args.dry:
            log.append(f"[dry] 收料 {src.name} → {rel(dest)}")
            out.append({"file": dest.name, "title": title, "project": fm["project"],
                        "tags": tags, "authored": False, "intact": True, "sha256": before,
                        "open": fm["open"]})
            continue
        dest.write_text(serial_front(fm) + "\n\n" + body.strip() + "\n", encoding="utf-8")
        after = body_digest(dest.read_text(encoding="utf-8"))
        intact = after == before
        log.append(f"收下 {src.name} → {rel(dest)}｜正文 {'逐字一致' if intact else '被改动!'}"
                   f"（sha {before}）｜{fm['open']} 项未完成")
        if not intact:
            log.append(f"! 正文指纹不一致：源 {before} / 落盘 {after}")
        out.append({"file": dest.name, "title": title, "project": fm["project"],
                    "tags": tags, "authored": False, "intact": intact,
                    "sha256": after, "open": fm["open"]})

    cmd_sync(args, log)

    notes = {n["file"]: n for n in all_notes()}
    for item in out:
        n = notes.get(item["file"])
        if n:
            item["page"] = n["page"]
            item["todos"] = len(n["todos"])  # 03 节里真实条数，可能与 frontmatter 的 open 不同
    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=2))
        print("\n".join(x for x in log if x), file=sys.stderr)  # 日志走 stderr，别污染 JSON
        log.clear()


def cmd_ingest(args, log):
    if not DROP.exists():
        DROP.mkdir(parents=True, exist_ok=True)
        log.append(f"建投料区 {rel(DROP)}")
    files = [p for p in sorted(DROP.glob("*.md")) if not re.match(r"^readme", p.name, re.I)]
    if not files:
        log.append("投料区是空的")
        return
    done_dir = DROP / "_done" / today()
    for f in files:
        note = read_note(f)
        stem = f.stem
        if not re.search(r"\d{4}-\d{2}-\d{2}", stem):
            stem = f"{note['date']}-{stem}"
        dest = NOTES / f"{stem}.md"
        n = 2
        while dest.exists():
            dest = NOTES / f"{stem}-{n}.md"
            n += 1
        meta = dict(note["meta"])
        meta.setdefault("title", note["title"])
        meta["date"] = note["date"]
        meta.setdefault("time", now_hm())
        meta.setdefault("project", args.project or "未分类")
        meta["tags"] = note["tags"] or ([t.strip() for t in args.tags.split(",") if t.strip()]
                                        if getattr(args, "tags", None) else [])
        meta.setdefault("status", "inbox")
        meta["open"] = len(note["todos"])
        if args.dry:
            log.append(f"[dry] 收下 {f.name} → {rel(dest)}（{len(note['todos'])} 项未完成）")
            continue
        head = ["---"]
        for k, v in meta.items():
            if isinstance(v, list):
                head.append(f"{k}: [{', '.join(str(x) for x in v)}]")
            else:
                head.append(f"{k}: {v}")
        head.append("---")
        dest.write_text("\n".join(head) + "\n\n" + note["body"].strip() + "\n", encoding="utf-8")
        done_dir.mkdir(parents=True, exist_ok=True)
        f.rename(done_dir / f.name)
        log.append(f"收下 {f.name} → {rel(dest)}（{len(note['todos'])} 项未完成）")


def meta_sig(note: dict) -> str:
    """分类相关的指纹：标题/日期/项目/标签/摘要。这五样一变，02 那行就得重画。"""
    raw = "|".join([note["title"], note["date"], note["project"], ",".join(note["tags"]), note["summary"]])
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12]


def drop_rows(text: str, note: dict, keep_open: bool) -> str:
    """把某条 md 在页面上的旧行删掉（重画用）。手写的行没有 data-src，就按详情页链接认。
    keep_open=True 时保留 03 节的行——手写的尾巴不归生成器管。"""
    fname, page = note["file"], note["page"]

    def strip_rows(block: str) -> str:
        rows = [x.strip() for x in re.findall(r"\s*<tr.*?</tr>", block, re.S)]
        rows = [r for r in rows if fname not in r and f'"{page}"' not in r]
        return join_rows(rows)

    m = TBL_NOTES.search(text)
    if m:
        text = text[:m.start()] + m.group(1) + strip_rows(m.group(2)) + m.group(3) + text[m.end():]
    if not keep_open:
        m = TBL_OPEN.search(text)
        if m:
            text = text[:m.start()] + m.group(1) + strip_rows(m.group(2)) + m.group(3) + text[m.end():]
    return text


def cmd_sync(args, log):
    notes = all_notes()
    st = load_state()
    text = load_page()
    pending = [n for n in notes if n["file"] not in st]
    changed = [n for n in notes if n["file"] in st and (
        getattr(args, "force", False) or (st[n["file"]].get("sig") and st[n["file"]].get("sig") != meta_sig(n)))]
    if not pending and not changed:
        log.append("没有待登记的 md")
    for n in changed:
        st.setdefault(n["file"], {})
        manual = bool(st[n["file"]].get("manual"))
        text = drop_rows(text, n, keep_open=manual)
        text = register(text, n, log, with_open=not manual)
        log.append(f"~ 重画 {n['file']}（分类/摘要变了）")
        st[n["file"]]["sig"] = meta_sig(n)
        st[n["file"]]["title"] = n["title"]
    for n in pending:
        page_path = ROOT / n["page"]
        if not args.dry:
            if not page_path.exists() or n["meta"].get("page"):
                page_path.write_text(detail_html(n), encoding="utf-8")
                log.append(f"+ 详情页 {n['page']}")
            else:
                log.append(f"= 详情页已存在，保留 {n['page']}")
        else:
            log.append(f"[dry] 详情页 {n['page']}")
        text = register(text, n, log)
        st[n["file"]] = {"page": n["page"], "title": n["title"], "sig": meta_sig(n),
                         "manual": False, "at": datetime.now().isoformat(timespec="seconds")}
    text, open_total = renumber_open(text)
    text = refresh_counts(text)
    text = prune_filters(text)
    save_page(text, args.dry, log)
    save_state(st, args.dry, log)
    if open_total:
        log.append(f"未完成清单共 {open_total} 行")
    for n in notes:
        miss = [x for x, bad in (("tags", not n["tags"]), ("project", n["project"] == "未分类")) if bad]
        if miss:
            log.append(f"! 缺 {', '.join(miss)}：{n['file']} —— 用 notes_set_meta 补，补完这一行会原地重画")


def cmd_todo(args, log):
    text = load_page()
    m = TBL_OPEN.search(text)
    if not m:
        raise SystemExit("页面里没有 #tbl-open")
    tbody = m.group(2)
    rows = re.findall(r"<tr.*?</tr>", tbody, re.S)
    if args.action == "list":
        data = []
        for r in rows:
            cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", r, re.S)]
            note_name = re.sub(r"(?<=\D)(\d{4}\.\d{2}\.\d{2})$", r" · \1", cells[1])
            data.append({"id": cells[0], "note": note_name, "type": cells[2], "text": cells[3],
                         "next": cells[4], "where": cells[5], "done": "is-done" in r})
        if args.json:
            print(json.dumps([d for d in data if not d["done"] or args.all], ensure_ascii=False, indent=2))
        else:
            for d in data:
                if d["done"] and not args.all:
                    continue
                print(f"{d['id']} [{d['type']}] {d['note']}｜{d['text']}" + (f"｜{d['next']}" if d["next"] else "")
                      + ("  ✔已完成" if d["done"] else ""))
        return
    if args.action == "add":
        note = next((n for n in all_notes()
                     if args.note and (args.note in (n["slug"], n["file"], n["title"]))), None)
        if not note:
            hits = [n for n in all_notes() if args.note and args.note in n["title"]]
            note = hits[0] if hits else None
        if not note:
            raise SystemExit(f"找不到笔记：{args.note}")
        typ = args.type if args.type in TYPES else "待测"
        anchor = args.anchor or ("s" + str(note["todo_section"]) if note["todo_section"] else "")
        row = f"""          <tr data-status="{esc(typ)}" data-src="{esc(note['file'])}">
            <td class="num">00</td>
            <td><a href="{esc(note['page'])}">{esc(note['title'][:22])}</a><span class="sub">{esc(dia(note['date']))}</span></td>
            <td><span class="tag {TYPES[typ]}">{esc(typ)}</span></td>
            <td>{esc(args.text or '（待补）')}</td>
            <td>{esc(args.next or '')}</td>
            <td class="num"><a href="{esc(note['page'] + ('#' + anchor if anchor else ''))}">{'第 ' + str(note['todo_section']) + ' 节' if note['todo_section'] else '见正文'}</a></td>
          </tr>"""
        text = text[:m.start()] + m.group(1) + tbody.rstrip() + "\n" + row + "\n        " + m.group(3) + text[m.end():]
        log.append(f"+ 未完成项 [{typ}] {args.text}")
    if args.action == "done":
        target = pad(int(args.id)) if str(args.id).isdigit() else str(args.id)
        hit = None
        for r in rows:
            if re.search(r'<td class="num">' + re.escape(target) + "</td>", r):
                hit = r
                break
        if not hit:
            raise SystemExit(f"找不到 #{target}")
        new = hit
        if "is-done" not in new:
            head = new.split(">", 1)[0]
            if 'class="' in head:
                new = re.sub(r'^<tr([^>]*?)class="([^"]*)"', r'<tr\1class="\2 is-done"', new, count=1)
            else:
                new = re.sub(r"^<tr", '<tr class="is-done"', new, count=1)
        new = re.sub(r'data-status="[^"]*"', 'data-status="已完成"', new, count=1)
        new = re.sub(r'<span class="tag [a-z]+">[^<]*</span>', '<span class="tag done">已完成</span>', new, count=1)
        if " 完成</span>" not in new:
            cells = new.split("</td>")
            if len(cells) > 4:
                cells[3] += f' <span class="sub">{dia(today())} 完成</span>'
                new = "</td>".join(cells)
        text = text.replace(hit, new, 1)
        log.append(f"✔ 关掉 #{target}")
    text, total = renumber_open(text)
    text = refresh_counts(text)
    save_page(text, args.dry, log)
    if total:
        log.append(f"未完成清单共 {total} 行")


def cmd_publish(args, log):
    paths = ["content/_ai_notes", "ai-notes.html"]
    paths += [p.name for p in ROOT.glob("note-*.html")]
    msg = args.message or f"notes: 同步 AI 笔记（{today()}）"
    cmds = [
        ["git", "-C", str(ROOT), "add", "-A"] + paths,
        ["git", "-C", str(ROOT), "commit", "-m", msg],
    ]
    for c in cmds:
        r = subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace")
        log.append((r.stdout + r.stderr).strip().splitlines()[-1] if (r.stdout + r.stderr).strip() else "")
    env = {k: v for k, v in os.environ.items() if "PROXY" not in k.upper()}
    r = subprocess.run(["git", "-C", str(ROOT), "push", "origin", "HEAD:main"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=120)
    ok = r.returncode == 0
    tail = (r.stdout + r.stderr).strip().splitlines()
    log.append(("推送成功：" if ok else "推送失败：") + (tail[-1] if tail else ""))
    if not ok:
        log.append("本机到 github.com:443 常被代理挡；可用 API 重放，或稍后重试。")


def main():
    ap = argparse.ArgumentParser(description="genlab AI 笔记同步器")
    ap.add_argument("cmd", choices=["status", "list", "new", "drop", "ingest", "sync", "all", "todo", "tags", "tag", "publish"])
    ap.add_argument("action", nargs="?", default="list")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--note")
    ap.add_argument("--type", default="待测")
    ap.add_argument("--text")
    ap.add_argument("--next")
    ap.add_argument("--anchor")
    ap.add_argument("--id")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--message")
    ap.add_argument("--project")
    ap.add_argument("--title")
    ap.add_argument("--tags")
    ap.add_argument("--body")
    ap.add_argument("--date")
    ap.add_argument("--file")
    ap.add_argument("--path", action="append", help="drop 用：要收的 md 路径，可重复")
    ap.add_argument("--latest", type=int, nargs="?", const=1, default=0,
                    help="drop 用：取 Cherry 附件目录里最新的 N 份 md（默认 1），模型拿不到路径时兜底")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    log: list = []
    if args.cmd == "status":
        cmd_status(args, log)
        return
    if args.cmd == "list":
        cmd_list(args, log)
        return
    if args.cmd == "tags":
        cmd_tags(args, log)
        return
    if args.cmd == "tag":
        cmd_tag(args, log)
    elif args.cmd == "new":
        cmd_new(args, log)
    elif args.cmd == "drop":
        cmd_drop(args, log)
    elif args.cmd == "ingest":
        cmd_ingest(args, log)
    elif args.cmd == "sync":
        cmd_sync(args, log)
    elif args.cmd == "all":
        cmd_ingest(args, log)
        cmd_sync(args, log)
    elif args.cmd == "todo":
        cmd_todo(args, log)
    elif args.cmd == "publish":
        cmd_publish(args, log)
    if log:
        print("\n".join(x for x in log if x))


if __name__ == "__main__":
    main()
