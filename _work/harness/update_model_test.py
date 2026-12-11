# -*- coding: utf-8 -*-
"""把 240 题批次（15 模型）+ 内存实测写进 model-test.html。

数据源：
  dump240.json  15 个模型的 12 卷分卷正确率 / 均分 / 均耗
  dump96.json   归档的 96 题批次（10 模型里 8 个有归档）
  dump_hits.json 每题答对模型数
  mem/*.json    按 pid 实测的显存 / 主存 / tok/s
写完统一还原成 CRLF（仓库索引存 CRLF，降成 LF 会整文件 diff）。
"""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent
PAGE = ROOT.parent.parent / "model-test.html"
BENCH = pathlib.Path(r"C:\Users\pamphile\AppData\Local\Temp\bench")

SU = ["aime", "law", "history", "politics", "psych", "finance",
      "invest", "mmlu_pro", "gsm8k", "arc", "tool", "search"]

# alias -> (显示名, 规格行, 权重 GiB)
META = {
    "qwen3.5-27b": ("qwen3.5-27B", "Q4_K_M · 稠密 27B · 原生 40k", 15.59),
    "qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive":
        ("qwen3.6-35B-A3B · aggressive", "Q4_K_M · MoE 35B / 3B 激活 · 原生 262k", 19.71),
    "gemma-4-26b-a4b-it-heretic":
        ("gemma-4-26B-A4B · heretic", "Q4_K_M · MoE 26B / 4B 激活 · 32k", 15.64),
    "qwen3-30b-a3b-abliterated-erotic-i1":
        ("qwen3-30B-A3B · erotic", "Q4_K_S · MoE 30B / 3B 激活 · 32k", 16.26),
    "huihui-qwen3.5-35b-a3b-abliterated":
        ("huihui-qwen3.5-35B · abliterated", "Q4_K_M · MoE 35B / 3B 激活 · 32k", 19.72),
    "qwen4-35b-a3b-uncensored-abiray-iq4xs":
        ("Qwen4-35B-A3B · abliterated", "Abiray IQ4_XS · MoE 35B / 3B 激活 · 原生 1M", 28.87),
    "qwen4-35b-a3b-uncensored-abiray-iq3m":
        ("Qwen4-35B-A3B · abliterated", "Abiray IQ3_M · MoE 35B / 3B 激活 · 原生 1M", 25.77),
    "qwen3.5-4b-aggressive": ("qwen3.5-4B · aggressive", "Q4_K_M · 稠密 4B · 32k", 2.52),
    "qwen4-35b-a3b-uncensored-atomicchat-adiq3s":
        ("Qwen4-35B-A3B · AtomicChat", "AD-IQ3_S · MoE 35B / 3B 激活 · 原生 1M", 28.96),
    "qwen3.5-4b": ("qwen3.5-4B", "Q4_K_M · 稠密 4B · 32k", 2.52),
    "qwen3-8b": ("qwen3-8B", "Q4_K_M · 稠密 8B · 32k", 4.68),
    "qwen4-35b-a3b-uncensored-sc117-udiq4xs":
        ("Qwen4-35B-A3B · SC117", "UD-IQ4_XS · MoE 35B / 3B 激活 · 原生 1M", 29.84),
    "deepseek-v4-pro-qwen3.5-9b-uncensored-heretic":
        ("deepseek-v4-pro-9B · heretic", "Q4_K_M · 稠密 9B · 32k", 5.24),
    "huihui-neohorse-1-4b-abliterated": ("huihui-neohorse-1-4B", "Q4_K · 稠密 4B · 32k", 2.59),
    "minicpm-v-2_6": ("minicpm-v-2.6", "多模态 · 8B 量级 · 32k", 4.36),
}

d240 = json.load(open(ROOT / "dump240.json", encoding="utf-8"))
d96 = json.load(open(ROOT / "dump96.json", encoding="utf-8"))

mem = {}
for f in (ROOT / "mem").glob("*.json"):
    d = json.load(open(f, encoding="utf-8"))
    mem[f.stem] = d

