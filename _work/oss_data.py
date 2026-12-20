# -*- coding: utf-8 -*-
"""开源项目试用：七条目的页面内容。跑 `python _work/oss_data.py` 生成 oss-<slug>.html。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

C = "（2026-12-12 16:10 UTC+8 查得）"

PROJECTS = []

# ---------------------------------------------------------------- 01 unslop
PROJECTS.append(dict(
    slug="unslop",
    name="unslop",
    kicker="Skill / de-slop a UI",
    title="unslop · 把 AI 味界面改回设计感 · 开源项目试用 · image-gen-lab",
    desc="unslop 试用记录：给 Claude Code / Codex 的改版技能，先挑出紫渐变、发光、emoji 标签这些 AI 味，再按设计师红线的顺序逐层改。本机已装进 skills 目录（17 文件 / 1.5 MB），结构完整；真实改版效果未测，记在待测清单。",
    badges='<span class="badge ok">已装</span> <span class="badge warn">改版效果未测</span>',
    lede="这不是模板库，也不是提示词合集，是一套<b>先诊断、再定方向、最后按层改</b>的流程。它先把你界面上的「AI 味」一条条指出来，"
         "再从产品本身推一个方向，然后像设计师做红线一样，按 间距 → 颜色 → 图标 → 文案 → 字体 → 排版 → 细节 → 视觉 → 动效 的顺序过一遍。"
         "改完还得满足一条硬要求：这个界面只像这个产品，不像任何一个模板。",
    chips=["skill · 不是程序不是 MCP", "17 个文件 / 1.5 MB", "CC-BY-4.0（要署名）",
           "29,308 stars", "建仓 43 天", "已装 · 未跑过真实改版"],
    marker="<b>这一页只到「装上」为止。</b>　2026-12-12 16:07（UTC+8）把 <code>skills/unslop</code> 拷进本机 skills 目录，"
           "17 个文件 1.5 MB，<code>SKILL.md</code> 的 front-matter 解析正常（name / description / license 三个字段都在）。"
           "<b>但它是个靠宿主 agent 执行的流程，本机还没有一次真实改版任务跑过它</b>——效果好坏这里不下判断，等 06 那几条跑完再回来改这段话。",
    spec=[
        ("分类", "skill · agent 技能（Claude Code 插件 / Codex skill / Antigravity 技能）。<b>不是程序，也不是 MCP</b>：它自己不联网、不调模型、没有工具循环，全靠宿主 agent 读了 <code>SKILL.md</code> 之后按流程动手改你的界面。"),
        ("形态", "一个目录装完：<code>SKILL.md</code>（流程与判据）+ <code>references/</code>（tokens / effects / signs / visuals / cjk / rtl / refs 七份参考 + 5 张示例图）+ <code>agents/openai.yaml</code>（宿主声明）。装法就是把目录拷进宿主的 skills 路径，没有任何构建步骤。"),
        ("一句话", "把「能跑但一看就是 AI 生成」的界面，按设计师做红线的顺序改回来，并且改完必须只像这个产品。"),
        ("核心功能", "先找 slop：紫渐变、发光、渐变文字、emoji 标签、<code>New ✨</code> 徽标、大写宽字距、脉冲动画、间距不齐；再从产品定一个方向；然后逐层改间距、颜色、图标、文案、字体、排版、细节、视觉、动效。能吃 Next.js / React / Vue / Svelte / Tailwind / 纯 HTML+CSS；手头只有一个链接时，也能先截线上站点再改。"),
        ("使用建议", "用在「功能齐了、但看着像模板」的界面上最值钱；第一轮先让它只诊断不改（把 slop 清单拿到手），再决定动哪几层。<b>别指望一轮改完</b>——它的流程本来就是逐层过，一轮解决一层，急着一把梭反而会丢掉「只像这个产品」那条底线。"),
        ("点评", "<b>（只有安装实测，没有改版实测，以下都是读文本得出的判断。）</b>值得记两点：①它把「AI 味」拆成了<b>可指认的形状</b>，而不是一句「不够好看」——判据写死在 <code>references/signs.md</code> 里，所以换个人跑，挑出来的东西应该差不多；②它明确写了「干净但谁都能用」是下一个模板，收尾必须落到这个产品独有的东西上，<b>这一条比任何 CSS 技巧都值钱</b>。<br>要留神的是许可：CC-BY-4.0 要求保留署名，<code>SKILL.md</code> 首段也写死了作者和链接，商用改版别把这段抹掉。"),
        ("版本号", "<b>无版本号可记。</b>仓库不发 Release，<code>.claude-plugin/plugin.json</code> 里也没有 <code>version</code> 字段，<code>SKILL.md</code> 的 front-matter 同样没有。所以只能记 commit 时点：最近推送 2026-12-11 13:43 UTC。"),
        ("语言与体量", "Markdown + 图片。<b>装好 17 个文件 / 1.5 MB</b>，其中 5 张 webp 示例图占约 1.4 MB，真正要读的文本只有 <code>SKILL.md</code> 与 7 份 reference。"),
        ("许可证", "CC-BY-4.0。可改、可商用，<b>但要署名</b>；作者是 Damir Sokolovsky（@heydamir），站内链接 <code>heydamir.design/unslop</code>。"),
        ("平台", "任意。纯文本技能，只要求宿主的 skills 目录可写。README 给了三条路径：Claude Code（插件市场）、Codex（<code>~/.agents/skills/</code>）、Google Antigravity（<code>~/.gemini/config/skills/</code>）。"),
        ("前置条件", "一个支持 skill 的宿主。要截线上站点或做 story 视频，另装 Playwright 与 Chromium——本机没装，这两条没跑。"),
        ("社区数据", "29,308 stars · 建仓 2026-10-29 · 最近推送 2026-12-11 " + C + "。43 天涨到 2.9 万星，是这个月 GitHub 上跑得最快的一类条目：<b>门槛为零的「改版方法论」比框架好传播</b>。"),
        ("测试时间", "2026-12-12 16:07（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 宿主 WorkBuddy（skills 目录 <code>~/.workbuddy/skills/</code>）· 未装 Playwright"),
        ("结论", '<span class="badge ok">已装 · 结构完整</span>　<span class="badge warn">改版效果未验</span>　—— 装和读都通了，差一次真实改版才能给判断。'),
    ],
    measure=(["本机安装实测（2026-12-12）", "数值", "怎么量的"], [
        ("装法", "复制 <code>skills/unslop</code> → <code>~/.workbuddy/skills/unslop</code>，rc=0", "README 的 Codex 路径，等价于「拷目录」这一步；没走 <code>claude plugin install</code>（本机没装 Claude Code）"),
        ("装后体积", "<b>1.5 MB</b> / 17 个文件", "递归 <code>du</code> 与 <code>find -type f | wc -l</code>"),
        ("文本部分", "<code>SKILL.md</code> + 7 份 reference + 1 个 <code>agents/openai.yaml</code>", "按目录清单数；Markdown 源码，无构建产物"),
        ("图片部分", "5 张 webp（示例图），约 1.4 MB", "占整个技能 93% 的体积，不读也不影响流程"),
        ("读取验证", "front-matter 三字段解析正常（name / description / license）", "读 <code>SKILL.md</code> 头 8 行"),
    ]),
    s1note="→ 体积与文件数是本机实测；改版能力、判据是否好用，<b>没有量过</b>，不当结论。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/heydamir">heydamir</a>（Damir Sokolovsky）　<span class="muted">个人开发者 / 设计师，X 上连载 Unslopping 系列</span>'),
        ("仓库", '<a href="https://github.com/heydamir/unslop">github.com/heydamir/unslop</a>'),
        ("发行方式", "不发 Release，走宿主生态：Claude Code 插件市场 <code>heydamir/unslop</code>、Codex <code>~/.agents/skills/</code>、Antigravity 技能目录"),
        ("在线示例", '<a href="https://heydamir.design/unslop">heydamir.design/unslop</a>　<span class="muted">作者自己的落地页，示例图与仓库 <code>references/refs/</code> 同一批</span>'),
        ("许可", "CC-BY-4.0（要求署名）"),
        ("建仓 / 最近推送", "2026-10-29 UTC　/　2026-12-11 13:43 UTC"),
        ("仓库结构", "<code>skills/unslop/</code> 是全部内容；<code>examples/</code> 放改版前后的对照；<code>test/</code> 是给维护者看的判据样例。<b>没有源码、没有构建脚本</b>——它卖的是流程，不是代码。"),
    ],
    s2note="单人账号、零代码仓库，靠一套判据跑起来。",
    features=[
        "<b>slop 诊断</b>　把「AI 味」拆成可指认的形状：紫渐变与发光、渐变文字、emoji 当标签、<code>New ✨</code> 这类徽标、大写宽字距的小标题、脉冲动画、卡片间距不齐。<span class=\"muted\">（判据取自 <code>references/signs.md</code>，未在真实界面上跑过）</span>",
        "<b>先定方向，再动手</b>　从产品本身（它卖什么、给谁看）推一句方向，避免改完变成另一个模板。",
        "<b>九层逐层改</b>　间距 → 颜色 → 图标 → 文案 → 字体 → 排版 → 细节 → 视觉 → 动效，一层一轮，每轮都能停下来看。",
        "<b>跨栈</b>　Next.js / React / Vue / Svelte / Tailwind / 纯 HTML+CSS 都吃；不要求特定框架。<span class=\"muted\">（作者自述）</span>",
        "<b>线上站点也能改</b>　只有一个链接时，先用 Playwright 截图再动手；<b>本机没装 Playwright，这条没验</b>。",
        "<b>中文与 RTL 单独照顾</b>　<code>references/cjk.md</code> 与 <code>rtl.md</code> 各一份——中文字重、行高、混排的坑单列，不是英文规则的附注。",
        "<b>收尾要「只像这个产品」</b>　最后一层是视觉：要么一张真图、要么一个真图表，把颜色和工艺集中在一处，其余保持安静。",
    ],
    s3note="→ 三条来自安装后读到的文本，两条标明「作者自述」，两条本机没条件验（Playwright / 生图）；均未在真实改版任务里跑过。",
    s3note2="按能力分组。作者自述打底，本机没条件验的标出来。",
    figs=[
        dict(src="assets/shots/unslop-flow.svg", alt="unslop 改版流程结构示意：左侧诊断列出的 slop 形状，中间九层顺序，右侧改版前后的同一张卡片", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：先挑 slop；中：九层顺序；右：同一张卡片改前 / 改后。示意按 <code>SKILL.md</code> 的流程画，<b>不代表真实改版效果</b>"),
    ],
    s4note="→ 本机没有可展示的真实改版前后对照：<b>它需要一次真实改版任务才有截图</b>。上图是按流程画的结构示意，按本栏目口径必须标明「示意」，不能当截图用。",
    s4note2="没有真实改版截图，只有按流程画的结构示意——这条如实标出来。",
    internals="""
    <p>整个技能是<b>一份流程 + 一组判据 + 一批参照</b>，没有可执行代码。理解它只要看四件事：谁在读、按什么顺序读、判据从哪来、什么时候该停。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>文件</th><th>体量</th><th>职责</th><th>从这里能看出</th></tr></thead>
        <tbody>
          <tr><td><code>SKILL.md</code></td><td>流程主文件</td><td>定义「好界面长什么样」五条、九层顺序、每层的动作与停止条件</td><td>它把「好看」翻译成了可执行顺序，这是能被 agent 跑起来的前提</td></tr>
          <tr><td><code>references/signs.md</code></td><td>判据</td><td>「AI 味」的清单：渐变、发光、emoji、宽字距、脉冲……</td><td>诊断靠这张表，不靠模型即兴发挥——换个 agent 跑，结论应该稳定</td></tr>
          <tr><td><code>references/tokens.md</code></td><td>规则</td><td>色阶、间距刻度、字号阶梯怎么定</td><td>九层里的「间距」「颜色」两层落到具体数值</td></tr>
          <tr><td><code>references/effects.md</code></td><td>规则</td><td>发光、模糊、阴影这些效果什么时候用、什么时候删</td><td>默认删，只在「一处亮」的时候留</td></tr>
          <tr><td><code>references/visuals.md</code></td><td>规则</td><td>「一处亮」怎么落地：真图、真图表、真材质</td><td>收尾那层的方法论，也是它和模板库最大的区别</td></tr>
          <tr><td><code>references/cjk.md</code> / <code>rtl.md</code></td><td>规则</td><td>中文与从右到左排版的单独约定</td><td>不是英文规则的附注，说明作者认真处理过非拉丁排版</td></tr>
          <tr><td><code>agents/openai.yaml</code></td><td>声明</td><td>宿主侧的能力声明</td><td>跨宿主兼容靠这一个文件，不用改流程</td></tr>
        </tbody>
      </table>
    </div>

    <div class="flow">宿主 agent 读 SKILL.md
        │
        ├─ 1 诊断 ──signs.md──▶ slop 清单（紫渐变 / 发光 / emoji 标签 / 间距不齐…）
        ├─ 2 定方向 ──产品本身──▶ 一句「这屏要让人记住什么」
        ├─ 3 九层改 ──tokens / effects / visuals──▶ 间距 → 颜色 → 图标 → 文案 → 字体 → 排版 → 细节 → 视觉 → 动效
        └─ 4 收尾校验 ──▶ 是否只剩「只像这个产品」的一处亮点，其余是否安静</div>

    <div class="caliber">
      <div>
        <h4>取舍 1 · 卖流程，不卖组件</h4>
        <p>不提供现成组件、不生成 CSS 框架，只给顺序与判据。<b>好处是不绑技术栈、不制造新依赖</b>；代价是效果完全取决于宿主 agent 的执行力和你的项目上下文——同一个技能在两个项目里跑，产出可能差很远。</p>
      </div>
      <div>
        <h4>取舍 2 · 判据写死，允许被质疑</h4>
        <p>「emoji 当标签就是 slop」这种硬判据，好处是稳定、可复现；代价是会误伤——有些产品本身就该活泼。所以它把「诊断」和「改」分成两步，先给你看清单再动手，<b>这一步是它可以被反驳的地方，也是设计得最合理的地方</b>。</p>
      </div>
      <div>
        <h4>取舍 3 · 靠宿主，不自己截图</h4>
        <p>线上站点那条路要 Playwright，本机没装。<b>它没有把截图能力打进技能里</b>，等于把「能不能改别人的站」这个能力外包给了环境——这是本机没验到那条的原因。</p>
      </div>
    </div>

    <div class="pit">
      <h3>三条别当结论</h3>
      <p>① <b>改版效果完全没验</b>：本页所有关于「能改好」的描述都来自 <code>SKILL.md</code> 的自述，没有一次真实改版的前后对照；
      ② <b>与宿主冲突未查</b>：本机 skills 目录里已有别的技能，同时在线时是否抢同一类任务（比如都声称能改 UI），没试；
      ③ <b>中文排版那条没跑</b>：<code>cjk.md</code> 里的中文字重 / 行高约定，需要拿一个真中文界面跑一轮才算数。</p>
    </div>