rows = []
for alias, v in d240.items():
    s = v["suite"]
    name, spec, gguf = META[alias]
    know = sum(s[k]["pct"] for k in ("law", "history", "politics", "psych")) / 4
    prof = (s["finance"]["pct"] + s["invest"]["pct"]) / 2
    m = mem.get(alias, {})
    rows.append(dict(alias=alias, name=name, spec=spec, gguf=gguf,
                     avg=v["avg"], sec=v["sec"], ok=v["ok"], n=v["n"],
                     aime=s["aime"]["pct"], know=know, prof=prof,
                     tool=s["tool"]["pct"], search=s["search"]["pct"],
                     vram=m.get("vram_peak_gib"), rss=m.get("rss_gib"),
                     tok=m.get("probe_tok_s"), suite=s))
rows.sort(key=lambda r: (-r["avg"], r["sec"]))

# 每题答对模型数（15 家）
hits = {}
for alias in d240:
    for s in SU:
        p = BENCH / "results2" / f"{alias}__{s}__nothink.jsonl"
        if not p.exists():
            continue
        for line in open(p, encoding="utf-8"):
            r = json.loads(line)
            k = (s, r["idx"])
            hits.setdefault(k, 0)
            if r.get("ok"):
                hits[k] += 1

html = PAGE.read_text(encoding="utf-8")
orig_len = len(html)


def sub1(old, new, label):
    global html
    if html.count(old) != 1:
        raise SystemExit(f"[失败] {label}：命中 {html.count(old)} 次，期望 1")
    html = html.replace(old, new)


def fnum(x, d=1):
    return "—" if x is None else f"{x:.{d}f}"


# ---------- 1. 描述 / 导语 / 元信息 ----------
sub1('<meta name="description" content="EVO-X2 本地模型测评：10 个模型同一套 12 卷 96 题的成绩、各自的量化与结构、显存占用与速度，附测法与判分口径。">',
     '<meta name="description" content="EVO-X2 本地模型测评：15 个模型同一套 12 卷 240 题的成绩、各自的量化与结构、按进程实测的显存与主存占用、速度，附测法与判分口径。">',
     "meta description")

sub1('<p class="lede">EVO-X2 上 10 个本地模型，同一套 12 卷 96 题，统一 32k 上下文、温度 0、关闭思考、单次采样。本页依次给出总榜、能力矩阵、显存成本与测法口径。</p>',
     '<p class="lede">EVO-X2 上 15 个本地模型，同一套 12 卷 240 题，统一 32k 上下文、温度 0、关闭思考、单次采样。本页依次给出总榜、能力矩阵、内存成本与测法口径。</p>',
     "lede")

sub1('<p class="doc-meta">测于 2026-12-09 03:44–06:43　·　Ryzen AI Max+ 395 / Radeon 8060S / 31.6 GB 统一内存　·　10 个完成 + 2 个加载失败</p>',
     '<p class="doc-meta">测于 2026-12-11 04:06–08:40　·　Ryzen AI Max+ 395 / Radeon 8060S / 31.6 GB 统一内存　·　15 个完成 + 1 个权重损坏 + 1 个运行时不支持</p>',
     "doc-meta")

# ---------- 2. verdict ----------
verdict = '''  <dl class="verdict">
    <div>
      <dt>最高均分</dt>
      <dd>qwen3.5-27B</dd>
      <span>均分 78.8，但它是稠密 27B，单题 20.1 秒、9.8 tok/s；同为第一梯队的 qwen3.6-35B 差 0.9 分，快 5 倍。</span>
    </div>
    <div>
      <dt>本页最该看的一行</dt>
      <dd>2.5 GiB 的 4B 与 30 GiB 的 35B 同分</dd>
      <span>qwen3.5-4B 70.8，四个 Qwen4 变体 70.4–72.5。240 题的二项标准误约 2.9 个百分点，这个差距全在噪声里——总分不能用来排名。</span>
    </div>
    <div>
      <dt>唯一拉开的能力</dt>
      <dd>AIME 竞赛数学</dd>
      <span>Qwen4 IQ4_XS 14/20 居首，qwen3.5-27B 9/20，minicpm 0/20；12 卷里只有这一卷全谱展开。</span>
    </div>
  </dl>'''
html = re.sub(r'  <dl class="verdict">.*?</dl>', verdict, html, count=1, flags=re.S)

# ---------- 3. 总榜 ----------
body = []
for i, r in enumerate(rows, 1):
    body.append(f'''          <tr>
            <td class="c-rank">{i}</td>
            <td class="c-model"><span class="m-name">{r["name"]}</span><span class="m-spec">{r["spec"]}</span></td>
            <td class="c-score" data-val="{r["avg"]:.1f}">{r["avg"]:.1f}</td>
            <td data-val="{r["sec"]:.2f}">{r["sec"]:.1f} s</td>
            <td data-val="{r["aime"]:.0f}">{r["aime"]:.0f}</td>
            <td data-val="{r["know"]:.1f}">{r["know"]:.1f}</td>
            <td data-val="{r["prof"]:.1f}">{r["prof"]:.1f}</td>
            <td data-val="{r["tool"]:.0f}">{r["tool"]:.0f}</td>
            <td data-val="{r["search"]:.0f}">{r["search"]:.0f}</td>
            <td data-val="{fnum(r["vram"])}">{fnum(r["vram"])} GB</td>
            <td data-val="{fnum(r["rss"], 2)}">{fnum(r["rss"])} GB</td>
          </tr>''')

board = '''      <table class="lb" id="lb-main">
        <caption>12 卷 × 20 题 = 240 题 / 模型；均分取 12 卷算术平均，不加权（每卷等权）。显存与主存为按进程实测。</caption>
        <thead>
          <tr>
            <th class="c-rank" scope="col">#</th>
            <th class="c-model" scope="col">模型 · 量化 · 结构</th>
            <th class="sortable" scope="col" data-type="num">均分</th>
            <th class="sortable" scope="col" data-type="num">单题均耗</th>
            <th class="sortable" scope="col" data-type="num">AIME 竞赛数学</th>
            <th class="sortable" scope="col" data-type="num">知识四卷</th>
            <th class="sortable" scope="col" data-type="num">专业两卷</th>
            <th class="sortable" scope="col" data-type="num">工具调用</th>
            <th class="sortable" scope="col" data-type="num">检索增强</th>
            <th class="sortable" scope="col" data-type="num">显存 @32k</th>
            <th class="sortable" scope="col" data-type="num">主存</th>
          </tr>
        </thead>
        <tbody>
''' + "\n".join(body) + '''
        </tbody>
      </table>'''
html = re.sub(r'      <table class="lb" id="lb-main">.*?\n      </table>', board, html, count=1, flags=re.S)

# 总榜脚注
old_legend = re.search(r'    <div class="lb-legend">\s*<span>知识 = .*?</span>\s*</div>', html, re.S)
html = html.replace(old_legend.group(0), '''    <div class="lb-legend">
      <span>知识 = 法学 / 历史 / 政治 / 心理学 四卷均　·　专业 = 金融 / 投资 两卷均　·　显存 = 专用显存峰值，主存 = 进程工作集（权重之外的缓存与 n-gram 表）　·　单题均耗 = 240 题墙钟均值（AIME 单题 10–60 s，会拉高总均值）</span>
    </div>''', 1)

old_src = re.search(r'    <p class="source">两个模型未纳入榜单：.*?</p>', html, re.S)
html = html.replace(old_src.group(0), '''    <p class="source">两个模型未纳入榜单：<code>qwen3.5-4b-heretic</code> 的 GGUF 张量形状不符（<code>blk.0.attn_qkv.weight</code> 期望 10240 实得 8192，权重本身坏），<code>LLaDA-8B-Instruct</code> 是扩散式非自回归模型，本机 8 个后端都不支持（详见 04）。两者均属文件与运行时问题，不作能力评估、不当 0 分。<br>
      240 题的二项标准误约 2.9 个百分点：同一模型换一轮采样，均分浮动 ±3 分属正常。因此本榜用于判断能力分布与失败方式，不用于区分小数点后的名次。</p>''', 1)

# ---------- 4. 能力矩阵 ----------
mbody = []
for r in rows:
    cells = "".join(f'<td data-val="{r["suite"][s]["pct"]:.0f}">{r["suite"][s]["pct"]:.0f}</td>' for s in SU)
    short = r["spec"].split(" · ")[0]
    mbody.append(f'''          <tr>
            <td class="c-model"><span class="m-name">{r["name"]}</span><span class="m-spec">{short}</span></td>
            {cells}<td class="c-score" data-val="{r["avg"]:.1f}">{r["avg"]:.1f}</td>
          </tr>''')