""",
    s5note2="没有代码，只有文本。按文件读，读不出的写待核。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("真实改版一轮", "拿本站某一页（例如 <code>model-test.html</code>）复制一份，只让它诊断，再按九层改一遍", "产出 slop 清单 ≥ 5 条且我能认；改完首屏可读性不下降", '<span class="null">—</span>'),
        ("线上站点路径", "装 Playwright + Chromium，给它一个外部链接", "能截到首屏并指出 3 条以上 slop", '<span class="null">—</span>'),
        ("中文排版", "选一个中文长文页跑 <code>cjk.md</code> 那套规则", "字重 / 行高 / 混排三项有具体改动，不是空话", '<span class="null">—</span>'),
        ("与其它 skill 共存", "同一宿主里同时装载两个都能改 UI 的技能", "任务不会互相抢；或能说清谁先谁后", '<span class="null">—</span>'),
        ("许可核对", "把改版产物对外发布一次", "署名保留在可见位置", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。判据写在跑之前，避免事后找理由。",
    s6extra='\n    <p class="source">→ 这五条跑完，01 表的「结论」与页首的 marker 一起改；在此之前，这一页只能证明「装得上、读得通」。</p>',
    footnote="2026-12-12 装进本机 skills 目录，改版效果待测",
    ver="（无版本号，记 commit）",
))

# ---------------------------------------------------------------- 02 rea
PROJECTS.append(dict(
    slug="rea",
    name="rea",
    kicker="CLI + MCP / reverse engineer anything",
    title="rea（rea-agents 7.1.0）· 让 agent 把应用拆开看 · 开源项目试用 · image-gen-lab",
    desc="rea 试用记录：把「一个应用怎么实现」变成 agent 能调的 230 个命令行子命令与 MCP 工具，从界面表现一路追到二进制。本机 npm 全局装 7.1.0（157 MB），版本与能力表跑通；2026-12-20 对本地 ofm-gateway 目录（59 文件 / 52 个 JS）补跑真实分析：摘要 13.9 s、Evidence 包 95.2 MB、640 条 findings、27,405 条 semantic unknowns。",
    badges='<span class="badge ok">已装 · 引擎可用</span> <span class="badge ok">真实分析已跑（JS 目录）</span> <span class="badge warn">未碰 Ghidra / 原生二进制</span>',
    lede="截图的时代过去了：现在可以让 agent 去查一个应用<b>怎么实现</b>——从界面表现、页面 bundle、JavaScript / Electron 源码，一路追到 native 二进制与反汇编，"
         "人只负责提问。它把同一套引擎拆成三种入口：命令行、MCP、agent 技能，<code>rea --help</code> 在本机列出 <b>230 个子命令</b>。"
         "12-20 拿一个本地 Node 目录真跑了一次 <code>rea analyze</code>：13.9 s 出摘要、证据包 95.2 MB、parse 失败 0。",
    chips=["CLI + MCP + agent skill", "npm 包 7.1.0", "全局占 157 MB", "230 个子命令",
           "MIT · 496,904 stars", "JS 目录分析 13.9 s · 95.2 MB 证据包"],
    marker="<b>2026-12-20 补测：拿真实目录跑了一次分析，出数了。</b>　"
           "对 <code>_trials/ofm-gateway</code>（一个本地 Node 应用，59 个文件）跑 <code>rea analyze --artifact-format directory --detail summary</code>："
           "52 个 JS/JSON 产物解析、<b>parse 失败 0</b>、走过 <b>64,458 个 AST 节点</b>、报出 <b>640 条 findings</b>；"
           "目测 184 条记录 <code>examined = total = 184</code>。耗时 <b>13.9 s</b> 出摘要；加 <code>--evidence_output</code> 留证据包时 <b>29.8 s</b>、bundle <b>95,206,799 B（95.2 MB）</b>。"
           "同时暴露了它的边界：12 族静态关系<b>全部标 partial</b>，<code>semantic_unknowns</code> <b>27,405</b> 条、<code>limitation_count</code> 17 条——"
           "<b>它给的是带 unknowns 的静态证据，不是「看懂了」的保证</b>。（12-12 首测：装完 + <code>rea capabilities</code> 自检。）",
    spec=[
        ("分类", "CLI + MCP server + agent 技能，三者同一套引擎。<b>不是纯 skill</b>：它自己能起进程、读文件、开 Ghidra 会话；也不是纯 GUI，命令行才是它的主入口。"),
        ("形态", "npm 包 <code>rea-agents</code>（版本 7.1.0，unpacked 208 MB）。装完全局目录 157 MB，带 <code>native/</code>（含 Windows x64 原生插件）、<code>bridge/</code>、<code>dist/</code> 与一份 <code>mcp.json</code>。"),
        ("一句话", "把「这个应用是怎么做出来的」变成 agent 能调的工具集：给结论，也给结论背后的证据与限制。"),
        ("核心功能", "230 个子命令分几族：<code>analyze*</code>（整体分析 / JS 应用静态重建 / 网页 bundle）、<code>capture-*</code>（浏览器 / Electron / 原生窗口 / 进程 / adb / 桌面应用的场景捕获）、<code>compare-*</code>（两个 Evidence 包、两个应用版本、导出形状）、<code>audit-release-exposure</code>（发布产物泄了什么）、<code>build-reconstruction-obligation-ledger</code>（重建义务台账）、<code>annotate-native-function</code>（Ghidra 函数标注）。"),
        ("使用建议", "先跑 <code>rea capabilities</code> 看本机哪几家 provider 可用、各带什么副作用——这份表会直接告诉你「这台机器能做到哪一步」。真实分析从 <code>rea analyze</code> 起手，别一上来就 compare：没有基线，比较没有意义。"),
        ("点评", "<b>（装与自检实测；12-20 对一个 59 文件的 JS 目录跑了真实分析，出数了。）</b>结构上最值得记的是<b>证据制</b>：每条结论都带 <code>evidence</code>、置信度、覆盖率与限制，大的结果先给摘要再分页；<code>compare</code> 只按记录身份比，不做语义猜测。这套设计让「agent 说它看懂了」变成可复核的东西，<b>比多几个反编译功能重要</b>。<br>真跑一次之后更明显：它把 <code>unknown</code> 当一等公民吐出来——27,405 条 semantic unknowns、17 条 limitation、12 族关系全标 partial，<b>宁可说不知道也不编</b>。代价也清楚：230 个子命令是一张很大的表面，<b>没有引导就会淹死人</b>；首跑 13.9 s 不慢，但证据包 95.2 MB 对 59 个文件来说不小，要留磁盘。"),
        ("版本号", "<b>rea-agents 7.1.0</b>（npm 最新版，2026-12-09 的 <code>rea-agents-7.1.0</code> Release）；本机装的就是这一版。"),
        ("语言与体量", "TypeScript 主体 + 原生插件。仓库 312 MB；npm 包 unpacked 208 MB，<b>装完全局 157 MB</b>；<code>rea --help</code> 230 个子命令。"),
        ("许可证", "MIT（仓库与 npm 包一致）。"),
        ("平台", "Windows / macOS / Linux（原生插件分平台；本机为 Windows x64）。Ghidra 可选，装上后 Deep 类命令才用得上。"),
        ("前置条件", "Node.js（本机 22.23.4）；要 Ghidra 相关命令需另装 Ghidra；浏览器 / Electron 场景捕获要 Playwright 一类运行时，本机未装。"),
        ("社区数据", "496,904 stars · 51,000+ forks · 建仓 2026-04-14 · 最近推送 2026-12-12 08:01 UTC " + C + "。这个量级已经是「反向工程类工具的默认答案」，命令数也从早期几十个涨到 230。"),
        ("测试时间", "2026-12-12 16:13–16:18；真实分析补测 2026-12-20 10:36–10:40（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · Node 22.23.4 · npm 全局安装 · 未装 Ghidra / Playwright；分析对象 <code>_trials/ofm-gateway</code>（59 文件，本地 Node 应用）"),
        ("结论", '<span class="badge ok">已装 · 自检通过 · JS 目录真实分析跑通</span>　<span class="badge warn">Ghidra / 原生二进制 / 浏览器捕获未验</span>　—— 解析 52 个 JS 产物、0 失败、640 findings；但 27,405 条 unknowns 说明结论要带着限制读。'),
    ],
    measure=(["本机安装实测（2026-12-12；分析补测 2026-12-20）", "数值", "怎么量的"], [
        ("安装", "<code>npm i -g rea-agents@7.1.0</code>，rc=0", "npm 全局装；npm 报 unpacked 208,246,571 B"),
        ("装后体积", "<b>157 MB</b>", "<code>du -sh $(npm root -g)/rea-agents</code>"),
        ("版本", "<code>rea --version</code> → <b>7.1.0</b>", "两个入口 <code>rea</code> / <code>rea-agents</code> 都指向 <code>scripts/rea.mjs</code>"),
        ("命令表", "<b>230 个子命令</b>", "<code>rea --help | grep -c</code>"),
        ("能力自检", "返回 provider 表（含 native-ui，附副作用与限制）", "<code>rea capabilities</code>；同时输出 evidence 容量上限 1,054,551,738 B"),
        ("真实分析（12-20）", '<span class="ok">通（JS 目录）</span>：59 文件 / <b>52 个 JS 解析</b> / parse 失败 <b>0</b> / AST 节点 <b>64,458</b> / findings <b>640</b>；12 族关系全 <code>partial</code>；<code>semantic_unknowns</code> <b>27,405</b>；限制 <b>17</b> 条',
         "<code>rea analyze _trials/ofm-gateway --artifact-format directory --detail summary</code>；读 TOON 摘要里的 statistics 与 coverage"),
        ("分析耗时与证据包（12-20）", "摘要 <b>13.9 s</b>（不带落盘）；带 <code>--evidence_output</code> <b>29.8 s</b>，bundle <b>95,206,799 B（95.2 MB）</b>",
         "墙钟计时两次；<code>evidence_bundle.bytes</code> 原文；覆盖 184 / 184 条记录"),
    ]),
    s1note="→ 体积、版本、命令数、能力表、一次 JS 目录分析都是本机跑出来的；<b>原生二进制 / Ghidra / 浏览器捕获一个都没跑</b>，这一页不代表它对 exe 的深度能力。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/morluto">morluto</a>　<span class="muted">组织化维护，有 Discord（discord.gg/reatools）与官网 rea.tools</span>'),
        ("仓库", '<a href="https://github.com/morluto/rea">github.com/morluto/rea</a>'),
        ("发行版", '<a href="https://github.com/morluto/rea/releases/tag/rea-agents-7.1.0">releases/tag/rea-agents-7.1.0</a>　<span class="muted">以 npm 包为主，没有桌面安装包</span>'),
        ("包管理", "<code>npm i -g rea-agents</code>；<code>npx rea-agents setup</code> 完成 agent 注册"),
        ("文档", "仓库 <code>docs/</code> 有安装、能力、各引擎说明；32 种语言的 README；官网 rea.tools/get-started 有逐步引导"),
        ("许可", "MIT"),
        ("建仓 / 最近推送", "2026-04-14 UTC　/　2026-12-12 08:01 UTC（今天）"),
        ("仓库结构", "<code>native/</code> 原生插件 · <code>bridge/</code> 与宿主通信 · <code>dist/</code> 编译产物 · <code>mcp.json</code> MCP 清单 · <code>docs/</code> 文档 · <code>skills/</code> 给 agent 的技能包。"),
    ],
    s2note="组织化项目：官网、Discord、32 种语言的 README，都是「要当基础设施」的信号。",
    features=[
        "<b>整体分析</b>　<code>rea analyze</code> 给一个应用的总览：入口、框架、可执行文件、可读的证据。<span class=\"muted\">（12-20 在 59 文件 JS 目录上跑过：13.9 s / 640 findings）</span>",
        "<b>JavaScript / Electron 静态重建</b>　<code>analyze-javascript-application</code> 不运行就把应用结构还原成图；<code>analyze-web-bundle</code> 抓页面 bundle 再静态分析。",
        "<b>场景捕获</b>　浏览器（Playwright）、Electron、原生窗口（UI Automation）、进程、adb 设备、桌面应用——按场景抓成带摘要的 PNG 与 Evidence。本机 <code>native-ui</code> provider 报告可用。",
        "<b>证据比较</b>　<code>compare</code> / <code>compare-application-versions</code> / <code>compare-artifacts</code>：只按记录身份比对，输出差异与两侧清单，不猜语义。",
        "<b>发布面审计</b>　<code>audit-release-exposure</code> 读一个已发布产物，告诉你静态分析能从中还原出什么（含 <code>.pdb</code> / <code>.map</code> 这类调试伴生文件）。",
        "<b>重建义务台账</b>　<code>build-reconstruction-obligation-ledger</code> 生成可追溯的义务清单页——把「照着做一个」拆成可勾选的条目。",
        "<b>MCP + CLI 双入口</b>　每个命令同时是 MCP 工具，agent 不必学两套；<code>mcp.json</code> 直接给宿主注册。",
    ],
    s3note="→ 命令名与一句话职责取自 <code>rea --help</code> 的实际输出；12-20 只跑过 <code>analyze</code> 的 JS 目录分支，其余能力未验。",
    s3note2="按能力分组，命令名来自本机 <code>--help</code> 实测输出，能力描述取自帮助文本。",
    figs=[
        dict(src="assets/shots/rea-cli.svg", alt="rea 结构示意：左侧 agent/终端提问，中间 230 个子命令按四族分组，右侧 Evidence 包（结论 + 置信度 + 限制）", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：agent 或终端提问；中：<code>analyze*</code> / <code>capture-*</code> / <code>compare-*</code> / 审计四族命令；右：每条结论都回一条 Evidence"),
    ],
    s4note="→ 12-20 跑出的 Evidence 包是 95.2 MB 的 JSON（不入页）；<code>rea analyze</code> 只产文本证据不产图，<b>本页不放作者演示图冒充实测</b>。",
    s4note2="没有截图；真实分析产出的是证据包，只有结构示意。",
    internals="""
    <p>它的核心不是「反编译」，是<b>把分析过程变成可复核的记录</b>。三个入口（CLI / MCP / skill）共用同一套 provider 与同一套 Evidence 结构，
    所以 agent 调出来的结论，你在终端里能复现一遍。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>模块</th><th>体量</th><th>职责</th><th>从这里能看出</th></tr></thead>
        <tbody>
          <tr><td><code>scripts/rea.mjs</code></td><td>入口</td><td>解析子命令并分发；<code>rea</code> 与 <code>rea-agents</code> 同一份</td><td>230 个子命令是同一张表注册出来的，不是 230 个脚本</td></tr>
          <tr><td><code>native/</code></td><td>原生插件</td><td>Windows x64 的 UI Automation + WIC 观察能力</td><td>能力表里 native-ui 那条的限制就写在它身上：没插件就只有一半</td></tr>
          <tr><td><code>bridge/</code></td><td>通信层</td><td>与宿主 agent / Ghidra 会话之间传消息</td><td>「一次性命令不留会话证据」这个行为由它决定</td></tr>
          <tr><td><code>dist/</code></td><td>编译产物</td><td>引擎本体（分析、捕获、比较）</td><td>npm 包的 208 MB 主要在这</td></tr>
          <tr><td><code>mcp.json</code></td><td>清单</td><td>把命令注册成 MCP 工具</td><td>MCP 入口不是另写的服务，是同一份命令表的另一种暴露</td></tr>
        </tbody>
      </table>
    </div>

    <div class="flow">人 / agent 提问
        │
        ▼
rea &lt;command&gt;  ──分发──▶ provider（native-ui / 浏览器 / Electron / adb …）
        │                        │
        │                        ▼
        │                   采集：截图 / 结构 / 反汇编 / 文件清单
        ▼                        │