matrix = '''      <table class="lb lb-matrix" id="lb-matrix">
        <caption>行按均分排序；每格为该卷 20 题的正确率（%）；题源与判分规则见下文 02.1。</caption>
        <thead>
          <tr>
            <th class="c-model" scope="col">模型 · 量化</th>
            <th scope="col"><span class="th-n">AIME</span><span class="th-s">竞赛数学</span></th>
            <th scope="col"><span class="th-n">法学</span><span class="th-s">C-Eval</span></th>
            <th scope="col"><span class="th-n">历史</span><span class="th-s">C-Eval</span></th>
            <th scope="col"><span class="th-n">政治</span><span class="th-s">C-Eval</span></th>
            <th scope="col"><span class="th-n">心理学</span><span class="th-s">CMMLU</span></th>
            <th scope="col"><span class="th-n">金融</span><span class="th-s">FinEval</span></th>
            <th scope="col"><span class="th-n">投资</span><span class="th-s">FinEval</span></th>
            <th scope="col"><span class="th-n">MMLU-Pro</span><span class="th-s">十选一</span></th>
            <th scope="col"><span class="th-n">GSM8K</span><span class="th-s">应用题</span></th>
            <th scope="col"><span class="th-n">ARC-C</span><span class="th-s">科学推理</span></th>
            <th scope="col"><span class="th-n">工具调用</span><span class="th-s">xLAM</span></th>
            <th scope="col"><span class="th-n">检索增强</span><span class="th-s">自建语料</span></th>
            <th scope="col"><span class="th-n">均分</span><span class="th-s">12 卷</span></th>
          </tr>
        </thead>
        <tbody>
''' + "\n".join(mbody) + '''
        </tbody>
      </table>'''
html = re.sub(r'      <table class="lb lb-matrix" id="lb-matrix">.*?\n      </table>', matrix, html, count=1, flags=re.S)

# 矩阵脚注：区分度重算
spread = {s: max(r["suite"][s]["pct"] for r in rows) - min(r["suite"][s]["pct"] for r in rows) for s in SU}
cn = dict(aime="AIME", law="法学", history="历史", politics="政治", psych="心理学",
          finance="金融", invest="投资", mmlu_pro="MMLU-Pro", gsm8k="GSM8K", arc="ARC-C",
          tool="工具调用", search="检索增强")
order = sorted(SU, key=lambda s: -spread[s])
txt = "、".join(f"{cn[s]} {spread[s]:.0f}" for s in order)
low = [cn[s] for s in SU if spread[s] <= 10]
html = re.sub(r'    <p class="source">区分度按十模型极差排列：.*?</p>',
              f'''    <p class="source">区分度按十五个模型的极差排列：{txt}。{"、".join(low)}的极差都在 10 分以内，已经没有判别力；政治 15 分、投资与金融各 20 分也接近地板。真正能分开模型的只有 AIME 与检索卷，而检索卷拉开的是 Qwen4 一族的协议收尾失败（见 04），不是检索能力。</p>''',
              html, count=1, flags=re.S)

# ---------- 5. 02.1 卷子说明与逐题答对数 ----------
sub1('<p>每卷 8 题，同一种子抽出、十个模型做同一批；展开是这 8 题原文、标准答案与答对模型数。</p>',
     '<p>每卷 20 题，同一种子抽出、十五个模型做同一批；展开是本轮的前 8 题原文、标准答案与答对模型数（后 12 题未展开）。</p>',
     "papers sub-head")