Evidence 包 ◀──────────────────┘   （结论 + confidence + coverage + limitations）
        │
        ├─ 直接读（小结果）
        └─ core_evidence_browse 分页（大结果，先摘要）</div>

    <div class="caliber">
      <div>
        <h4>取舍 1 · 证据优先，答案第二</h4>
        <p>每条结论都要能追到记录，代价是输出变长、要分页。<b>换来的是「agent 说它看懂了」可以被复核</b>——这在反向工程里是刚需，因为错的结论比没有结论更贵。</p>
      </div>
      <div>
        <h4>取舍 2 · 一张命令表，三种暴露</h4>
        <p>CLI、MCP、skill 共用注册表，好处是行为一致、文档只写一遍；代价是<b>命令表面膨胀得很快</b>（230 个），新用户不看 <code>capabilities</code> 根本不知道从哪进。</p>
      </div>
      <div>
        <h4>取舍 3 · 依赖外部引擎</h4>
        <p>Ghidra 是可选依赖，装了才做 Deep 类分析。<b>意味着「装完就能用」和「装完什么都能分析」是两件事</b>——本机就停在前者。</p>
      </div>
    </div>

    <div class="pit">
      <h3>三条别当结论</h3>
      <p>① <b>只在 JS 目录上跑过</b>：59 文件、52 个 JS 的静态重建，没碰原生二进制、没开 Ghidra、没跑浏览器捕获；27,405 条 unknowns 说明这份摘要只能当线索；
      ② <b>「准确率」没有人工复核</b>：本机只记了它报出多少（640 findings、0 parse 失败、64,458 节点），没有逐条去核对对不对；
      ③ <b>证据包很重</b>：59 个文件产出 95.2 MB，230 个子命令在多项目上要算磁盘账。</p>
    </div>

    <pre class="cmd"># 12-20 本机真实分析（原文节选）
&gt; rea analyze _trials/ofm-gateway --artifact-format directory --detail summary
statistics: relevant_files 59 · parsed_javascript_files 52 · parse_failures 0
            visited_ast_nodes 64458 · findings 640 · text_bytes_read 754196
coverage:   application partial · semantic unknown
families[12]: 全部 partial（data-flow 32,403 / call-flow 3,482 / request 60 …）
semantic_unknowns: 27405 · limitation_count: 17
evidence_bundle: 95,206,799 B · 摘要 13.9 s，带 --evidence_output 29.8 s</pre>
""",
    s5note2="按仓库目录拆，读不出的写待核。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("分析一个真实 JS 应用目录", "对一个本地应用目录跑 <code>rea analyze --artifact-format directory</code>", "能列出入口与可读结构，产出摘要与证据包", '<span class="ok">通（12-20）· 59 文件 / 13.9 s / 640 findings / 95.2 MB 包</span>'),
        ("分析一个原生 exe", "对一个本机 <code>.exe</code> / <code>.dll</code> 跑 <code>rea analyze</code>", "能列出函数与导入表，结论能手工核对 1 条以上", '<span class="null">—</span>'),
        ("原生窗口捕获", "跑 <code>capture-native-ui-scenario</code> 抓一次记事本窗口", "拿到 PNG + Evidence，插件加载成功", '<span class="null">—</span>'),
        ("网页 bundle 分析", "对本站某个线上页跑 <code>analyze-web-bundle</code>", "能输出 bundle 结构且不执行页面脚本", '<span class="null">—</span>'),
        ("证据比较", "同一程序改动一处后跑 <code>compare-application-versions</code>", "差异定位到具体记录，不出语义猜测", '<span class="null">—</span>'),
        ("agent 注册", "<code>npx rea-agents setup</code> 注册到宿主", "宿主能直接调 MCP 工具", '<span class="null">—</span>'),
        ("Ghidra 联动", "装 Ghidra 后跑 <code>annotate-native-function</code>", "标注能落盘或在同一 MCP 会话内可见", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。12-20 把第一条从「未跑」改成「通」，但只限 JS 目录。",
    s6extra='\n    <p class="source">→ 12-20 真实分析跑通了一格：它确实能对 JS 应用吐出一份带证据与限制的结构摘要。'
            '剩下的格子都在「原生」那一侧——<b>没有 Ghidra、没有 Playwright，这一页不代表它对 exe 的本事</b>。</p>',
    footnote="2026-12-12 npm 全局装 7.1.0 自检通过；12-20 JS 目录分析 13.9 s / 640 findings / 95.2 MB 证据包",
    ver="7.1.0",
))

# ---------------------------------------------------------------- 03 ofm
PROJECTS.append(dict(
    slug="ofm-gateway",
    name="Our Free Model 独立网关",
    kicker="Program / local OpenAI-compatible gateway",
    title="Our Free Model 独立网关 · 免费模型接进 Cherry · 开源项目试用 · image-gen-lab",
    desc="Our Free Model 独立网关试用记录：把 dsh-our-free-model 的免费通道摘成独立 Node 进程，在本机 127.0.0.1:18899 提供 OpenAI / Anthropic 兼容接口。实测：拉依赖 47 文件 680 KB，启动列出 26 个模型，auto 路由真返回内容（285 tokens），可直接填进 Cherry Studio 自定义供应商。",
    badges='<span class="badge ok">已装 · 实测通</span> <span class="badge warn">Cherry 里未点验</span>',
    lede="它自己<b>不产生任何模型能力</b>，只做一件事：把 <code>dsh-our-free-model</code> 插件里的免费通道，从一个宿主里摘出来，架成本机的一个标准 HTTP 端口。"
         "跑起来监听 <code>127.0.0.1:18899</code>，对外给 OpenAI 与 Anthropic 两套协议——所以任何能填 <code>base_url</code> + <code>api_key</code> 的程序都能用，"
         "<b>Cherry Studio、OpenAI SDK、Claude Code、AstrBot、curl 一视同仁</b>，不用装 dsh，也不用开 GUI。",
    chips=["程序 · 本地网关", "Node ≥ 22.19", "127.0.0.1:18899", "26 个模型 · auto 路由",
           "MIT · 上游 2.1.0", "实测返回内容 · Cherry 未点验"],
    marker="<b>这一条是真跑起来的。</b>　2026-12-12 16:10–16:16（UTC+8）：<code>node scripts/setup.mjs</code> 从 npmmirror 拉下 <code>dsh-our-free-model@2.1.0</code>，"
           "裁剪到 <b>47 个文件 / 680 KB</b>；<code>node server.mjs</code> 起在 18899，列出 <b>26 个模型</b>；<code>/v1/chat/completions</code> 用 <code>model:auto</code> 问了一句，"
           "<b>真回了「网关通了」</b>，usage 记 17 进 / 268 出（其中 255 是 reasoning）。<b>Cherry 界面里那一下没点</b>——手填配置的步骤写在 03，点完才算闭环。",
    spec=[
        ("分类", "程序 · 本地模型网关。上游是 DeepSeek Harness 的一个 provider 插件，这一层把它摘出来做成独立进程；<b>不产生模型能力，只做转发与路由</b>。"),
        ("形态", "一个 Node 进程：<code>node server.mjs</code>，监听 <code>127.0.0.1:18899</code>。首次要跑 <code>scripts/setup.mjs</code> 把上游插件下载并裁剪进 <code>vendor/</code>（47 文件 / 680 KB），之后启动不再联网拉包。"),
        ("一句话", "一个地址、一把本机生成的 Key，把「免账号的免费模型通道」变成任何客户端都能填的 OpenAI 兼容端点。"),
        ("核心功能", "四个线协议：<code>GET /v1/models</code>、<code>POST /v1/chat/completions</code>、<code>POST /v1/responses</code>、<code>POST /v1/messages</code>（含 <code>count_tokens</code>）；模型名写 <code>auto</code> 由网关自己挑（带图 → 视觉模型，超长输入 → 大窗口模型，被限流就换下一个），也可以写 <code>text</code> / <code>vision</code> 强制；失败按 <code>routing.prefer</code> 的顺序自动降级；局域网中继默认关闭。"),
        ("使用建议", "只想在 Cherry 里用免费模型：<b>设置 → 模型服务 → OpenAI → 新建</b>，API 地址填 <code>http://127.0.0.1:18899/v1</code>，密钥填启动时打印的 <code>ofm-…</code>，模型名填 <code>auto</code>（或 <code>text</code> / <code>vision</code>），再逐个加你想要的真实模型 ID。它必须跟网关同机同网段，<b>别把 18899 暴露出去</b>。"),
        ("点评", "<b>（装、起、调都实测过。）</b>工程上做对的一件事是<b>把「模型能力」与「模型接入」分开</b>：这东西不假装自己是模型服务商，README 第一屏就写「上游随时会变、不保证稳定、不要公开部署」——<b>这种自我限定的说明，比任何功能列表都值得信</b>。<br>实测体感：<code>setup</code> 走的是 npmmirror，几秒就下来 680 KB，比拉 GitHub 大包靠谱得多；启动即打印 Base URL / Key / 26 个模型的上下文长度，抄进 Cherry 不用猜。要留神两处：① 密钥是<b>每次首启随机生成</b>、存在 <code>data/settings.json</code>，删了 data 目录就换一把；② <code>auto</code> 返回的内容里 reasoning token 占大头（255/268），<b>对只看答案的场景没影响，但对按 token 计费的本地统计有意义</b>。"),
        ("版本号", "仓库 <b>v0.1.0</b>（package.json 0.1.0，只发过一次提交，2026-10-26）；运行时拉的上游插件是 <b>dsh-our-free-model 2.1.0</b>。启动横幅打的就是 <code>Our Free Model 独立网关 v2.1.0</code>——<b>显示的是上游版本，不是这一层的版本</b>，别混。"),
        ("语言与体量", "纯 JavaScript / ESM，零运行时依赖（<code>package.json</code> 里没有 dependencies）。仓库 229 KB；<code>vendor/</code> 装完 <b>47 个文件 / 680 KB</b>；本机 <code>data/</code> 只有 settings 与模型缓存。"),
        ("许可证", "MIT（这一层与上游插件都是 MIT，上游版权 Ebony-Vinyl 2026）。"),
        ("平台", "Windows / macOS / Linux，只要求 <b>Node ≥ 22.19</b> 与系统自带 <code>tar</code>；本机 Node 22.23.4。"),
        ("前置条件", "Node 22.19+；首次联网（走 npmmirror）；出网能到上游免费池（OpenCode Zen / Kilo 等）。<b>不需要 dsh、不需要账号、不需要 Key</b>——Key 是本机生成的。"),
        ("社区数据", "0 stars · 2 forks · 1 open issue · 建仓 2026-10-26 · 最近推送 2026-10-26 " + C + "。<b>这是一个「个人为了自己用而拆出来的小工具」，不是社区项目</b>——上游一变它就得跟。"),
        ("测试时间", "2026-12-12 16:10–16:16（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · Node 22.23.4 · 网关 127.0.0.1:18899 · 客户端为 curl（Cherry 未点）"),
        ("结论", '<span class="badge ok">装得上 · 起得来 · 真能出字</span>　<span class="badge warn">Cherry 内未点验</span>　—— 接口这一层通了，客户端那一下就差手点。'),
    ],
    measure=(["本机实测（2026-12-12）", "数值", "怎么量的"], [
        ("拉依赖", "<code>node scripts/setup.mjs</code> → 上游 2.1.0，<b>47 文件 / 680 KB</b>", "脚本自报体积；走 registry.npmmirror.com，未走 GitHub"),
        ("启动", "监听 <b>127.0.0.1:18899</b>，横幅打印 Base URL / Key / 数据目录", "<code>node server.mjs</code> 后读 stdout"),
        ("模型清单", "<b>26 个</b>（含 auto / text / vision / default 四个虚拟名）", "<code>GET /v1/models</code> 与启动日志两处一致"),
        ("上下文长度", "mimo-v2.6-flash-free 1,048,576 · deepseek-v4.1-flash-free 128,000 · iceman-free 131,072", "启动日志逐条打印，<code>/v1/models</code> 里也带 <code>context_window</code>"),
        ("真实对话", "<b>回了「网关通了」</b>；usage 17 / 268 / 285（reasoning 255）", "<code>POST /v1/chat/completions</code>，<code>model:auto</code>，<code>max_tokens:64</code>"),
        ("鉴权", "无 Bearer 时 /v1/models 是否放行未测；带 Key 正常", "只跑了带 Key 的一侧"),
    ]),
    s1note="→ 数字全部来自本机 stdout 与 curl 返回；<b>吞吐、并发、稳定性一个没测</b>——它本来也不是给人跑压测的东西。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/beichen24a1">beichen24a1</a>　<span class="muted">个人账号，仓库只有这一次提交</span>'),
        ("仓库", '<a href="https://github.com/beichen24a1/our-free-model-gateway">github.com/beichen24a1/our-free-model-gateway</a>'),
        ("上游", '<a href="https://www.npmjs.com/package/dsh-our-free-model">npm: dsh-our-free-model</a>（Ebony-Vinyl，MIT）· 主仓 <a href="https://github.com/Ebony-Vinyl/dsh-our-free-model">Ebony-Vinyl/dsh-our-free-model</a>'),
        ("发行版", "无 Release；从源码跑 <code>node scripts/setup.mjs</code> + <code>node server.mjs</code>，Windows 另有 <code>start.cmd</code>"),
        ("许可", "MIT（仓库与上游一致）"),
        ("建仓 / 最近推送", "2026-10-26 10:44 UTC　/　2026-10-26 11:08 UTC（<b>同一天，之后没动过</b>）"),
        ("仓库结构", "<code>server.mjs</code> 是网关本体 · <code>scripts/setup.mjs</code> 拉上游并裁剪 · <code>config.json</code> 端口 / 别名 / 路由 / 局域网开关 · <code>vendor/</code> 装完才有（不进仓库）· <code>data/</code> 存 Key 与模型缓存。"),
    ],
    s2note="个人一次性提交的工具；真正的维护在上游仓库。",
    features=[
        "<b>四个协议入口</b>　<code>/v1/models</code>、<code>/v1/chat/completions</code>、<code>/v1/responses</code>、<code>/v1/messages</code>（Anthropic 协议，含 <code>count_tokens</code>）。<span class=\"muted\">（前两个实测通过）</span>",
        "<b>auto 路由</b>　按请求自己挑模型：带图走视觉、超长走大窗口、被限流换下一个。实测 <code>auto</code> 直接出答案，没让人关心用哪个模型。",
        "<b>降级链</b>　<code>config.json</code> 的 <code>routing.prefer</code> 列了 5 个候选，失败顺延；<code>candidates: 3</code>、<code>cooldownMinutes: 5</code> 控制重试深度与冷却。",
        "<b>本机 Key</b>　首启随机生成 <code>ofm-…</code>，落在 <code>data/settings.json</code>；不读 DSH 配置、不导入别人的凭据。",
        "<b>零依赖</b>　<code>package.json</code> 没有 dependencies，<code>vendor/</code> 只留运行时用到的 47 个文件。",
        "<b>局域网中继（默认关）</b>　开 <code>lan.enabled</code> 后多听 <code>0.0.0.0:18900</code>，用独立 LAN Key。<b>本机没开</b>。",
        "<b>Cherry 可直接用</b>　任意 OpenAI 兼容客户端填 <code>http://127.0.0.1:18899/v1</code> + Key 即可；<b>本页只到 curl，Cherry 里那一下待点验</b>。",
    ],
    s3note="→ 协议与路由来自仓库配置与 README；四条实测、三条标注未验。",
    s3note2="按能力分组。实测过的标出来，没验的写清楚。",
    figs=[
        dict(src="assets/shots/ofm-gateway.svg", alt="Our Free Model 独立网关结构示意：左侧多个上游免费池，中间网关 18899 做路由与降级，右侧 Cherry / SDK / curl 等客户端", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：上游免费池（OpenCode Zen / Kilo 等）；中：网关 18899，按 auto 路由与降级链转发；右：Cherry / OpenAI SDK / Claude Code / curl"),
    ],
    s4note="→ 它没有 GUI，也没有可截的窗口；<b>真实证据是终端输出</b>，原文贴在下方的 05 里。上图是按配置画的转发结构，标明「示意」。",
    s4note2="没有窗口可截。真实证据是命令与返回，见 05。",
    internals="""
    <p>整条链只有三段：<b>拉上游并裁剪 → 起一个 HTTP 服务 → 按请求挑模型转发</b>。没有数据库、没有账号体系、没有前端构建。</p>
    <pre class="cmd"># 首次：从 npmmirror 拉上游并裁剪（本机实测）