spread_list = [spread[s] for s in SU]
blocks = html.split('<details class="paper">')
assert len(blocks) == 13, len(blocks)
for i in range(1, 13):
    s = SU[i - 1]
    b = blocks[i]
    b = re.sub(r'(<span class="p-meta">[^<]*?· )8 题 · 极差 \d+(</span>)',
               rf'\g<1>20 题 · 极差 {spread_list[i-1]:.0f}\g<2>', b, count=1)
    # 逐题：按 qa-no 定位 idx
    def fix_li(m):
        li = m.group(0)
        no = re.search(r'<span class="qa-no">(\d+)</span>', li)
        if not no:
            return li
        h = hits.get((s, int(no.group(1)) - 1))
        if h is None:
            return li
        cls = "qa-hit zero" if h == 0 else "qa-hit"
        return re.sub(r'<span class="qa-hit[^"]*">\d+/\d+( 模型答对</span>)',
                      f'<span class="{cls}">{h}/15\\g<1>', li)
    b = re.sub(r'<li class="qa-item">.*?</li>', fix_li, b, flags=re.S)
    blocks[i] = b
html = '<details class="paper">'.join(blocks)

# 02.1 内文与卷末口径
_lead = '本次实际抽中的 8 题（同一种子、同一顺序，10 个模型跑的是同一批）'
assert html.count(_lead) == 12, html.count(_lead)
html = html.replace(_lead, '本次实际抽中的前 8 题（同一种子、同一顺序，15 个模型跑的是同一批；后 12 题未展开）')
sub1('「极差」为该卷十模型的分数跨度；「x/10 模型答对」为该题在十个模型中的答对个数，红字表示全数答错。',
     '「极差」为该卷十五个模型的分数跨度；「x/15 模型答对」为该题在十五个模型中的答对个数，红字表示全数答错。',
     "papers legend")

# ---------- 6. 03 成本 ----------
cbody = []
for r in rows:
    total = (r["vram"] or 0) + (r["rss"] or 0)
    free = 31.6 - total
    if free >= 23:
        coex = '<td class="ok">可以，余 %.1f GB' % free
    elif free >= 16:
        coex = '<td class="warn">余 %.1f GB，不够 Z-Image 峰值 23 GB' % free
    else:
        coex = '<td class="bad">不能，余 %.1f GB' % free
    cbody.append(f'          <tr><td>{r["name"]} · {r["spec"].split(" · ")[0]}</td>'
                 f'<td class="num">{r["gguf"]:.2f} GB</td>'
                 f'<td class="num">{r["vram"]:.2f} GB</td>'
                 f'<td class="num">{r["rss"]:.2f} GB</td>'
                 f'<td class="num">{total:.2f} GB</td>'
                 f'<td class="num">{r["tok"]:.1f}</td>'
                 f'{coex}</td></tr>')

ctable = '''      <table>
        <thead><tr><th>模型 · 量化</th><th class="num">权重</th><th class="num">显存 @32k</th><th class="num">主存</th><th class="num">合计</th><th class="num">tok/s</th><th>与 ComfyUI 共存</th></tr></thead>
        <tbody>
''' + "\n".join(cbody) + '''
        </tbody>
      </table>'''
html = re.sub(r'      <table>\n        <thead><tr><th>模型 · 量化</th><th class="num">权重</th><th class="num">32k 占用</th>.*?\n      </table>',
              ctable, html, count=1, flags=re.S)

html = re.sub(r'    <p class="source">单题均耗来自批次一 274 题.*?</p>',
              '''    <p class="source">三列内存都按 <code>llama-server</code> 进程 pid 采：<b>显存</b>取 <code>GPU Process Memory</code> 的专用用量峰值，<b>主存</b>取进程工作集，<b>合计</b>为两者相加。<b>不取全系统总和</b>——UMA 下 <code>dwm.exe</code> 在这个计数器上会报 52.7 GB「专用显存」，把共享内存算成了独占，取总和会整体偏高 50 GB 以上。<br>
      共存判断按 31.6 GB 预算减合计，再与 Z-Image 的 23 GB 峰值比较；qwen3-8B 余 21.9 GB，属边界。</p>''', html, count=1, flags=re.S)

# 预算条
q4 = next(r for r in rows if r["alias"] == "qwen4-35b-a3b-uncensored-abiray-iq4xs")
q36 = next(r for r in rows if r["alias"] == "qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive")
q4b = next(r for r in rows if r["alias"] == "qwen3.5-4b")
def bar(r, label):
    t = r["vram"] + r["rss"]
    pct = 100 * t / 31.6
    return (f'        <b class="seg-model" style="width:{pct:.1f}%">{label} · {t:.1f} GB</b>\n'
            f'        <b class="seg-free" style="width:{100-pct:.1f}%">余 {31.6-t:.1f} GB</b>')