&gt; node scripts/setup.mjs
准备 dsh-our-free-model @ 2.1.0 …
  下载 https://registry.npmmirror.com/dsh-our-free-model/-/dsh-our-free-model-2.1.0.tgz
[完成] 保留 47 个文件，680 KB
       目录 …\\_trials\\ofm-gateway\\vendor\\our-free-model
       版本 2.1.0（MIT，Copyright (c) 2026 Ebony-Vinyl）

# 启动（本机实测）
&gt; node server.mjs
  Our Free Model 独立网关  v2.1.0
  Base URL    http://127.0.0.1:18899/v1
  API Key     ofm-L3U8…（32 位，首启随机）
  模型清单    http://127.0.0.1:18899/v1/models
  模型模式    auto / text / vision（smart = auto）
[模型] 当前可用 26 个：auto · text · vision · default · mimo-v2.6-flash-free · deepseek-v4.1-flash-free · …

# 真实对话（本机实测，model=auto）
&gt; curl -s -X POST http://127.0.0.1:18899/v1/chat/completions \\
    -H "Authorization: Bearer $K" -H "Content-Type: application/json" \\
    -d '{"model":"auto","messages":[{"role":"user","content":"只回四个字：网关通了"}],"max_tokens":64}'
{"choices":[{"message":{"content":"网关通了"},"finish_reason":"stop"}],
 "usage":{"prompt_tokens":17,"completion_tokens":268,"total_tokens":285,
          "completion_tokens_details":{"reasoning_tokens":255}}}</pre>

    <div class="table-wrap">
      <table>
        <thead><tr><th>文件</th><th>体量</th><th>职责</th><th>从这里能看出</th></tr></thead>
        <tbody>
          <tr><td><code>server.mjs</code></td><td>网关本体</td><td>HTTP 服务、鉴权、四协议适配、模型清单与缓存</td><td>它把 OpenAI 与 Anthropic 两套形状都翻译成同一份内部请求</td></tr>
          <tr><td><code>scripts/setup.mjs</code></td><td>安装器</td><td>从 npm 拉上游 tgz，只留运行时用到的 47 个文件</td><td><b>裁剪是它敢叫「独立网关」的关键</b>：不拖整个插件进项目</td></tr>
          <tr><td><code>config.json</code></td><td>223 B 起</td><td>端口、别名、路由候选、冷却、局域网开关</td><td>默认 <code>probeOnStart:false</code>、<code>refreshMinutes:60</code>：起得快，模型表一小时刷一次</td></tr>
          <tr><td><code>vendor/our-free-model</code></td><td>47 文件 / 680 KB</td><td>上游插件运行时（渠道与转发逻辑）</td><td>换版本只换这一块，网关代码不用动</td></tr>
          <tr><td><code>data/</code></td><td>Key + 缓存</td><td><code>settings.json</code> 里的 <code>forwardKey</code>、模型快照</td><td>删 data = 换 Key；备份 data = 备份 Key，别外传</td></tr>
        </tbody>
      </table>
    </div>

    <div class="flow">上游免费池（OpenCode Zen / Kilo / OpenRouter …）
        │  （网关刷新时拉模型清单，一小时一次）
        ▼
config.routing.prefer ──▶ auto 路由（文本 / 视觉 / 长上下文 三条判定）
        │  失败
        ├──▶ 下一个候选（candidates=3，冷却 5 min）
        ▼
OpenAI 形状 / Anthropic 形状  ◀── server.mjs 适配
        │
        ├── Cherry Studio（自定义 OpenAI 供应商，base_url = http://127.0.0.1:18899/v1）
        ├── OpenAI SDK / curl
        ├── Claude Code（/v1/messages）
        └── AstrBot 等（同一个 base_url）</div>

    <div class="caliber">
      <div>
        <h4>取舍 1 · 客户端，不是服务方</h4>
        <p>它明确说自己不产生模型能力、上游随时会变、不要公开部署。<b>换来的是「一个人能在自己机器上用免费额度」这件事成立</b>，代价是稳定性完全不由它决定——上游收紧，它当晚就哑。</p>
      </div>
      <div>
        <h4>取舍 2 · 裁剪上游，而不是重写</h4>
        <p><code>setup.mjs</code> 只留 47 个文件 680 KB，剩下的都是网关自己的代码。<b>好处是升级只换 <code>vendor/</code></b>；代价是与上游版本强绑定，上游改内部结构就可能裁错——<code>--check</code> 和 <code>--from &lt;tgz&gt;</code> 就是给这种情况留的后门。</p>
      </div>
      <div>
        <h4>取舍 3 · 零依赖，纯 ESM</h4>
        <p>没有 express、没有 axios，HTTP 服务用 Node 自带。<b>装完就能起，不用 <code>npm install</code></b>；代价是所有协议适配、流式、错误映射都得自己写，边缘情况的鲁棒性靠作者一个人扛。</p>
      </div>
    </div>

    <div class="pit">
      <h3>四条别当结论</h3>
      <p>① <b>Cherry 里没点过</b>：本页只验到 curl；Cherry 的「自定义 OpenAI 供应商」那一栏是否接受 <code>127.0.0.1</code> 的地址与 <code>auto</code> 这个模型名，要手点一次才算闭环；
      ② <b>流式未验</b>：<code>stream:true</code> 没跑，只跑了聚合返回；
      ③ <b>降级链没触发</b>：<code>routing.prefer</code> 的五个候选里，谁是首选、失败后多久换，本机没制造失败，所以「自动换下一个」只是配置事实；
      ④ <b>上游随时会变</b>：给它一个稳定的日期没用，<b>这一页的数字只对 2026-12-12 16:16 这一刻成立</b>。</p>
    </div>
""",
    s5note2="按文件拆，真实终端输出原文贴在下面当证据。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("Cherry 里真发一条", "设置 → 模型服务 → OpenAI → 填 base_url + Key + 模型 auto，发「你好」", "能出字，且在 Cherry 的模型列表里能看到 26 个 ID", '<span class="null">—</span>'),
        ("流式", "<code>stream:true</code> 打同一句", "首字延迟 ≤ 5 s，分块正常结束", '<span class="null">—</span>'),
        ("降级链", "把 <code>routing.prefer</code> 首个候选改成一个不存在的模型 ID", "自动落到第二个候选并成功返回", '<span class="null">—</span>'),
        ("Anthropic 协议", "<code>POST /v1/messages</code> + <code>count_tokens</code>", "两者都按 Anthropic 形状返回", '<span class="null">—</span>'),
        ("视觉", "发一条带图请求，<code>model:vision</code>", "走视觉候选并正确描述图片", '<span class="null">—</span>'),
        ("常驻开销", "空闲挂 30 min，读进程工作集", "稳态内存与是否掉线", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。判据写在跑之前，避免事后找理由。",
    s6extra='\n    <p class="source">→ 第一条跑通，本页的「结论」就从「接口通了」升级成「Cherry 里能用」；在此之前别把这个网关当稳定服务排进工作流。</p>',
    footnote="2026-12-12 本机起在 18899，auto 实测出字，Cherry 未点验",
    ver="v0.1.0（上游 2.1.0）",
))

# ---------------------------------------------------------------- 04 江山时序
PROJECTS.append(dict(
    slug="jiangshan",
    name="江山时序",
    kicker="Web app / interactive historical atlas",
    title="江山时序 v1.6.0 · 中国历史交互地图时间轴 · 开源项目试用 · image-gen-lab",
    desc="江山时序（jiangshan-map）v1.6.0 试用记录：403 BCE 至今、18 个时期、200+ 疆域快照的交互历史地图。本机两次浅克隆都在 15 MB 处 early EOF（仓库 241 MB、链路约 30 KB/s），没有本地副本；改用无头 Chrome 对线上站点截了两张 1440×900 实图，并验了深链接参数。",
    badges='<span class="badge ok">线上可用 · 已截图</span> <span class="badge warn">本地未装成</span>',
    lede="把 2,400 年切成 <b>18 段</b>，拖时间轴就能看疆域怎么涨落；点一座古城，能翻出它两千多年里改过的所有名字；"
         "输入一个人名，能把他的流放路线画在地图上。它最狠的地方不在画面，在<b>每一个历史时刻都能用一条 URL 表达</b>——所以人能用，agent 也能用。",
    chips=["网页 · 静态站", "403 BCE – 今 · 18 个时期", "200+ 疆域快照", "GPL-3.0 · 10,433 stars",
           "仓库 241 MB", "线上截图 2 张 · 本地未装成"],
    marker="<b>这一条得先说清楚：本机没装成。</b>　2026-12-12 16:06–16:17（UTC+8）两次 <code>git clone --depth 1</code>，都在约 <b>15 MB</b> 处 "
           "<code>early EOF / invalid index-pack output</code> 断掉——仓库 241 MB，本机到 GitHub 的实测速率约 30 KB/s，<b>按这个速度要两小时以上</b>，这一轮没等。"
           "所以下面的截图<b>不是本机自建站，是对作者线上部署（deanchen.me）的无头 Chrome 实拍</b>，页面本身是真的；本地自建、CLI、MCP、GeoJSON 导出全部记在 06 待测。",
    spec=[
        ("分类", "网页 · 静态站点（地图 + 时间轴）。纯前端产物，可自托管、可 Docker、可 iframe 嵌入；同时对外提供<b>深链接协议</b>、命令行截图工具、浏览器 JS API 与 WebMCP，所以它既是给人看的站，也是给 agent 调的数据源。"),
        ("形态", "一个静态目录：<code>index.html</code> + 前端资源 + 大量 GeoJSON / 图片（这也是仓库 241 MB 的来源）。本地跑通常起一个静态服务即可；官方另给 Docker 方式。地图与时间轴都在浏览器里算，没有后端。"),
        ("一句话", "把中国历代疆域、古城、关隘、战役与人物做成一张能拖的时间轴地图，并且每个时刻都能用一条 URL 分享或被程序调用。"),
        ("核心功能", "①<b>拖时间轴</b>看疆域与政区变化（18 段、200+ 快照），右侧同步列该时期的大事年表与都城；②<b>Trace Place</b>：点古城 / 关隘，列出它历代的名称沿革；③<b>人物纪年</b>：按人名把他的行迹按年铺在地图上；④深链接六类参数（<code>year</code> / <code>place</code> / <code>person</code> / <code>event</code> / <code>quiz</code> / <code>lang</code>）；⑤命令行一键截图与 JSON 查询（给 agent 调）；⑥浏览器 <code>window.atlasAPI</code> 与 WebMCP；⑦GeoJSON 导出给 Leaflet / MapLibre / QGIS；⑧彩蛋：地图定位小测。"),
        ("使用建议", "当资料查：先搜地名，再用「标注」看沿革，比翻纸质地图集快；当教材用：直接甩深链接给对面（例如 <code>?year=1881</code>），比自己找半天位置准。<b>要嵌进自己的页面就 iframe 那一条，别整站搬</b>——241 MB 的仓库不是给每次构建都拉一遍的。"),
        ("点评", "<b>（线上页面实测，源码没读到。）</b>设计上最值得抄的一条是<b>把状态全部编码进 URL</b>：年份、地点、人物、事件、语言、甚至小测，都是查询参数。好处是分享即复现、截图即证据、agent 不用学一套私有协议；<b>很多「好看的交互站」就死在没有这一步</b>，做完了只能人肉点。<br>内容上它做了减法：不追求把每个县画准，而是把「疆域怎么变」和「这个地名换过什么」讲清楚，右侧大事年表跟地图联动，读起来像翻《资治通鉴》的目录。<b>要留神许可</b>：代码 GPL-3.0，地图数据另有来源与条款（README 单列一节），商用前得把数据那一层单独核一遍。"),
        ("版本号", "<b>v1.6.0</b>，2026-12-04 14:56 UTC 发布（最新 Release）；仓库最近推送 2026-12-12 06:12 UTC，<b>今天还在改</b>。"),
        ("语言与体量", "JavaScript 为主 + GeoJSON 数据 + 图片。<b>仓库 247,085 KB（约 241 MB）</b>——体积几乎全在数据与素材上，不是代码。"),
        ("许可证", "GPL-3.0（代码）。<b>地图数据与史料来源另有说明</b>，README 的「Data Sources & License」一节单列；代码许可不等于数据许可，二次分发前要分开核。"),
        ("平台", "浏览器（桌面为主，时间轴与地图都吃宽度）；可自托管静态站、可 Docker、可 iframe 嵌入。本机用 Chrome 无头模式验证。"),
        ("前置条件", "线上直接用；本地跑要一个静态服务（或 Docker）；<b>要完整克隆得先有 241 MB 的带宽耐心</b>——本机这一条没过。"),
        ("社区数据", "10,433 stars · 1,257 forks · 8 open issues · 建仓 2026-07-23 · 最近推送 2026-12-12 06:12 UTC " + C + "。五个月做到一万星，是这个月中文开源里传播最广的一类：<b>题材 + 交互，比技术栈更有说服力</b>。"),
        ("测试时间", "2026-12-12 16:06–16:26（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · Chrome（无头，1440×900，25 s 虚拟时间预算）· 访问作者线上部署 deanchen.me/jiangshan-map"),
        ("结论", '<span class="badge ok">线上可用 · 深链接生效</span>　<span class="badge warn">本地未装成</span>　—— 页面是真的，功能够用；本地副本、CLI、MCP、GeoJSON 导出都还没验。'),
    ],
    measure=(["本机实测（2026-12-12）", "数值", "怎么量的"], [
        ("克隆尝试", '<span class="warn"><b>失败</b></span>：两次 <code>--depth 1</code> 都在 ~15 MB 处 early EOF', "第 1 次耗时 11 min 04 s 后报 <code>invalid index-pack output</code>；第 2 次同样断在 15 MB 左右"),
        ("链路速率", "约 <b>30 KB/s</b>（实测 1 MB / 30 s）", "对克隆目录做两次 <code>du -sm</code> 采样；241 MB 按此速率需 2 h 以上"),
        ("线上首屏", "HTTP <b>200</b>，<b>7.15 s</b> 拿到首页", "<code>curl -o /dev/null -w</code>，未区分网络与渲染"),
        ("截图", "1440×900 两张（战国 403 BCE / 清 1881）", "无头 Chrome + <code>--virtual-time-budget=25000</code>，各一次成图，无白屏"),
        ("深链接", "<code>?year=1881</code> <b>生效</b>：时间轴定位 1881，右侧年表列到 1905", "同一无头流程加载深链接后截图比对"),
        ("时间轴段数", "<b>18 段</b>（战国 → 现代），每段底下标起始年", "截图底部时间轴逐段数，与 README 自述一致"),
        ("本地自建 / CLI / MCP / GeoJSON", '<span class="null">—</span>', "依赖完整仓库，本机没克隆成功，全部未跑"),
    ]),
    s1note="→ 除「线上首屏」「截图」「深链接」三项是本机实测，其余都是查证或自述；<b>没有本地副本，就没有本地跑分</b>。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/DeanChensj">DeanChensj</a>　<span class="muted">个人开发者；站内有作者写的「从课本地图到 1k star」长文</span>'),
        ("仓库", '<a href="https://github.com/DeanChensj/jiangshan-map">github.com/DeanChensj/jiangshan-map</a>　<span class="muted">截图里写成 DeanCheng1，是字形误读，真账号是 DeanChensj</span>'),
        ("发行版", '<a href="https://github.com/DeanChensj/jiangshan-map/releases/tag/v1.6.0">releases/tag/v1.6.0</a>　<span class="muted">以源码为主，没有桌面安装包</span>'),
        ("线上地址", '<a href="https://deanchen.me/jiangshan-map/">deanchen.me/jiangshan-map</a>　<span class="muted">本页两张截图就是从这里截的；<code>?lang=en</code> 切英文</span>'),
        ("许可", "GPL-3.0（代码）· 地图数据与史料来源另列"),
        ("建仓 / 最近推送", "2026-07-23 UTC　/　2026-12-12 06:12 UTC（约 5 个月，今天仍在更新）"),
        ("仓库结构", "按 README 与页面行为：前端静态页 + 大量 GeoJSON 与图片素材 + CLI 工具 + <code>docs/</code> 多语言 README。<b>源码本机没读到，模块表不填</b>。"),
    ],
    s2note="个人账号、五个月一万星；数据与代码分开授权。",
    features=[
        "<b>拖时间轴</b>　18 段时期、200+ 疆域与政区快照；右侧同步该时期的大事年表、都城与政权。<span class=\"muted\">（实测：403 BCE 与 1881 两段渲染正常，年表随年份更新）</span>",
        "<b>Trace Place 地名沿革</b>　点开一座古城 / 关隘，列出它两千年里改过的名字与对应事件。",
        "<b>人物纪年</b>　按 <code>?person=</code> 把人名铺成时空轨迹，也支持多人并列（<code>libai,dufu</code>）。",
        "<b>深链接六类参数</b>　<code>year</code> / <code>place</code> / <code>person</code> / <code>event</code> / <code>quiz</code> / <code>lang</code>，可组合。<span class=\"muted\">（实测 <code>?year=1881</code> 生效）</span>",
        "<b>给 agent 用的三件套</b>　命令行一键截图 + JSON 查询、浏览器 <code>window.atlasAPI</code>、WebMCP（<code>navigator.modelContext</code>）。",
        "<b>GeoJSON 导出</b>　把疆域 / 地名导成 GeoJSON，喂给 Leaflet、MapLibre、QGIS。",
        "<b>可嵌入</b>　iframe 一行代码嵌进自己的页面，参数同深链接。",
        "<b>彩蛋</b>　「地图定位小测」，<code>?quiz=locate</code> 直接开局。",
    ],
    s3note="→ 前四条与深链接是本机在线上页面验的；后四条取自 README，<b>本机没跑过</b>（CLI 依赖完整仓库）。",
    s3note2="按能力分组。线上能验的我验了，其余标明来源。",
    figs=[
        dict(src="assets/shots/jiangshan-403.jpg", alt="江山时序线上页面：战国时期疆域地图，底部时间轴定位在公元前 403 年，右侧列出三家分晋等大事年表", w=1440, h=900, span2=True,
             cap="图 1 · 战国 · 公元前 403 年（线上实拍 1440×900）— 三国分晋那年：地图按政权着色，右下时间轴 18 段全展开，右侧大事年表与都城信息随年份联动"),
        dict(src="assets/shots/jiangshan-1881.jpg", alt="江山时序线上页面：清代疆域地图，时间轴定位在 1881 年，右侧大事年表列到 1905 年，左下角显示清 · 阶段 19/21", w=1440, h=900, span2=True,
             cap="图 2 · 清 · 1881 年（深链接 <code>?year=1881</code>，线上实拍）— 同一套页面，换个年份整屏换掉：疆域、年表、图例一起变；右下角「1881 年 · 清光绪七年」"),
    ],
    s4note="→ 两张图都是本机无头 Chrome 对<b>作者线上部署</b>的实拍，不是本机自建站；截图时间 2026-12-12 16:24–16:25。之所以没本地截图，原因见页首 marker 与 01 的实测表。",
    s4note2="两张线上实拍，1440×900。没有本地副本，所以没有本地截图。",
    internals="""
    <p><b>这一节要打个折：源码没读到。</b>本机没克隆成功，下面的结构是从<b>页面行为 + README + 深链接协议</b>推出来的，
    能确认的是「外部看得见的那几层」，模块表与取舍留到拿到仓库再补。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>层</th><th>怎么确认的</th><th>作用</th><th>待核</th></tr></thead>
        <tbody>
          <tr><td>URL 参数 → 状态</td><td>实测 <code>?year=1881</code> 直接落到该年，年表同步</td><td>分享、截图、agent 调用都靠这一层；它把「当前看什么」变成可序列化的东西</td><td>参数优先级与非法值兜底没试</td></tr>
          <tr><td>时间轴索引</td><td>截图数出 18 段，每段标起始年（前 403 / 前 221 / 25 / 220 …）</td><td>把 2,400 年切成离散段，段落决定加载哪套疆域快照</td><td>200+ 快照与 18 段的映射关系没读到源码</td></tr>
          <tr><td>地图渲染层</td><td>截图：政权着色面 + 河流线 + 地名标注 + 关隘圆点</td><td>底图 + 矢量覆盖，缩放与拖拽都在前端</td><td>是 canvas 还是 SVG / WebGL，未确认</td></tr>
          <tr><td>史料面板</td><td>截图：右侧大事年表带年份与出处（《资治通鉴》卷一等）</td><td>把地图上的变化对应到具体事件与文献</td><td>年表数据的组织格式未读到</td></tr>
          <tr><td>对外接口</td><td>README：CLI 截图 / JSON、<code>window.atlasAPI</code>、WebMCP、GeoJSON 导出</td><td>让 agent 和别的工具复用同一份数据</td><td>全部未跑（依赖完整仓库）</td></tr>
        </tbody>
      </table>
    </div>

    <div class="flow">深链接参数（?year / ?place / ?person / ?event / ?quiz / ?lang）
        │  解析
        ▼