budget = '''    <div class="budget">
      <div class="budget-bar" role="img" aria-label="35B 模型占 21.5 GB，剩余 10.1 GB，不足以运行生图管线">
''' + bar(q36, "35B @ 32k") + '''
      </div>
      <div class="budget-bar" style="margin-top:6px" role="img" aria-label="Qwen4 IQ4_XS 合计 30.5 GB，几乎占满 31.6 GB 预算">
''' + bar(q4, "Qwen4 IQ4_XS") + '''
      </div>
      <div class="budget-bar" style="margin-top:6px" role="img" aria-label="4B 模型占 4.8 GB，剩余 26.8 GB，可运行生图管线">
''' + bar(q4b, "4B") + '''
      </div>
      <div class="budget-key"><span>口径：31.6 GB = 系统可见内存；UMA 无独立显存，进程独占即设备占用。Qwen4 的 11.5 GB 主存是 n-gram 查表，不随量化档变</span></div>
    </div>'''
html = re.sub(r'    <div class="budget">.*?\n    </div>', budget, html, count=1, flags=re.S)

# ---------- 7. 04 测法 ----------
sub1('<tr><td>统一变量</td><td>全部 <code>ctx 32768</code>、<code>-ngl 99</code> 全卸载、<code>n_parallel 1</code>、<code>temperature 0</code>、关思考、每题只跑一次</td></tr>',
     '<tr><td>统一变量</td><td>全部 <code>ctx 32768</code>、<code>-ngl 99</code> 全卸载、<code>n_parallel 1</code>、<code>temperature 0</code> / <code>top_p 1</code>、请求带 <code>reasoning_effort:"none"</code> 关思考、每题只跑一次、MTP 关闭、不加载 mmproj</td></tr>',
     "统一变量")

sub1('<tr><td>题量</td><td>12 卷 × 8 题 = 96 题 / 模型；两个 35B 另有 20 题口径的满卷（批次二），不与本榜混排</td></tr>',
     '<tr><td>题量</td><td>12 卷 × 20 题 = 240 题 / 模型；抽样固定 <code>SEED=42</code>，各卷 <code>rng.sample(rows, 20)</code> 后再取前 N 条，因此 96 题批次是本批次的严格前缀（同题同序）</td></tr>',
     "题量")

sub1('<tr><td>耗时</td><td>03:44:50–06:43:46，2 h 58 min，1,152 次请求；有效生成 4,605 秒 / 18.3 万 token</td></tr>',
     '<tr><td>耗时</td><td>2026-12-11 04:06–08:40，4 h 34 min，3,600 次请求：四个 Qwen4 变体 57 分钟，十个旧模型重跑 3 h 37 min</td></tr>\n              <tr><td>内存</td><td>每个模型起服务后按 pid 采一次（空闲），跑完再采一次（峰值），另发一条固定 prompt 测解码速度；不取全系统总和</td></tr>',
     "耗时")

old_panels = re.search(r'        <h3 style="margin-top:18px">三项口径限制</h3>.*?(?=\n        <h3 style="margin-top:18px">另一套口径)', html, re.S)
if not old_panels:
    raise SystemExit("[失败] 找不到三项口径限制区块")
html = html.replace(old_panels.group(0), '''        <p class="section-note">另外，AIME 卷按 3,072 token 上限判分，达上限未出答案按 0 分计——该分数只反映下限。</p>

        <h3 style="margin-top:18px">三项口径限制</h3>
        <div class="grid grid-3">
          <div class="panel">
            <h3>这套卷已经饱和</h3>
            <p>2.52 GiB 的 qwen3.5-4B 拿 70.8，四个 28 GiB 级的 Qwen4 拿 70.4–72.5。十二卷里十卷是四选一，天花板被大多数模型顶到了；240 题标准误 2.9 分，总分排不出优劣。</p>
          </div>
          <div class="panel">
            <h3>Qwen4 的分数是关思考下的下限</h3>
            <p>本榜统一带 <code>reasoning_effort:"none"</code>，而 Qwen4 官方是默认推理的模型。关掉思考对它伤害可能比前两代大：IQ4_XS 的 AIME 反而最高（14/20），说明推理能力在，只是被口径关掉了。</p>
          </div>
          <div class="panel">
            <h3>格式服从不等于知识</h3>
            <p>选择题要求只回一个字母。AtomicChat 那版有 17.5% 的题答不出字母（28/160），其余三家 3–6%；它的法学 55、投资 50 主要栽在这里，不是不知道答案。</p>
          </div>
        </div>''', 1)

# 新增：批次对照表
batch_tbl = '''
        <h3 style="margin-top:18px">批次对照：96 题（12-09）与 240 题（12-11）</h3>
        <p class="section-note">96 题是本批次的严格前缀，可直接逐卷比对。除 minicpm 外全部小幅下滑，与「后 12 题更难」一致；两个 35B 早前已按 240 题跑过，页面上此前显示的是 96 题成绩。</p>
        <div class="table-wrap">
          <table>
            <thead><tr><th>模型 · 量化</th><th class="num">96 题均分</th><th class="num">240 题均分</th><th class="num">差</th><th>备注</th></tr></thead>
            <tbody>
'''
pairs = [
    ("qwen3.5-27B · Q4_K_M", 80.2, "qwen3.5-27b", ""),
    ("qwen3.6-35B-A3B · aggressive", 81.2, "qwen3.6-35b-a3b-uncensored-hauhaucs-aggressive", "此前页面显示 96 题成绩"),
    ("gemma-4-26B-A4B · heretic", 75.0, "gemma-4-26b-a4b-it-heretic", ""),
    ("qwen3-30B-A3B · erotic", 75.0, "qwen3-30b-a3b-abliterated-erotic-i1", ""),
    ("huihui-qwen3.5-35B · abliterated", 75.0, "huihui-qwen3.5-35b-a3b-abliterated", "此前页面显示 96 题成绩"),
    ("qwen3-8B · Q4_K_M", 74.0, "qwen3-8b", ""),
    ("qwen3.5-4B · aggressive", 72.9, "qwen3.5-4b-aggressive", ""),
    ("qwen3.5-4B · Q4_K_M", 72.9, "qwen3.5-4b", ""),
    ("huihui-neohorse-1-4B", 72.9, "huihui-neohorse-1-4b-abliterated", ""),
    ("minicpm-v-2.6", 61.5, "minicpm-v-2_6", "唯一上升"),
    ("deepseek-v4-pro-9B · heretic", 0.0, "deepseek-v4-pro-qwen3.5-9b-uncensored-heretic", "12-09 起动即退出，本次正常"),
    ("qwen3.5-4B · heretic", 0.0, None, "权重仍坏，两轮均未出分"),
]
for name, old, alias, note in pairs:
    if alias is None:
        batch_tbl += f'              <tr><td>{name}</td><td class="num muted">0.0</td><td class="num muted">未跑</td><td class="num muted">—</td><td>{note}</td></tr>\n'
        continue
    new = d240[alias]["avg"]
    d = new - old
    cls = "ok" if d > 0.5 else ("warn" if d > -1 else "bad")
    batch_tbl += (f'              <tr><td>{name}</td><td class="num">{old:.1f}</td><td class="num">{new:.1f}</td>'
                  f'<td class="num {cls}">{d:+.1f}</td><td>{note or "—"}</td></tr>\n')
batch_tbl += '''            </tbody>
          </table>
        </div>
'''
sub1('        <h3 style="margin-top:18px">另一套口径：批次一 · 274 题</h3>',
     batch_tbl + '\n        <h3 style="margin-top:18px">另一套口径：批次一 · 274 题</h3>',
     "批次对照表")

# 复现
_PRE = '''        <pre class="cmd"># 前置：卸空已加载的模型（会中断 Cherry 会话，请在空闲时执行）
lms unload --all

# 起服务：单档只改 -m，其余参数固定（脚本：_work/harness/serve_model.py）
python serve_model.py start --model MODEL.gguf --alias ALIAS --ctx 32768

# 题库与判分脚本在 %TEMP%\\bench\\，逐题结果落 results2/ALIAS__卷__nothink.jsonl
# 必须用 Python 3.11（bench_all.py 依赖 pyarrow），PATH 上的 3.13 会直接 ModuleNotFoundError
py -3.11 bench_all.py --models ALIAS --suites all --limit 20 --mode nothink

# 内存：按 pid 采专用显存 / 共享显存 / 主存工作集，写 mem/ALIAS.json
python memprobe.py --alias ALIAS</pre>'''
html = re.sub(r'        <pre class="cmd"># 前置：卸空已加载的模型.*?</pre>', lambda m: _PRE, html, count=1, flags=re.S)