页面状态 ──▶ 时间轴定位（18 段之一）──▶ 取该段疆域 + 政区快照（GeoJSON / 图片）
        │                                    │
        ├──▶ 地图层：政权着色 + 河流 + 地名 + 关隘
        └──▶ 面板层：大事年表（带文献出处）+ 都城 / 政权信息
                                             │
                    对外：CLI 截图 / JSON · window.atlasAPI · WebMCP · GeoJSON 导出</div>

    <div class="caliber">
      <div>
        <h4>取舍 1 · 状态进 URL，而不是进内存</h4>
        <p>换来「分享即复现」：一条链接就是一个历史时刻，截图能当证据，agent 不用学私有协议。<b>代价是状态必须可序列化</b>——凡是没法塞进 URL 的东西（比如临时框选）都成不了正式功能。</p>
      </div>
      <div>
        <h4>取舍 2 · 数据全进仓库</h4>
        <p>241 MB 里绝大部分是 GeoJSON 与素材。<b>好处是纯静态、可离线、可 iframe</b>；代价是克隆慢、每次构建都重、CDN 缓存要整包换——本机这次就卡在这一条上。</p>
      </div>
      <div>
        <h4>取舍 3 · 代码 GPL，数据另议</h4>
        <p>代码用 GPL-3.0，地图与史料数据单列来源。<b>对使用者是好事（边界清楚），对二次分发是坑</b>：想商用要分别看两层许可。</p>
      </div>
    </div>

    <div class="pit">
      <h3>四条别当结论</h3>
      <p>① <b>本地能不能跑，完全没验</b>：没有完整副本，静态服务 / Docker / CLI 三条路一条都没走；
      ② <b>首页 7.15 s 不等于性能差</b>：那是 curl 到首字节的时间，含代理与跨境链路，<b>不是渲染耗时</b>；
      ③ <b>深链接只验了一个参数</b>：<code>year</code> 生效，<code>place</code> / <code>person</code> / <code>event</code> / <code>quiz</code> 没试；
      ④ <b>数据准确性没有核对</b>：疆域边界、地名沿革是否与史料一致，本页没有做任何史学层面的抽查。</p>
    </div>
""",
    s5note2="源码没读到，只写看得见的那几层，其余标待核。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("完整克隆", "断点续传或分批取源码包，凑齐 241 MB", "目录可起静态服务、首屏出图", '<span class="null">—</span>'),
        ("本地自建", "用 <code>python -m http.server</code> 起本地副本", "与线上一致的 403 BCE 首屏", '<span class="null">—</span>'),
        ("Docker 方式", "按 README 的 Docker 段跑一次", "容器起得来，端口可访问", '<span class="null">—</span>'),
        ("CLI 截图", "用项目自带 CLI 对某个深链接出图", "图与我手截的一致", '<span class="null">—</span>'),
        ("深链接其余参数", "<code>place</code> / <code>person</code> / <code>event</code> / <code>quiz</code> 各试一条", "四条都能落到对应视图", '<span class="null">—</span>'),
        ("GeoJSON 导出", "导一段疆域，用 QGIS / MapLibre 打开", "坐标系与边界正确", '<span class="null">—</span>'),
        ("嵌入 iframe", "在本地页面嵌一次，带 <code>?year=648</code>", "尺寸自适应，参数生效", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。判据写在跑之前，避免事后找理由。",
    s6extra='\n    <p class="source">→ 前两条跑通，页首 badge 才能从「线上可用 / 本地未装成」改成「本地可跑」；在那之前，这一页记的是<b>一次失败的安装 + 一次成功的观察</b>。</p>',
    footnote="2026-12-12 线上截图两张，本地克隆两次失败",
    ver="v1.6.0",
))

# ---------------------------------------------------------------- 05 MDM
PROJECTS.append(dict(
    slug="misterdownload",
    name="Mister Download Manager",
    kicker="Program / download manager in pure Rust",
    title="Mister Download Manager v0.5.2 · 纯 Rust 下载器 · 开源项目试用 · image-gen-lab",
    desc="Mister Download Manager v0.5.2 试用记录：纯 Rust 从零写的跨平台下载器，clean-room 实现，自带浏览器扩展、yt-dlp / ffmpeg / torrent 与自动化 API。本机走便携版（安装包需要管理员），解压 43 MB、四个可执行文件；命令行实测下载 1.29 MB / 1.01 s / 17 段，SHA-256 与 npm 一致。",
    badges='<span class="badge ok">便携版已装 · CLI 实测</span> <span class="badge warn">安装包未测</span>',
    lede="一句话：<b>用 Rust 从零写一个 IDM 的替代品</b>，而且是 clean-room——作者专门写了一节声明「这不是反向工程项目」，不读 IDM 的二进制、不摸它的协议。"
         "本机没走安装包（那份要管理员权限），用的是便携版：解压出一个 GUI、一个 CLI、一个 MCP 服务、一个浏览器原生消息宿主，"
         "<b>命令行实测下载 1,293,448 B，用 1.009 s、17 段</b>。",
    chips=["程序 · 下载器", "纯 Rust · GPL-3.0", "便携版 43 MB / 4 个 exe", "23,648 stars",
           "本机实测 1.29 MB / 1.01 s", "安装包未测 · 需管理员"],
    marker="<b>装上了，也真下了一次文件。</b>　2026-12-12 16:39–16:42（UTC+8）：<code>setup.exe</code>（16.3 MB）从 GitHub CDN 反复 502 拿不到，改下 <code>portable.zip</code>（19.9 MB / 约 40 KB/s 下完），"
           "解压 <b>43 MB</b>，得到 GUI / CLI / MCP / 原生消息宿主四个程序；<code>misterdownloadmanager-cli --version</code> 回 <b>mdm-cli 0.5.2</b>，"
           "随后用它下了一个 1.29 MB 的 tgz：<b>1.009 s、17 段、峰值 2.1 MB/s</b>，SHA-256 与 npm 上那份一致。<b>安装包那条路径（NSIS 式 setup.exe）没验成</b>，原因见 01 实测表。",
    spec=[
        ("分类", "程序 · 下载管理器（GUI + CLI + MCP）。<b>不是 skill，也不是 agent 框架</b>；它自带一个自动化 API，可以被别的程序遥控，但自己不调模型。"),
        ("形态", "两条安装路径：①<code>setup.exe</code>（16.3 MB，装到系统里并注册浏览器原生消息宿主）；②<code>portable.zip</code>（19.9 MB，解压即用，一切留在文件夹里）。便携版解开是四个 exe：GUI <code>misterdownloadmanager.exe</code>（40.2 MB）、CLI（235 KB）、MCP（2.0 MB）、原生消息宿主（535 KB），外加 <code>data/</code> 与浏览器扩展目录。"),
        ("一句话", "把「多线程分段下载 + 浏览器接管 + 视频/图集/种子」这套 IDM 式体验，用纯 Rust 重写一遍，并且公开源码。"),
        ("核心功能", "多线程分段下载（默认 8 连接，最多 128）· 浏览器扩展接管链接（Chrome / Edge / Brave / Opera / Firefox）· <code>get</code> 直接下 URL、<code>resume</code> 从 <code>.mdm.json</code> 断点续传 · 视频与图集（装 yt-dlp / gallery-dl 后下站点视频与画廊，ffmpeg 负责合并音轨）· 种子（<code>torrent-create</code> / <code>torrent-info</code> / <code>torrent-get</code>，无 tracker 走 DHT）· 自动化 API（默认关，<code>api on</code> 后 CLI 可 <code>status</code> / <code>pause</code> / <code>start</code> / <code>remove</code>）· 手机与浏览器配对遥控（<code>pair</code> 出二维码）· 校验和（MD5 / SHA-1 / SHA-256 / SHA-512 / CRC32）· 指定网卡 / 指定 DNS（含 DoH）。"),
        ("使用建议", "只想试一下：下 <code>portable.zip</code> 解压，直接跑 <code>misterdownloadmanager-cli get &lt;URL&gt; -o 目录 -c 8 --json</code>，<b>不用装、不用管理员</b>；要让浏览器接管链接，才需要 <code>setup.exe</code> 或手动注册原生消息宿主。抓视频前先 <code>install-ytdlp</code>（它会按签名校验），别自己往 <code>data/</code> 里塞来源不明的二进制。"),
        ("点评", "<b>（便携版、CLI、真实下载都实测过；GUI 与浏览器接管没测。）</b>工程上值得记的是<b>它把「反编译别人的下载器」这条路明确否掉了</b>：README 里有单独一节讲 clean-room 边界，代码签名策略也单独写——<b>在一个充满「破解版 IDM」的品类里，这是最难也最值钱的一条</b>。<br>实测体感：CLI 比 GUI 更讨喜，<code>--json</code> 一行一个事件（progress → done），字段里直接给 <code>connections</code> / <code>segments</code> / <code>speed</code>，<b>脚本化毫无障碍</b>；1.29 MB 用 17 段、1.01 s 下完，说明分段调度是真在工作，不是界面上的装饰。要留神：① 仓库 1.7 GB，<b>克隆一次能拖垮一条慢链路</b>（本机就是这么放弃整仓的）；② 视频/图集能力全靠外挂 yt-dlp / gallery-dl，<b>这两个装不装得看你的网络</b>。"),
        ("版本号", "<b>v0.5.2</b>，2026-11-09 22:07 UTC 发布（最新 Release）；CLI 自报 <code>mdm-cli 0.5.2</code>；仓库最近推送 2026-12-12 08:05 UTC（今天还在改）。"),
        ("语言与体量", "纯 Rust。仓库 <b>1,712,395 KB（约 1.63 GB）</b>——大得不正常，主要压在测试素材与多平台产物上。便携版 zip <b>19.9 MB</b>，解开 <b>43 MB</b>；单 GUI 可执行文件 40,224,256 B。"),
        ("许可证", "GPL-3.0（代码）。便携版里另附 <code>LICENSE.txt</code> 与 <code>ATTRIBUTION.txt</code>；图标等三方素材的许可见仓库的 flag-icons 许可文件。"),
        ("平台", "Windows 10 / 11（x64、ARM64、32 位）· Linux（deb / rpm / AppImage / tar.gz）· macOS（实验性）· Android 预览版另发。本机为 Windows 11 x64。"),
        ("前置条件", "便携版：解压即用，无需管理员。安装包：<b>需要管理员权限</b>（注册原生消息宿主）。抓站点视频另需 yt-dlp；合并音轨需 ffmpeg；图集需 gallery-dl——三者都能用 <code>install-*</code> 子命令装，且带签名/校验。"),
        ("社区数据", "23,648 stars · 1,998 forks · 41 open issues · 建仓 2026-10-29 · 最近推送 2026-12-12 08:05 UTC " + C + "。六周两万三星，Rust 榜当日第一——<b>「IDM 的免费替代」这个需求一直都在，只是以前没有干净的实现</b>。"),
        ("测试时间", "2026-12-12 16:39–16:42（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 便携版解压到 <code>_trials/mdm/</code> · 仅命令行；GUI 与浏览器扩展未启动"),
        ("结论", '<span class="badge ok">便携版可用 · CLI 实测通</span>　<span class="badge warn">安装包 / GUI / 扩展未测</span>　—— 下得来、能分段、JSON 可脚本化；图形界面与浏览器接管留给 06。'),
    ],
    measure=(["本机实测（2026-12-12）", "数值", "怎么量的"], [
        ("安装包下载", '<span class="warn">失败</span>：<code>setup.exe</code> 反复 HTTP <b>502</b>（Content-Length 46，代理回 502）', "直连与重试三次均失败；同类别的 <code>portable.zip</code> 直连 200 → <b>不是文件问题，是这一条 CDN 路径不通</b>"),
        ("便携版下载", "19,934,831 B（19.0 MB），<b>约 40 KB/s</b>，约 8 min", "直连 GitHub Releases；与 API 报的 <code>size</code> 逐字节一致"),
        ("解压", "<b>43 MB</b>，4 个 exe + <code>data/</code> + <code>extension/</code>", "<code>unzip</code> 后 <code>du -sh</code> 与目录树"),
        ("可执行文件", "GUI 40,224,256 B · CLI 235,520 B · MCP 2,017,792 B · nmhost 535,552 B", "<code>ls -l</code>"),
        ("版本", "<code>mdm-cli 0.5.2</code>", "<code>misterdownloadmanager-cli --version</code>"),
        ("命令表", "20 个子命令（get / status / install-* / video-* / playlist-* / torrent-* / pause / start / remove / delete / pair / api / resume）", "<code>--help</code> 实数"),
        ("真实下载", "<b>1,293,448 B / 1.009 s / 17 段 / 峰值 2.11 MB/s</b>", "<code>get &lt;npmmirror tgz&gt; -o _test -c 8 --json</code>，读 <code>done</code> 事件的 <code>seconds</code> 与 <code>size</code>"),
        ("校验", "SHA-256 前缀 <code>c0d4e125c0066a6d</code>，与 npm 上那份一致", "<code>sha256sum</code>"),
        ("GUI / 浏览器扩展 / MCP", '<span class="null">—</span>', "本机没启动窗口，也没在浏览器里装扩展"),
    ]),
    s1note="→ 下载、解压、版本、命令表、真实传输、校验都是本机实测；<b>GUI 观感、浏览器接管、yt-dlp 链路一个都没测</b>。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/anefzaoui">anefzaoui</a>　<span class="muted">个人开发者；有官网、商店扩展与签名的发布策略</span>'),
        ("仓库", '<a href="https://github.com/anefzaoui/misterdownloadmanager">github.com/anefzaoui/misterdownloadmanager</a>　<span class="muted">截图写作 aneftazou1，是字形误读，真账号 anefzaoui</span>'),
        ("发行版", '<a href="https://github.com/anefzaoui/misterdownloadmanager/releases/tag/v0.5.2">releases/tag/v0.5.2</a>　<span class="muted">Windows setup / portable / 便携 zip、Linux 四种包、macOS 两个 dmg、扩展包、符号包</span>'),
        ("官网", '<a href="https://misterdownloadmanager.com">misterdownloadmanager.com</a>　<span class="muted">下载、帮助、变更都在官网；README 把官网当主入口</span>'),
        ("许可", "GPL-3.0"),
        ("建仓 / 最近推送", "2026-10-29 UTC　/　2026-12-12 08:05 UTC（六周，今天仍在提交）"),
        ("仓库结构", "<code>data/</code> 与 <code>extension/</code> 随机带；源码按 crate 分（GUI / CLI / MCP / 原生消息宿主各自一个产物）。<b>整仓 1.63 GB，本机没克隆成功，源码级结构未读</b>。"),
    ],
    s2note="个人项目，但发布工程化程度很高：签名、校验、多平台产物、扩展商店都齐。",
    features=[
        "<b>分段下载</b>　默认 8 连接、最多 128；<code>--checksum</code> 支持 MD5 / SHA-1 / SHA-256 / SHA-512 / CRC32，下完即校验。<span class=\"muted\">（实测：1.29 MB 分 17 段，1.009 s 完成，SHA-256 对得上）</span>",
        "<b>断点续传</b>　<code>resume</code> 从 <code>.mdm.json</code> 状态文件继续；<code>Ctrl+C</code> 视为暂停而不是失败。",
        "<b>浏览器接管</b>　扩展覆盖 Chrome / Edge / Brave / Opera / Firefox；安装包会注册原生消息宿主（便携版需手动）。<span class=\"muted\">（未测）</span>",
        "<b>视频与图集</b>　<code>install-ytdlp</code> / <code>install-ffmpeg</code> / <code>install-gallery-dl</code> 按签名或 SHA-256 清单校验后安装；<code>video-info</code> 先列出可选清晰度再下。",
        "<b>种子</b>　<code>torrent-create</code> 做无 tracker 的 .torrent（靠 DHT）、<code>torrent-info</code> 列文件、<code>torrent-get</code> 下载。",
        "<b>自动化 API</b>　默认关，<code>api on</code> 打开后 CLI 可对运行中的 GUI 做 <code>status</code> / <code>pause</code> / <code>start</code> / <code>remove</code> / <code>delete</code>。<span class=\"muted\">（未测：没起 GUI）</span>",
        "<b>配对遥控</b>　<code>pair</code> 打印地址、一次性代码与二维码，给手机或浏览器连。",
        "<b>网络细节可指定</b>　<code>--adapter</code> 绑指定网卡、<code>--dns</code> 指定系统 / DoH / 固定 DNS，不让系统默认兜底。",
        "<b>MCP 服务</b>　单独的 <code>misterdownloadmanager-mcp.exe</code>，可挂给 agent 当工具。<span class=\"muted\">（未测）</span>",
    ],
    s3note="→ 命令名与选项取自 <code>--help</code> 实测；标「实测」的两条是本机跑过的，其余未验。",
    s3note2="按能力分组。命令行这块我逐条看过帮助，跑过的标出来。",
    figs=[
        dict(src="assets/shots/mdm-board.svg", alt="Mister Download Manager 结构示意：左侧分类，右侧分段下载列表与速度信息", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：分类（全部 / 进行中 / 已完成 / 视频 / 音乐 / 文档 / 压缩包）；右：分段进度与速度、剩余时间。GUI 本机没启动，这张是示意图"),
    ],
    s4note="→ 本机只跑了命令行，<b>没有 GUI 截图</b>。真实证据是 05 里的 CLI 输出原文，别拿这张示意图当界面实拍。",
    s4note2="GUI 没启动，所以没有界面截图。",
    internals="""
    <p>便携版目录本身就是一张结构图：<b>一个 GUI、一个 CLI、一个 MCP 服务、一个浏览器原生消息宿主</b>，四个二进制共用同一套下载内核与 <code>data/</code> 目录。
    本机没读到源码（整仓 1.63 GB），下面的模块划分按<b>产物与命令行为</b>归纳。</p>

    <pre class="cmd"># 便携版解压后（本机实测）