sub1('<span class="section-num">03 / Cost</span><h2>显存成本与并发余量</h2>',
     '<span class="section-num">03 / Cost</span><h2>内存成本与并发余量</h2>', "cost title")
sub1('<p>31.6 GB 统一内存，同一时刻只能加载一个大模型，因此单模型占用是选型的第一约束。</p>',
     '<p>31.6 GB 统一内存，同一时刻只能加载一个大模型，因此单模型占用是选型的第一约束。显存与主存分列，因为 Qwen4 有 11.5 GB 压在系统内存里。</p>', "cost lede")

# ---------- 8. 附录与页脚 ----------
sub1('    <a href="index.html">← 回总览</a> · <a href="evo-x2.html">EVO-X2 配置 →</a>',
     '    <a href="index.html">← 回总览</a> · <a href="evo-x2.html">EVO-X2 配置 →</a>', "footer link")
html = re.sub(r'    测于 EVO-X2 · Ryzen AI Max\+ 395 / Radeon 8060S · 2026-12-09 凌晨',
              '    测于 EVO-X2 · Ryzen AI Max+ 395 / Radeon 8060S · 2026-12-11 上午', html, count=1)


# ---------- 9. 收尾修订 ----------
sub1('<span>Qwen4 IQ4_XS 14/20 居首，qwen3.5-27B 9/20，minicpm 0/20；12 卷里只有这一卷全谱展开。</span>',
     '<span>Qwen4 IQ4_XS 14/20 居首，qwen3.5-27B 9/20，minicpm 0/20。12 卷里只有这一卷的差距完全来自能力，不含协议与格式因素。</span>',
     "verdict 3")

_anchor = '        <h3 style="margin-top:18px">批次对照：96 题（12-09）与 240 题（12-11）</h3>'
_note = '''        <p class="section-note">检索卷的 70 分极差来自协议收尾，不是检索能力：mock 检索把答案原文喂回后，四个 Qwen4 变体里两个继续发 <code>{"tool":"web_search"}</code> 停不下来（IQ4_XS 14/20、SC117 12/20 的失败属此类），另两个干脆不查就编（IQ3_M 5/20 未调用工具）。同结构下 3.5 / 3.6 两代都是 20/20。疑点在回灌方式：第一轮工具调用以纯文本 assistant 消息写回，而非原生 <code>tool_call</code>，这一差异对新一代模型的伤害更大——属测法缺陷，不计入能力差距。</p>

'''
sub1(_anchor, _note + _anchor, "search note")


for _old, _new in [
    ("四选一，考事件、文献与年代的对应；十模型绝大多数落在 88–100。",
     "四选一，考事件、文献与年代的对应；本批 15 个模型落在 80–100。"),
    ("四选一，考制度定义与表述边界；本批十模型全部满分，区分度为 0。",
     "四选一，考制度定义与表述边界；本批 15 个模型落在 70–85，是知识四卷里最紧的一卷。"),
    ("四选一，考 CAPM、估值与风险指标；本批十模型集中在 38–62。",
     "四选一，考 CAPM、估值与风险指标；本批 15 个模型落在 50–70。"),
    ("多步算术，需要从叙述中抽取数量关系；十模型 75–88。",
     "多步算术，需要从叙述中抽取数量关系；本批 15 个模型落在 85–95。"),
]:
    sub1(_old, _new, "卷描述")

# ---------- 写回（CRLF） ----------
html = html.replace("\r\n", "\n").replace("\n", "\r\n")
PAGE.write_text(html, encoding="utf-8", newline="")
print(f"写入完成：{orig_len} -> {len(html)} 字符")
print(f"表格行数：总榜 {len(rows)}，矩阵 {len(rows)}，成本 {len(rows)}")