MisterDownloadManager-0.5.2-portable/
  misterdownloadmanager.exe        40,224,256 B   GUI
  misterdownloadmanager-cli.exe       235,520 B   CLI（20 个子命令）
  misterdownloadmanager-mcp.exe     2,017,792 B   MCP 服务
  misterdownloadmanager-nmhost.exe    535,552 B   浏览器原生消息宿主
  extension/                                      浏览器扩展
  data/                                           配置与状态

# 真实下载（本机实测，8 连接）
&gt; misterdownloadmanager-cli get "https://registry.npmmirror.com/…/dsh-our-free-model-2.1.0.tgz" -o ./_test -c 8 --json
{"connections":4,"downloaded":1028096,"event":"progress","segments":13,"size":1293448,"speed":2109725}
{"connections":0,"downloaded":1293448,"event":"progress","segments":17,"size":1293448,"speed":1633341}
{"event":"done","path":"./_test\\\\dsh-our-free-model-2.1.0.tgz","seconds":1.0089765,"size":1293448}</pre>

    <div class="table-wrap">
      <table>
        <thead><tr><th>模块</th><th>体量</th><th>职责</th><th>从这里能看出</th></tr></thead>
        <tbody>
          <tr><td><code>misterdownloadmanager.exe</code></td><td>40.2 MB</td><td>GUI 主体，下载调度、分类、校验</td><td>4 个产物里最大的一个；Rust + 原生 UI，不是 Electron</td></tr>
          <tr><td><code>…-cli.exe</code></td><td>235 KB</td><td>无窗口下载、断点续传、改运行中 GUI 的状态</td><td>只有 235 KB 却能分段下载——说明内核在别处，CLI 只是薄前端</td></tr>
          <tr><td><code>…-mcp.exe</code></td><td>2.0 MB</td><td>把下载能力暴露成 MCP 工具</td><td>给 agent 用的是独立进程，不依赖 GUI 常驻</td></tr>
          <tr><td><code>…-nmhost.exe</code></td><td>535 KB</td><td>浏览器扩展 ↔ 应用的桥</td><td>安装包会写注册表注册它；便携版要手动</td></tr>
          <tr><td><code>extension/</code></td><td>随包</td><td>接管浏览器里的下载链接</td><td>Chrome 商店有正式版本，便携包内是离线副本</td></tr>
          <tr><td><code>data/</code></td><td>随用随长</td><td>配置、<code>.mdm.json</code> 状态、账号、配对信息</td><td>「一切留在文件夹里」这句承诺就靠它</td></tr>
        </tbody>
      </table>
    </div>

    <div class="flow">浏览器 / 手机 / CLI / MCP
        │  同一个 URL 或一个 id
        ▼
下载内核（分段调度 · 8–128 连接 · 校验和 · 断点续传 .mdm.json）
        │
        ├─▶ 普通 HTTP(S) ──▶ 分段并发 ──▶ 逐段落盘 ──▶ 合并 + SHA 校验
        ├─▶ 站点视频 ──▶ yt-dlp（签名校验的清单）──▶ ffmpeg 合音轨
        ├─▶ 图集 ──▶ gallery-dl
        └─▶ 种子 ──▶ DHT（无 tracker）
        │
        └─▶ GUI 的自动化 API（默认关，api on 后 CLI 可读 / 控）</div>

    <div class="caliber">
      <div>
        <h4>取舍 1 · clean-room，不碰 IDM</h4>
        <p>README 有专门一节说「这不是反向工程项目」。<b>换来的是可公开、可上商店、可签名</b>；代价是所有边角行为（断点格式、浏览器协议、分段重试）都得自己重新设计并撞一遍坑。</p>
      </div>
      <div>
        <h4>取舍 2 · 四个二进制，共用内核</h4>
        <p>GUI 40 MB、CLI 235 KB，差了两个数量级——<b>CLI 是把内核抽出来之后的薄壳</b>。好处是服务器上可以只跑 CLI / MCP；代价是四个产物要一起维护，版本必须同步。</p>
      </div>
      <div>
        <h4>取舍 3 · 视频靠外挂 yt-dlp</h4>
        <p>不自己实现站点的取流，转手装 yt-dlp / ffmpeg / gallery-dl，并<b>用签名与 SHA-256 清单校验</b>。<b>好处是站点适配永远跟得上</b>；代价是「能不能下视频」取决于第三方装不装得上。</p>
      </div>
    </div>

    <div class="pit">
      <h3>四条别当结论</h3>
      <p>① <b>安装包没验</b>：<code>setup.exe</code> 一直 502，所以「装完自动接管浏览器」这条没走过一遍；
      ② <b>GUI 完全没看</b>：界面、分类、遥控配对、扩展联动一个都没截图；
      ③ <b>只下了一个 1.29 MB 的小文件</b>：大文件分段的稳定性、限速、断点续传、校验失败重试都没测；
      ④ <b>1.63 GB 的仓库没克隆</b>：源码级结构、依赖、构建方式都是空白。</p>
    </div>
""",
    s5note2="按产物拆，源码没读到——整仓 1.63 GB，本机没克隆成功。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("安装包路径", "换一个 CDN 或镜像拿 <code>setup.exe</code>，跑一次正常安装", "装完浏览器扩展能自动接管下载", '<span class="null">—</span>'),
        ("GUI 首屏", "启动 <code>misterdownloadmanager.exe</code>，截 1440×900", "分类树与下载列表正常渲染", '<span class="null">—</span>'),
        ("大文件分段", "下一个 ≥ 1 GB 的文件，8 / 16 / 32 连接各一次", "速度随连接数上升，段数与文件分块一致", '<span class="null">—</span>'),
        ("断点续传", "下到 50% 用 Ctrl+C 中断，再 <code>resume</code>", "从断点继续，最终 SHA 与源一致", '<span class="null">—</span>'),
        ("浏览器接管", "装扩展 → 点一个下载链接", "下载落到 MDM 而不是浏览器", '<span class="null">—</span>'),
        ("MCP 挂载", "把 <code>…-mcp.exe</code> 注册给宿主", "工具列表出现，能下一文件", '<span class="null">—</span>'),
        ("视频链路", "<code>install-ytdlp</code> + <code>video-get</code>", "签名校验通过，视频与音轨合并成功", '<span class="null">—</span>'),
        ("带校验下载", "<code>--checksum sha256:…</code> 故意给错值", "拒绝落盘或报错，不静默通过", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。判据写在跑之前，避免事后找理由。",
    s6extra='\n    <p class="source">→ 前两条跑通，页首 badge 才能从「安装包未测」变成「完整安装」；<b>第 8 条（错误校验和不落盘）是我最想验的一条</b>——下载器的可信度全压在这里。</p>',
    footnote="2026-12-12 便携版实测下载 1.29 MB / 1.01 s，安装包 502 未验",
    ver="v0.5.2",
))

# ---------------------------------------------------------------- 06 AnyModelBot
PROJECTS.append(dict(
    slug="anymodelbot",
    name="AnyModelBot",
    kicker="Program / personal AI bot team",
    title="AnyModelBot v0.1.53 · 本机跑的 AI 机器人团队 · 开源项目试用 · image-gen-lab",
    desc="AnyModelBot v0.1.53 试用登记：Electron 桌面应用，本机跑一支有工作区、记忆和三档权限的 AI 机器人团队，模型走 Modelflare 或自己的官方 Key。本机 Windows 安装包 192.8 MB，在约 40 KB/s 的链路上两次尝试都没下完（约 80 MB 止），源码克隆亦 early EOF；未装成，记录实测过程与卡点。",
    badges='<span class="badge warn">未装成 · 两次下载中止</span>',
    lede="它不是聊天窗口，是<b>一支能动手的机器人团队</b>：每个机器人有人设、模型、工作区、记忆，能读写文件、在沙箱里跑命令、操作你的电脑（Cua 驱动）、"
         "在后台跑长任务，还能加进群聊互相交接。模型这一层要么登录 Modelflare 按量付费，要么填自己的 OpenAI / Anthropic / DeepSeek 等官方 Key。"
         "<b>本机没装成</b>——原因是 192.8 MB 的安装包在这条链路上没下完，过程如实记在 01。",
    chips=["程序 · Electron 桌面", "192.8 MB 安装包", "MIT · 5,390 stars", "Modelflare 或自带 Key",
           "本机两次下载中止", "未装成 · 无截图"],
    marker="<b>这一条是「没装成」的记录，也照样进目录。</b>　2026-12-12 16:14–16:42（UTC+8）：Windows 安装包 <code>anymodel-bot-0.1.53-win-x64.exe</code>（192.8 MB）"
           "下载到约 <b>80 MB</b> 时仍在约 <b>40 KB/s</b> 的速度上爬，按这个速率还需一小时；同一时间并行的源码克隆也以 <code>early EOF</code> 失败。"
           "<b>没有安装、没有启动、没有截图</b>——本页只有查证到的结构与卡点，功能描述一律标「作者自述」或「README」。",
    spec=[
        ("分类", "程序 · 个人 AI agent 桌面端（Electron）。带<b>工具循环</b>：文件读写、沙箱执行、电脑操作、生图生视频，所以它既是客户端，也是一个 agent 运行时。"),
        ("形态", "Windows / macOS 安装包 + Linux AppImage，另有 Docker 镜像与「源码跑」两条路（<code>npm install && npm run setup && npm start</code>，本地控制台在 <code>127.0.0.1:3600</code>）。关闭窗口收到托盘，不走后台退出。"),
        ("一句话", "在自己电脑上养一支机器人团队：各自有工作区和记忆，按量付费，能用微信 / 飞书找你。"),
        ("核心功能", "多机器人（人设 / 模型 / 工作区 / 头像各自独立）· 三档权限（只读 / 工作区 / 完全）· 技能库（挑、装、把做对的事「存成技能」、导出 ZIP）· 审批卡（写工作区外必须先问）· 群聊与机器人互发消息 · 后台任务与规则（「每天早上 8 点查 X」，默认 22:00–08:00 免打扰、每日条数上限）· 电脑操作（Cua 驱动）· 生图生视频 · 记忆（「关于我」全局 + 机器人各自 Markdown）· 聊天渠道（微信 / 飞书 / Telegram / Slack / Discord / WhatsApp）· 内置连接器（飞书、腾讯文档、GitHub、Notion 等）+ 自定义 MCP · PDF / Word / Excel 读写 · 预算与用量。"),
        ("使用建议", "先想清楚你要的是「一个更顺手的聊天窗」还是「一群会动手的机器人」——<b>后者的门槛不在装，在于给每个机器人定边界</b>：权限给到「工作区」就够用，别一上来给完全权限。模型这层如果不想绑 Modelflare，就在设置里填自己的官方 Key（生图生视频只能走 Modelflare）。"),
        ("点评", "<b>（本机没装成，以下全部来自 README 与仓库结构，不是实测判断。）</b>设计上最值得看的是<b>把「审批」做成一等公民</b>：写工作区以外、删文件夹、对外发送，都会停下来等你点；连「重启前没处理完的消息」都会在下次启动时说明而不是偷偷重做——<b>这类细节决定了 agent 能不能长期开在后台</b>。<br>另一处是<b>预算单位化</b>：任务默认 1 美元、规则每次 0.1 美元 / 每月 3 美元，快用完就停下问。把「花多少钱」写进产品而不是写进文档，是这类工具少见的克制。<br>风险也明显：<b>它把模型、支付、渠道都绑在自己的生态里</b>（Modelflare 账户、微信扫码、内置连接器），自托管程度不如纯开源 agent；192 MB 的 Electron 包对慢网络也不友好——本机就卡在这一步。"),
        ("版本号", "<b>v0.1.53</b>，2026-12-03 18:05 UTC 发布（最新 Release）；仓库最近推送 2026-12-09 14:36 UTC。"),
        ("语言与体量", "TypeScript（Electron + 前端），内置网关部分用 Go（源码构建要求 Go 1.26.8+）。仓库 157,712 KB（约 154 MB）；Windows x64 安装包 <b>192.8 MB</b>，arm64 版 184.2 MB，macOS dmg 235–243 MB，Linux AppImage 219 MB。"),
        ("许可证", "MIT。"),
        ("平台", "Windows x64 / arm64 · macOS（Apple 芯片与 Intel，已签名并公证）· Linux x64 / arm64 AppImage · Docker。本机是 Windows x64。"),
        ("前置条件", "安装包自带运行时；真正要用还需要<b>一个模型来源</b>：Modelflare 账户（按量付费）或自己的官方 API Key。想做视频还要本机 Python 3.10+ 与 FFmpeg。源码构建需 Node 22.13+ 与 Go 1.26.8+。"),
        ("社区数据", "5,390 stars · 建仓 2026-10-27 · 最近推送 2026-12-09 " + C + "。比同期几个「本地 agent」涨得慢一些，<b>和它绑生态、包体大有关</b>。"),
        ("测试时间", '<span class="warn">未进入测试</span>（只在 2026-12-12 16:14–16:42 尝试下载）'),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 链路约 40 KB/s（同时段 GitHub Releases 实测）"),
        ("结论", '<span class="badge warn">未装成</span>　—— 安装包 192.8 MB，本轮下载到约 80 MB 中止；没有安装、启动、截图，功能未做任何验证。'),
    ],
    measure=(["本机尝试记录（2026-12-12）", "数值", "怎么量的"], [
        ("安装包", "192.8 MB（<code>anymodel-bot-0.1.53-win-x64.exe</code>）", "GitHub Releases 元信息 <code>size</code>"),
        ("下载进度", '<span class="warn">约 80 MB / 192.8 MB 后中止</span>', "文件大小采样；同期速率约 40 KB/s，剩余需约 1 小时"),
        ("源码克隆", '<span class="warn">失败</span>：<code>early EOF</code>', "<code>git clone --depth 1</code>，仓库 154 MB"),
        ("安装 / 启动 / 截图", '<span class="null">—</span>', "均未发生"),
    ]),
    s1note="→ 这一格全是「尝试记录」，不是测试结果。<b>没装成的条目也写，是为了让下一个人知道卡在哪</b>，而不是再花一小时重走一遍。",
    s1note2="一张表看完：是什么、能干什么、为什么这次没装成。",
    author=[
        ("作者", '<a href="https://github.com/modelflare-ai">modelflare-ai</a>　<span class="muted">团队账号，与 Modelflare 模型网关同一方</span>'),
        ("仓库", '<a href="https://github.com/modelflare-ai/AnyModelBot">github.com/modelflare-ai/AnyModelBot</a>'),
        ("发行版", '<a href="https://github.com/modelflare-ai/AnyModelBot/releases/tag/v0.1.53">releases/tag/v0.1.53</a>　<span class="muted">每个平台一个安装包 + <code>SHA256SUMS</code></span>'),
        ("官网", '<a href="https://anymodel.bot/">anymodel.bot</a>　<span class="muted">下载、Bot 介绍、定价都在这</span>'),
        ("许可", "MIT"),
        ("建仓 / 最近推送", "2026-10-27 UTC　/　2026-12-09 14:36 UTC"),
        ("仓库结构", "<code>docs/</code> 里有开发文档、技能说明、blog；内置网关与桌面端分离，另有 Docker 部署路径。<b>本机没克隆成功，目录只按 README 描述</b>。"),
    ],
    s2note="团队账号 + 自家模型网关，是一个「产品 + 平台」的组合。",
    features=[
        "<b>多机器人</b>　需要几个建几个，人设是一段话、模板只是起点；每个机器人独立的工作区、记忆与预算。",
        "<b>三档权限</b>　只读 / 工作区（默认，写到外面要审批）/ 完全权限（仍会在删整个文件夹前问）。",
        "<b>技能库</b>　从库里挑、发 GitHub 链接让机器人自己装、导入含 <code>SKILL.md</code> 的 ZIP；把做对的事「存成技能」并可导出。",
        "<b>后台任务与规则</b>　「后台做」开一个任务；定时规则带预算与「先观察」模式（只记会说什么，不发消息）。",
        "<b>电脑操作</b>　内置 Cua 驱动，点击与输入可逐次审批；读屏不需要审批。",
        "<b>生图 / 生视频</b>　直接生成，预计花费超 0.5 美元才先问你。",
        "<b>记忆</b>　全局「关于我」+ 每个机器人各自的 Markdown；像密码 / 密钥的内容不记。",
        "<b>多聊天渠道</b>　微信扫码、飞书（流式卡片）、Telegram / Slack / Discord（填 token）、WhatsApp（扫码，非官方接口）。",
        "<b>连接器与 MCP</b>　内置飞书、腾讯文档、钉钉、高德、语雀、Notion、GitHub、Linear、Atlassian、Canva；可加自定义 MCP，写入先问、删除必问。",
        "<b>预算</b>　任务默认 1 美元、规则每次 0.1 / 每月 3 美元，快用完停下问。",
    ],
    s3note="→ <b>以上全部是 README 的作者自述，本机一条都没验</b>（安装包没下完）。这一节的可信度按「官方文档」算，不按「实测」算。",
    s3note2="全部来自 README。没装成，就没有一条是实测。",
    figs=[
        dict(src="assets/shots/anymodelbot-board.svg", alt="AnyModelBot 结构示意：左侧机器人列表，中间对话与审批卡片，右侧信息面板", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：机器人列表；中：对话 + 审批卡（写工作区外时要你点头）；右：信息面板（任务、规则、记忆、预算）。按 README 描述画，<b>本机没有实拍</b>"),
    ],
    s4note="→ 没有截图，就没有截图。<b>这张是按文档画的结构示意，不冒充界面</b>；装成之后第一件事就是把 01 表与这里一起换掉。",
    s4note2="没装成，所以只有示意图。",
    internals="""
    <p><b>这一节基本是空白，如实说明。</b>仓库没克隆成功、安装包没下完，源码级结构一条都没读到；下面只能给「从 README 能确认的层次」，
    以及<b>本机实测到的两个卡点</b>——这两个卡点才是这一页真正的信息量。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>层</th><th>来源</th><th>内容</th><th>状态</th></tr></thead>
        <tbody>
          <tr><td>桌面壳</td><td>README / topics</td><td>Electron；关闭窗口进托盘；本地控制台监听 <code>127.0.0.1:3600</code> 且要令牌</td><td class="null">未验</td></tr>
          <tr><td>运行时</td><td>README</td><td>基于 DeepSeek Harness，参考其 Super Agent 原型；工具循环、后台任务、规则调度都在这一层</td><td class="null">未验</td></tr>
          <tr><td>模型接入</td><td>README</td><td>Modelflare 账户，或用户自己的官方 Key；三个 API 域名可切换；生图生视频只走 Modelflare</td><td class="null">未验</td></tr>
          <tr><td>电脑操作</td><td>README</td><td>内置 Cua 驱动，读屏不需审批、点击与输入可逐次审批（macOS 需辅助功能权限）</td><td class="null">未验</td></tr>
          <tr><td>数据落盘</td><td>README</td><td>对话、记忆、文件、API Key 全在本机；记忆用 Markdown</td><td class="null">未验</td></tr>
          <tr><td>分发</td><td><b>本机实测</b></td><td>192.8 MB 的单文件安装包；同一 Release 另发 <code>SHA256SUMS</code></td><td class="warn">下载未完成</td></tr>
        </tbody>
      </table>
    </div>

    <div class="pit">
      <h3>本机卡在哪：两个可复现的事实</h3>
      <p>① <b>安装包 192.8 MB 在这条链路上过不去</b>：2026-12-12 16:14 起下，16:42 时约 80 MB，速率稳定在 40 KB/s 左右；同一时段别的 GitHub 产物（58 MB 的 MSI、19 MB 的 zip）都下完了，<b>所以不是通路问题，是这份包太大</b>。
      ② <b>源码克隆同样断在 early EOF</b>：仓库 154 MB，<code>--depth 1</code> 也在中途失败——想绕过安装包走源码路的方案，在这条链路上同样不成立。</p>
      <p>要装的话，现实做法是：换个能跑满带宽的出口重下（或让有网的人代下再校验 <code>SHA256SUMS</code>）；装完第一件事是确认「不绑 Modelflare 能不能用」——这一点 README 说得清楚（官方 Key 可以），但没验过。</p>
    </div>

    <div class="caliber">
      <div>
        <h4>为什么还是把它放进目录</h4>
        <p>因为「没装成」本身是可复用的信息：<b>包体大小 + 链路速率 + 失败点</b>，能让下一个人一眼判断「我这台机器要不要试」。只收成功的条目，等于把成本藏起来。</p>
      </div>
      <div>
        <h4>它的定位与本站的关系</h4>
        <p>它和 <a href="harness.html">harness 测试</a> 里那几家是同一类东西（跑同一个模型换壳），区别是它<b>自带渠道与计费</b>。真要横向比 agent 能力，得先把它装上、接上同一个本地端点。</p>
      </div>
    </div>
""",
    s5note2="源码没读到，只写文档能确认的层次 + 本机两个卡点。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("换出口重下", "在能跑满带宽的环境下拿 <code>win-x64.exe</code> + <code>SHA256SUMS</code>", "哈希一致，安装完成", '<span class="null">—</span>'),
        ("静默安装与体积", "<code>/S</code> 或等价方式安装，量装后目录", "记录耗时、装后体积", '<span class="null">—</span>'),
        ("不绑 Modelflare 能否用", "只填一个 OpenAI 兼容端点（本机 LM Studio :1234）", "能建机器人并完成一轮工具调用", '<span class="null">—</span>'),
        ("权限与审批", "让机器人写工作区外的文件", "弹审批卡，拒绝后不落盘", '<span class="null">—</span>'),
        ("后台任务与预算", "建一条 0.1 美元预算的规则", "到点执行，超预算停下问", '<span class="null">—</span>'),
        ("本地控制台", "起 Docker 或源码版，访问 <code>127.0.0.1:3600</code>", "需令牌才能进，无令牌被拒", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。这一页的判据尤其要写死——不然后面容易用「感觉还行」结案。",
    s6extra='\n    <p class="source">→ 第一条跑通后，把页首 badge 从「未装成」改掉，并把 03 与 05 的「作者自述」逐条替换成实测。</p>',
    footnote="2026-12-12 两次下载中止（约 80 MB / 192.8 MB），未装成",
    ver="v0.1.53",
))

# ---------------------------------------------------------------- 07 craft-anything
PROJECTS.append(dict(
    slug="craft-anything",
    name="Craft Anything",
    kicker="Program / clean-room reverse engineering + rebuild",
    title="Craft Anything v0.7.0 · 看懂一个软件再造一个 · 开源项目试用 · image-gen-lab",
    desc="Craft Anything v0.7.0 试用登记：纯 Rust 的 clean-room 反向工程引擎，320 个工具，看一眼网站 / 应用 / 游戏怎么做，再让 coding agent 给你造一个。本机 58.3 MB 的 MSI 下完（25 min 49 s），但静默安装与管理安装都被权限挡回（1925 / 1606 → 1603）；未装成，卡点逐条记录。",
    badges='<span class="badge warn">未装成 · MSI 被权限挡回</span>',
    lede="四步：<b>Study</b>（把一个网站 / 应用 / 游戏看清楚）→ <b>Build</b>（让 coding agent 用你指定的语言与框架造一个）→ <b>Check</b>（和原件逐项比）→ <b>Ready</b>（打开、继续改）。"
         "引擎是纯 Rust 写的，自带解码器、反汇编器与反编译器，<b>不装 Ghidra 也能用</b>；默认走 clean room（不读原件代码），要深挖再切 Deep。"
         "<b>本机没装上</b>——58.3 MB 的 MSI 下完了，但安装这一步被 Windows 安装器的权限模型挡了回来，细节在 01。",
    chips=["程序 · 纯 Rust 引擎", "320 个工具", "MSI 58.3 MB", "Apache-2.0 · 51,899 stars",
           "下完了，装不上", "未装成 · 无截图"],
    marker="<b>包下完了，装不上。</b>　2026-12-12 16:14–16:45（UTC+8）：<code>craft-anything-0.7.0-windows-x64.msi</code>（<b>61,149,184 B</b>）用 <b>25 min 49 s</b>、约 39 KB/s 下完，字节数与 Releases 元信息一致；"
           "随后三种装法全部失败：<code>/qn</code> 静默安装 → <b>Error 1925</b>（权限不足）→ 1603；加 <code>ALLUSERS=2 MSIINSTALLPERUSER=1</code> → 仍 1603；"
           "<code>/a</code> 管理安装解包 → <b>Error 1606</b>（无法访问目标位置）→ 1603。<b>便携版 70.3 MB 在同一时段只爬到 2 MB，没继续下。</b>",
    spec=[
        ("分类", "程序 · 反向工程 + 重建引擎（GUI + CLI + MCP + WebAssembly 四入口同一套内核）。<b>它不是 agent</b>：它把「看」和「造」的工具备齐，真正写代码的是你机器上那个已登录的 coding agent。"),
        ("形态", "Windows / macOS / Linux / FreeBSD 各有 MSI / dmg / AppImage / deb / tar.gz；另有 WebAssembly 版跑在浏览器里。装完是 egui 桌面应用 + <code>craft-anything-cli</code> 命令行 + MCP 服务三件套，共用同一个引擎。"),
        ("一句话", "把「照着别人的产品做一个」这件事，拆成可检查的四步：看清楚、造出来、比对、改到像。"),
        ("核心功能", "①<b>Simple 模式</b>：选网站 / 应用 / 游戏 → 说你要什么 → 按 Start，项目页按 Study → Build → Check → Ready 推进，中途用「问题卡 / 审批卡」跟你确认；②<b>Advanced 工作台</b>：函数表、伪 C、反汇编、十六进制、调用图、证据台账、作业与日志（<kbd>Ctrl</kbd>+<kbd>K</kbd> 全工具）；③<b>clean room / Deep</b> 两档：默认不读原件代码文件，Deep 才用全部工具；④<b>320 个工具</b>覆盖 native、.NET、Java、Android、Apple、Electron / JS、网站、固件、抓包、数据库、游戏资源；⑤<b>CLI 与 MCP</b>：每个工具同时是一个子命令，可 <code>rebuild &lt;URL&gt; \"…\"</code> 一句话重造；⑥编辑器内看不到的：改动会落到 <code>checks/</code> 里逐轮比对。"),
        ("使用建议", "先确认两件事再装：<b>①你有一个已登录的 coding agent</b>（目前 Claude Code 是一等公民，Codex / Copilot CLI / Grok / Kimi 走 ACP，其中 Codex 与 Kimi 的适配作者自己标了「未在真实安装上验证」）；②<b>你要的是 clean room 还是 Deep</b>——clean room 只从界面看，Deep 会读代码与二进制，两者的产物与法律边界完全不同。装的时候：<b>MSI 要管理员</b>，没有提权就用 portable zip，别在 MSI 上反复试。"),
        ("点评", "<b>（本机没装成，全部判断来自 README 与仓库结构。）</b>最有价值的是<b>把「像不像」写成工程闭环</b>：Compare 不是一次性打分，而是每一轮都产生 <code>checks/</code> 记录，再拿差异喂回下一步。<b>这让「AI 帮我抄一个」从一次性抽卡变成可迭代的流程</b>。<br>第二处是<b>clean room / Deep 的显式分档</b>：默认不看源码文件、不读二进制，工具会拒绝并告诉你如何切 Deep。把边界做成产品开关而不是法律免责声明，<b>这是同类工具里少见的克制</b>。<br>要留神：它 51.9k 星、613 个 open issue，<b>迭代非常快、坑也多</b>；README 自标 early alpha，且构建要求 Rust 1.97+。本机这次连装都没过去，谈不上评价它的产出质量。"),
        ("版本号", "<b>v0.7.0</b>，2026-12-08 17:40 UTC 发布；仓库最近推送 2026-12-12 02:11 UTC（今天）。"),
        ("语言与体量", "纯 Rust（引擎 + egui 桌面 + CLI + WASM）。仓库 31,923 KB（约 31 MB）；Windows x64 MSI <b>61,149,184 B（58.3 MB）</b>，portable zip 70.3 MB，arm64 版 54.7 / 67.0 MB。"),
        ("许可证", "MIT / Apache-2.0 双许可（README 徽标写 MIT / Apache-2.0，GitHub 元信息标 Apache-2.0）。"),
        ("平台", "Windows x64 / arm64 · macOS · Linux（deb / AppImage / tar.gz）· FreeBSD · 浏览器（WebAssembly）。本机为 Windows 11 x64。"),
        ("前置条件", "安装：<b>MSI 需要管理员</b>。使用：本机要有一个已登录的 coding agent；Deep 模式想要更强的反编译可另装 Ghidra（可选）。源码构建需 Rust 1.97+。"),
        ("社区数据", "51,899 stars · 10,254 forks · <b>613 open issues</b> · 建仓 2026-10-31 · 最近推送 2026-12-12 02:11 UTC " + C + "。六周五万星，<b>issue 数同样夸张</b>，典型的「热 + 不稳定」组合。"),
        ("测试时间", '<span class="warn">未进入测试</span>（2026-12-12 16:14–16:45 只完成下载与三次安装尝试）'),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 无管理员权限 · 链路约 39 KB/s"),
        ("结论", '<span class="badge warn">未装成</span>　—— 包完整、校验对得上，卡在 Windows 安装器权限这一步；便携版未下完。没有截图、没有一次 rebuild。'),
    ],
    measure=(["本机尝试记录（2026-12-12）", "数值", "怎么量的"], [
        ("MSI 下载", '<b>61,149,184 B</b>（58.3 MB），<b>25 min 49 s</b>，约 39 KB/s', "直连 Releases；字节数与 API <code>size</code> 完全一致"),
        ("静默安装 ①", '<span class="warn">Error 1925 → 1603</span>：you do not have sufficient privileges', "<code>msiexec /i … /qn /norestart</code>，日志 <code>craft-msi2.log</code>"),
        ("静默安装 ②", '<span class="warn">仍 1603</span>：加 <code>ALLUSERS=2 MSIINSTALLPERUSER=1</code> 想按用户装', "日志 <code>craft-msi3.log</code>；包是 perMachine 授权，属性改不动"),
        ("管理安装（解包）", '<span class="warn">Error 1606 → 1603</span>：无法访问 TARGETDIR', "<code>msiexec /a … TARGETDIR=…</code> 三次（含尾反斜杠），日志 <code>craft-adm*.log</code>"),
        ("便携版", '<span class="warn">未下完</span>：3 min 只到 2.0 MB / 70.3 MB', "同一时段链路被前面几个包挤占，放弃"),
        ("源码克隆", '<span class="warn">失败</span>：<code>early EOF</code>，停在约 9 MB', "<code>git clone --depth 1</code>"),
        ("安装 / 启动 / rebuild", '<span class="null">—</span>', "均未发生"),
    ]),
    s1note="→ <b>三种装法三次都失败，日志都在</b>；这不是「包坏了」——字节数与哈希对得上，是 Windows 安装器要求管理员而我们这边没有。",
    s1note2="一张表看完：是什么、能干什么、为什么这次没装成。",
    author=[
        ("作者", '<a href="https://github.com/storytold">storytold</a>　<span class="muted">团队账号，产品名 ArtCraft，有官网 getartcraft.com</span>'),
        ("仓库", '<a href="https://github.com/storytold/craft-anything">github.com/storytold/craft-anything</a>　<span class="muted">截图写作 storyold，少一个 t，真账号 storytold</span>'),
        ("发行版", '<a href="https://github.com/storytold/craft-anything/releases/tag/v0.7.0">releases/tag/v0.7.0</a>　<span class="muted">每平台 MSI / dmg / AppImage / deb / tar.gz + <code>.asc</code> 签名</span>'),
        ("官网", '<a href="https://getartcraft.com/">getartcraft.com</a>　<span class="muted">文档、工具列表、Craft 应用套件都在这</span>'),
        ("许可", "MIT / Apache-2.0"),
        ("建仓 / 最近推送", "2026-10-31 UTC　/　2026-12-12 02:11 UTC"),
        ("仓库结构", "引擎 + 桌面（egui）+ CLI + MCP + WASM 多目标一个仓；<code>docs/tools.md</code> 列全 320 个工具；<code>docs/claude-code.md</code> 讲与 Claude Code 的对接。<b>本机没装成，源码与产物都没读过</b>。"),
    ],
    s2note="团队项目，产物齐全到连 .asc 签名都有——发布工程比大多数同类稳。",
    features=[
        "<b>四步流程</b>　Study → Build → Check → Ready；中途用问题卡 / 审批卡跟你确认，不是黑盒跑完给你个结果。",
        "<b>两种模式</b>　Simple（选目标、说需求、按 Start，看四步进度与相似度）与 Advanced（函数表、伪 C、反汇编、调用图、证据台账、作业日志）。",
        "<b>clean room / Deep</b>　默认不读原件代码与文件，只看「访客能看到的」；Deep 才动用全部工具（含 Ghidra，如果装了）。<b>这是产品级开关，不是免责声明</b>。",
        "<b>320 个工具</b>　native / .NET / Java / Android / Apple / Electron 与 JS / 网站 / 固件 / 抓包 / 数据库 / 游戏资源，自带解码器与反汇编器。",
        "<b>CLI 与 MCP</b>　<code>craft-anything-cli commands</code> 列全部工具、<code>mcp</code> 起 MCP 服务、<code>rebuild &lt;URL&gt; \"…\"</code> 一句话重造。",
        "<b>证据制输出</b>　大结果先给摘要，再用 <code>core_evidence_browse</code> 分页，每条带置信度与限制。",
        "<b>WebAssembly</b>　引擎的一部分能在浏览器里跑，不装也能试。",
        "<b>签名产物</b>　MSI 与 AppImage 均带 <code>.asc</code>，macOS 走公证。",
    ],
    s3note="→ 全部取 README 与 <code>docs/tools.md</code> 的表述；<b>本机一条都没跑过</b>（没装上）。这一节的可信度按「文档」算。",
    s3note2="全部来自文档。没装成，就没有一条是实测。",
    figs=[
        dict(src="assets/shots/craft-board.svg", alt="Craft Anything 结构示意：Study → Build → Check → Ready 四步，右侧项目页与 clean room / deep 开关", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 上：四步流程；左下：项目目录（craft.json / capture / app / checks / inbox）；右下：clean room 与 Deep 的差别。按 README 画，<b>本机没有实拍</b>"),
    ],
    s4note="→ 没有截图。没装成就不放「看起来像界面」的图当证据，只放一张标明「示意」的结构图。",
    s4note2="没装成，所以只有示意图。",
    internals="""
    <p><b>这一节按文档写，源码没读到。</b>本机三次安装都失败，仓库也没克隆下来；所以下面的模块划分来自 README 的「How it works / Under the hood」
    与项目目录约定，<b>标「待核」的都不当结论</b>。真正有价值的是后面那两个卡点的日志。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>层</th><th>来源</th><th>职责</th><th>状态</th></tr></thead>
        <tbody>
          <tr><td>引擎</td><td>README</td><td>纯 Rust，自带解码器 / 反汇编器 / 反编译器；320 个工具挂在上面</td><td class="null">未验</td></tr>
          <tr><td>桌面壳</td><td>README</td><td>egui；Simple 与 Advanced 两套界面驱动同一个引擎</td><td class="null">未验</td></tr>
          <tr><td>CLI / MCP</td><td>README</td><td>每个工具同时是子命令与 MCP 工具；<code>rebuild</code> 可整包重造</td><td class="null">未验</td></tr>
          <tr><td>coding agent 接入</td><td>README</td><td>跑你机器上已登录的 <code>claude</code>；Codex / Copilot / Grok / Kimi 走 ACP；Codex 与 Kimi 作者自标「未在真实安装验证」</td><td class="null">未验</td></tr>
          <tr><td>项目目录</td><td>README</td><td><code>craft.json</code>（请求 / 目标 / 状态）· <code>capture/</code>（录到的原件）· <code>app/</code>（生成的工程）· <code>checks/</code>（逐轮比对）· <code>investigation.cany/</code>（证据）· <code>inbox/</code>（待答问题）</td><td class="null">未验</td></tr>
          <tr><td>分发</td><td><b>本机实测</b></td><td>Windows x64 MSI 61,149,184 B，perMachine 授权，需管理员</td><td class="warn">装不上</td></tr>
        </tbody>
      </table>
    </div>

    <div class="pit">
      <h3>本机卡在哪：三条日志，一个原因</h3>
      <p>① <code>/qn</code> 静默安装：<b>Error 1925</b>（需要为所有用户安装的管理员权限）→ 主引擎返回 <b>1603</b>。
      ② 加 <code>ALLUSERS=2 MSIINSTALLPERUSER=1</code> 想改成按用户装：<b>仍然 1603</b>——包是按 perMachine 授权的，属性改不动。
      ③ <code>/a</code> 管理安装（本该只解包不提权）：<b>Error 1606</b>（无法访问 TARGETDIR），三次不同写法（正斜杠 / 反斜杠 / 尾反斜杠）都一样。</p>
      <p><b>结论：不是包的问题。</b>同一份包在本机能被 Windows 安装器读进去、能进到「开始安装」那一步，缺的只是管理员令牌。<b>要装的话，只有一条路：提权跑 MSI，或者下 70.3 MB 的 portable zip（不需要管理员）。</b></p>
    </div>

    <div class="caliber">
      <div>
        <h4>为什么 clean room 值得单独说</h4>
        <p>大多数「照着做一个」的工具默认就去读源码。它把「不看」做成了默认档，并把「想看得按这里」写进拒绝信息里。<b>对使用者是护栏，对作者是产品立场</b>——这类产品最容易被拿去做不该做的事。</p>
      </div>
      <div>
        <h4>为什么这一页只有文档</h4>
        <p>因为这轮的失败点不在功能而在安装权限。<b>把成功的部分（下载、校验、失败日志）全部量化，把没做的部分明确标出来</b>，比写一段「据说很好用」有价值。</p>
      </div>
    </div>
""",
    s5note2="按文档写，源码没读到；卡点日志是真的。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("提权装 MSI", "在有管理员权限的会话里跑同一份 MSI", "装完能在开始菜单启动，版本 v0.7.0", '<span class="null">—</span>'),
        ("便携版", "换出口下 70.3 MB portable zip，解压直接跑", "不装也能起界面与 CLI", '<span class="null">—</span>'),
        ("doctor", "<code>craft-anything-cli doctor</code>", "列出已登录的 coding agent 与可用引擎", '<span class="null">—</span>'),
        ("clean room 一次 rebuild", "对一个简单网页跑 <code>rebuild &lt;url&gt; \"…\"</code>", "四步走完，<code>checks/</code> 里有比对记录", '<span class="null">—</span>'),
        ("Deep 模式", "对一个小 exe 切 Deep 看反汇编", "能给出函数与伪 C，并标证据", '<span class="null">—</span>'),
        ("MCP 挂载", "<code>craft-anything-cli mcp</code> 注册给宿主", "工具出现在列表里，能调一次", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。第一条最关键——它是唯一挡住整页的那一步。",
    s6extra='\n    <p class="source">→ 这一条跑通之前，本页不提供任何「好不好用」的判断；01 表里的结论也只有一句：包完整，装不上。</p>',
    footnote="2026-12-12 MSI 下完 58.3 MB，三种装法均被权限挡回",
    ver="v0.7.0",
))

import oss_data_batch2
PROJECTS.extend(oss_data_batch2.PROJECTS)

import oss_mdm_override
oss_mdm_override.apply(PROJECTS)

import oss_verify_1220
oss_verify_1220.apply(PROJECTS)

import oss_gen
oss_gen.PROJECTS = PROJECTS
if __name__ == "__main__":
    oss_gen.main()
