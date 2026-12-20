# -*- coding: utf-8 -*-
"""2026-12-20 补测覆盖：Craft Anything / AnyModelBot / Captae 从「未装成」改写成实测装成。
由 oss_data.py 末尾调用 apply(PROJECTS)。
"""


def apply(projects):
    by = {x["slug"]: x for x in projects}
    _craft(by["craft-anything"])
    _anymodelbot(by["anymodelbot"])
    _captae(by["captae"])
    return projects


# ---------------------------------------------------------------- Craft Anything
def _craft(p):
    p["title"] = "Craft Anything v0.7.0 · 看懂一个软件再造一个 · 开源项目试用 · image-gen-lab"
    p["desc"] = ("Craft Anything v0.7.0 试用记录：纯 Rust 的 clean-room 反向工程引擎，334 个工具，"
                 "把一个网站 / 应用 / 游戏看清楚再让 coding agent 照做一个。本机 58.3 MB MSI 三种装法都被权限挡回后，"
                 "2026-12-20 改走 70.3 MB 便携版：SHA-256 与官方 SHA256SUMS 一致，解压 150 MB 直接跑；"
                 "doctor 29 项健康（MCP 自测 31 工具），Deep 模式 triage 一个 235 KB 的 exe 得 708 函数 / 112 个导入。")
    p["badges"] = ('<span class="badge ok">便携版已装 · CLI 实测</span> '
                   '<span class="badge ok">doctor 健康 · MCP 31 工具</span> '
                   '<span class="badge warn">rebuild / AI 链路未跑</span>')
    p["lede"] = ("四步：<b>Study</b>（把一个网站 / 应用 / 游戏看清楚）→ <b>Build</b>（让 coding agent 用你指定的语言与框架造一个）→ "
                 "<b>Check</b>（和原件逐项比）→ <b>Ready</b>（打开、继续改）。"
                 "引擎是纯 Rust 写的，自带解码器、反汇编器与反编译器，<b>不装 Ghidra 也能用</b>；默认走 clean room（不读原件代码），要深挖再切 Deep。"
                 "本机 12-12 的 MSI 被权限挡回；<b>12-20 改走 portable zip 装上了</b>：SHA-256 对得上官方，"
                 "<code>doctor</code> 29 项健康，Deep 模式对一个小 exe 给出了 708 个函数、112 个导入、582 条字符串。")
    p["chips"] = ["程序 · 纯 Rust 引擎", "334 个工具（实测 commands）", "便携 zip 70.3 MB → 150 MB",
                  "Apache-2.0 · 51,899 stars", "便携版已装 · doctor 健康", "triage 实测 708 函数 · 未截图"]
    p["marker"] = ("<b>12-12 装不上；12-20 改走便携版，装上了、也真跑了一遍工具。</b>　"
                   "2026-12-12 16:14–16:45：58.3 MB 的 MSI 下完（25 min 49 s），三种装法全被 Windows 安装器权限挡回（1925 / 1606 → 1603）。"
                   "2026-12-20 10:34–10:50（UTC+8）：续传 <code>craft-anything-0.7.0-windows-x64-portable.zip</code> 到 <b>73,708,641 B</b>，"
                   "SHA-256 <code>f42ee5bd…8bf8</code> 与官方 <code>SHA256SUMS.txt</code> 一致；解压 <b>150 MB</b>、26 个文件，"
                   "得到 <code>craft-anything-cli.exe</code>（44,176,768 B）与 <code>craft-anything.exe</code>（111,961,984 B）。"
                   "<code>craft-anything-cli 0.7.0</code> 直接可跑：<code>doctor</code> 报 <b>healthy</b>（29 项检查；3/18 个外部引擎在位），"
                   "<code>mcp</code> 握手列出 <b>31 个工具</b>。"
                   "<b>clean-room 模式下 triage 一个 exe 被拒</b>（原文见 05），加 <code>--deep</code> 后 1 s 出结果：PE x86_64、"
                   "入口 <code>0x140029200</code>、Rust + MSVC、已 strip；<code>core-overview-show</code> 报 <b>708 函数 / 112 导入 / 582 字符串</b>。"
                   "GUI 进程也能起（标题「Craft Anything」，工作集 <b>214.8 MB</b>，日志显示 DX12 用的是 Radeon 8060S）。"
                   "<b>没跑</b>：rebuild 全流程、AI 后端、clean room 下的网页研究。")
    p["spec"] = [
        ("分类", "程序 · 反向工程 + 重建引擎（GUI + CLI + MCP + WebAssembly 四入口同一套内核）。<b>它不是 agent</b>：它把「看」和「造」的工具备齐，真正写代码的是你机器上那个已登录的 coding agent。"),
        ("形态", "Windows / macOS / Linux / FreeBSD 各有 MSI / dmg / AppImage / deb / tar.gz；另有 WebAssembly 版跑在浏览器里。"
                 "本机走上便携版：<code>craft-anything-0.7.0-windows-x64-portable.zip</code>（<b>73,708,641 B</b>）——"
                 "解压即用、不要管理员，目录里带 <code>portable.txt</code>：便携模式下设置 / 日志 / 项目索引用旁边的 <code>CraftAnythingData</code>，不写 <code>%APPDATA%</code>。"),
        ("一句话", "把「照着别人的产品做一个」这件事，拆成可检查的四步：看清楚、造出来、比对、改到像。"),
        ("核心功能", "①<b>Simple 模式</b>：选网站 / 应用 / 游戏 → 说你要什么 → 按 Start，项目页按 Study → Build → Check → Ready 推进，中途用「问题卡 / 审批卡」跟你确认；②<b>Advanced 工作台</b>：函数表、伪 C、反汇编、十六进制、调用图、证据台账、作业与日志（<kbd>Ctrl</kbd>+<kbd>K</kbd> 全工具）；③<b>clean room / Deep</b> 两档：默认不读原件代码文件，Deep 才用全部工具；④<b>334 个工具</b>（<code>commands</code> 实测计数）覆盖 native、.NET、Java、Android、Apple、Electron / JS、网站、固件、抓包、数据库、游戏资源；⑤<b>CLI 与 MCP</b>：每个工具同时是一个子命令，可 <code>rebuild &lt;URL&gt; \"…\"</code> 一句话重造；⑥改动会落到 <code>checks/</code> 里逐轮比对。"),
        ("使用建议", "先确认两件事再装：<b>①你有一个已登录的 coding agent</b>（目前 Claude Code 是一等公民，Codex / Copilot CLI / Grok / Kimi 走 ACP，其中 Codex 与 Kimi 的适配作者自己标了「未在真实安装上验证」）；②<b>你要的是 clean room 还是 Deep</b>——clean room 只从界面看，Deep 会读代码与二进制，两者的产物与法律边界完全不同。装的时候：<b>MSI 要管理员</b>，没有提权就下 portable zip（本机 12-20 实测可用），别在 MSI 上反复试。"),
        ("点评", "<b>（12-20 补测：便携版、CLI、doctor、MCP 握手、Deep 模式两个工具、GUI 起窗；rebuild 与 AI 链路未跑。）</b>"
                 "最有价值的是<b>把「像不像」写成工程闭环</b>：Compare 不是一次性打分，而是每一轮都产生 <code>checks/</code> 记录，再拿差异喂回下一步。"
                 "<b>这让「AI 帮我抄一个」从一次性抽卡变成可迭代的流程</b>。<br>第二处是<b>clean room / Deep 的显式分档</b>：本机实测 clean-room 下连打开 exe 都直接拒绝，"
                 "错误里写着「This looks inside the original … Clean room never does.」并告诉你切 Deep 的命令——<b>把边界做成产品开关而不是法律免责声明</b>，同类里少见的克制。"
                 "<br>要留神：① 它 51.9k 星、613 个 open issue，<b>迭代非常快、坑也多</b>；② 本机 <code>doctor</code> 显示五个 coding agent 都装了但一个都没接入（<code>… is installed but not connected</code>），No AI backend is set up——<b>不接 agent 就只剩手工工作台</b>；"
                 "③ 18 个外部引擎只找到 3 个（adb / Chrome / Java），Ghidra、frida、binwalk 都不在，Deep 的反编译深度受限。"),
        ("版本号", "<b>v0.7.0</b>，2026-12-08 17:40 UTC 发布；仓库最近推送 2026-12-12 02:11 UTC。CLI 自报 <code>craft-anything-cli 0.7.0</code>（便携版与 MSI 同版本）。"),
        ("语言与体量", "纯 Rust（引擎 + egui 桌面 + CLI + WASM）。仓库 31,923 KB（约 31 MB）；Windows x64 MSI <b>61,149,184 B（58.3 MB）</b>，"
                       "portable zip <b>73,708,641 B（70.3 MB）</b> → 解压 <b>150 MB</b>（26 个文件；GUI exe 111,961,984 B，CLI 44,176,768 B），arm64 版 54.7 / 67.0 MB。"),
        ("许可证", "MIT / Apache-2.0 双许可（README 徽标写 MIT / Apache-2.0，GitHub 元信息标 Apache-2.0）。"),
        ("平台", "Windows x64 / arm64 · macOS · Linux（deb / AppImage / tar.gz）· FreeBSD · 浏览器（WebAssembly）。本机为 Windows 11 x64。"),
        ("前置条件", "安装：<b>MSI 需要管理员；portable zip 解压即用、不需要</b>。使用：本机要有一个已登录的 coding agent；Deep 模式想要更强的反编译可另装 Ghidra（可选）。源码构建需 Rust 1.97+。"),
        ("社区数据", "51,899 stars · 10,254 forks · <b>613 open issues</b> · 建仓 2026-10-31 · 最近推送 2026-12-12 02:11 UTC " + "（2026-12-12 实测）" + "。六周五万星，<b>issue 数同样夸张</b>，典型的「热 + 不稳定」组合。"),
        ("测试时间", "2026-12-12 16:14–16:45（MSI 下载与三次安装尝试）；便携版补测 2026-12-20 10:34–10:50（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 便携版解压到 <code>_trials/craft-portable/</code> · 无管理员权限 · CLI + MCP stdio + GUI 进程；未配置任何 coding agent 与 AI 后端"),
        ("结论", '<span class="badge ok">便携版已装 · CLI / doctor / MCP / Deep triage 实测</span>　<span class="badge warn">rebuild 与 AI 链路未跑</span>　—— MSI 仍要管理员；便携版不要，装上就能用引擎。'),
    ]
    p["measure"] = (["本机实测（2026-12-12 MSI 尝试；12-20 便携版补测）", "数值", "怎么量的"], [
        ("MSI 下载（12-12）", '<b>61,149,184 B</b>（58.3 MB），<b>25 min 49 s</b>，约 39 KB/s', "直连 Releases；字节数与 API <code>size</code> 完全一致"),
        ("MSI 静默安装 ①", '<span class="warn">Error 1925 → 1603</span>：you do not have sufficient privileges', "<code>msiexec /i … /qn /norestart</code>，日志 <code>craft-msi2.log</code>"),
        ("MSI 静默安装 ②", '<span class="warn">仍 1603</span>：加 <code>ALLUSERS=2 MSIINSTALLPERUSER=1</code> 想按用户装', "日志 <code>craft-msi3.log</code>；包是 perMachine 授权，属性改不动"),
        ("MSI 管理安装（解包）", '<span class="warn">Error 1606 → 1603</span>：无法访问 TARGETDIR', "<code>msiexec /a … TARGETDIR=…</code> 三次（含尾反斜杠），日志 <code>craft-adm*.log</code>"),
        ("便携版下载（12-20）", '<span class="ok">通</span>：<b>73,708,641 B</b>，从 12-12 残留 2.2 MB 续传余下 71.4 MB 用 <b>14 min 45 s</b>',
         "GitHub API 资产端点 <code>curl -C -</code>（12-20 链路 150–235 KB/s）"),
        ("便携版校验（12-20）", "SHA-256 <code>f42ee5bd…8bf8</code> 与官方 <code>SHA256SUMS.txt</code> <b>一致</b>", "<code>sha256sum</code> 对 Release 里的 <code>SHA256SUMS.txt</code>"),
        ("解压体量（12-20）", "<b>150 MB</b>，26 个文件；GUI exe 111,961,984 B、CLI 44,176,768 B", "<code>unzip</code> + <code>du -sh</code> + <code>ls -l</code>"),
        ("CLI 自报（12-20）", "<code>craft-anything-cli 0.7.0</code>，12 个子命令（mcp / setup / doctor / uninstall / commands / capabilities / triage / report / chat / rebuild / ai / help）", "<code>--version</code> / <code>--help</code>"),
        ("<code>doctor</code>（12-20）", '<span class="ok">healthy: true</span>，<b>29 项检查</b>：外部引擎找到 <b>3/18</b>（adb / Chrome / Java）；5 个 coding agent 已装未接入；<code>mcp:self-test</code> 回「protocol 2025-06-18, <b>31 tools</b>」；No AI backend', "<code>craft-anything-cli doctor</code>，读 JSON 的 <code>checks[]</code>"),
        ("<code>capabilities</code>（12-20）", "version 0.7.0 · host windows-x86_64 · analysis_mode <b>clean-room</b> · tools <b>334</b> · toolsets <b>17</b> · engines 18（3 个 found）", "<code>craft-anything-cli capabilities</code> 读 JSON"),
        ("<code>commands</code>（12-20）", "<b>334 条</b>，17 个 toolset：native 55 / core 38 / formats 38 / projects 32 / browser 24 / adb 24 / setup 22 …；<code>needs_target</code> 57 条", "<code>craft-anything-cli commands</code> 逐条计数"),
        ("MCP 握手（12-20）", "<code>craft-anything-cli mcp</code>：<code>initialize</code> 瞬时返回，<code>tools/list</code> <b>31 个工具</b>（<code>core_target_open</code> / <code>core_evidence_show</code> …）", "stdio JSON-RPC，逐行读"),
        ("clean-room 拒绝（12-20）", '<span class="warn">triage 被拒</span>：rc=1，<code>feature_missing</code> / <code>clean_room</code>，原文「This looks inside the original (its code, files or page source), which Clean room never does.」',
         "不带 <code>--deep</code> 对一个 exe 跑 <code>triage</code>；错误里给出切换命令 <code>settings_set deep_mode true</code>"),
        ("Deep triage（12-20）", '<span class="ok">通</span>，<b>1 s</b>：PE x86_64、入口 <code>0x140029200</code>、Rust（weak）+ MSVC（strong，Rich header）、已 strip、10 个导入库',
         "<code>triage &lt;misterdownloadmanager-cli.exe&gt; --deep --project …</code>，读 JSON <code>result</code>"),
        ("Deep 概览（12-20）", "<b>708 函数</b>（678 个生成名）/ 8,382 基本块 / 9,866 交叉引用 / 44,268 指令 / <b>112 imports</b> / <b>582 strings</b> / 5 段；linker 14.51，PDB 路径 <code>misterdownloadmanager_cli.pdb</code>；35 处间接跳转未解析",
         "<code>core-overview-show &lt;同 exe&gt;</code>，原文 <code>counts</code> 与 <code>limitations</code>"),
        ("GUI 起窗（12-20）", '<span class="ok">通</span>：进程 <code>craft-anything.exe</code> 标题「Craft Anything」、<code>MainWindowHandle</code> 非零、工作集 <b>214.8 MB</b> / 私有 351.2 MB；日志：DX12，Radeon 8060S；<code>Found 8 AI option(s) on this computer</code>',
         "从便携目录直接起（<code>explorer.exe</code> 拉起 10 s 内没驻留）；6 s 后 <code>Get-Process</code>；读 <code>CraftAnythingData/desktop.log</code>"),
        ("rebuild / chat / AI", '<span class="null">—</span>', "未配置 coding agent 与 AI 后端，没跑"),
    ])
    p["s1note"] = ("→ MSI 三条失败日志、便携版下载校验、doctor、capabilities、commands、MCP、Deep triage / 概览、起窗都是本机实测；"
                   "<b>rebuild 四步流程与 AI 生成链路一条没跑</b>。")
    p["s1note2"] = "一张表看完：是什么、能干什么、值不值得装、版本与环境。"
    p["s2note"] = "团队项目，产物齐全到连 .asc 签名都有——发布工程比大多数同类稳。"
    p["features"] = [
        "<b>四步流程</b>　Study → Build → Check → Ready；中途用问题卡 / 审批卡跟你确认，不是黑盒跑完给你个结果。<span class=\"muted\">（未跑）</span>",
        "<b>两种模式</b>　Simple（选目标、说需求、按 Start，看四步进度与相似度）与 Advanced（函数表、伪 C、反汇编、调用图、证据台账、作业日志）。",
        "<b>clean room / Deep</b>　默认不读原件代码与文件，只看「访客能看到的」；Deep 才动用全部工具（含 Ghidra，如果装了）。<b>这是产品级开关，不是免责声明</b>。<span class=\"muted\">（实测：clean-room 下 triage exe 被拒，--deep 才放行）</span>",
        "<b>334 个工具</b>　native / .NET / Java / Android / Apple / Electron 与 JS / 网站 / 固件 / 抓包 / 数据库 / 游戏资源，自带解码器与反汇编器。<span class=\"muted\">（<code>commands</code> 实测 334 条 / 17 个 toolset）</span>",
        "<b>CLI 与 MCP</b>　<code>craft-anything-cli commands</code> 列全部工具、<code>mcp</code> 起 MCP 服务、<code>rebuild &lt;URL&gt; \"…\"</code> 一句话重造。<span class=\"muted\">（MCP 握手实测 31 个工具；rebuild 未跑）</span>",
        "<b>证据制输出</b>　大结果先给摘要，再用 <code>core_evidence_browse</code> 分页，每条带置信度与限制。<span class=\"muted\">（triage / 概览输出里见到 confidence / coverage / limitations 字段）</span>",
        "<b>WebAssembly</b>　引擎的一部分能在浏览器里跑，不装也能试。<span class=\"muted\">（未验）</span>",
        "<b>签名产物</b>　MSI 与 AppImage 均带 <code>.asc</code>，macOS 走公证；便携 zip 在 <code>SHA256SUMS.txt</code> 里可校验。<span class=\"muted\">（zip 哈希已对）</span>",
    ]
    p["s3note"] = "→ 功能取自 README；标「实测」的是 12-20 用便携版 CLI 跑过的。"
    p["s3note2"] = "按能力分组。装上了，但跑过的只有「看」（triage / 概览 / MCP），没跑「造」（rebuild）。"
    p["s4note"] = "→ 12-20 已装上且窗口能起，但本会话截不了桌面图；<b>仍不放「看起来像界面」的图当证据</b>，只放标明「示意」的结构图。"
    p["s4note2"] = "装上了但截不到图，所以仍只有示意图。"
    p["s5note2"] = "模块划分来自便携目录实物与 CLI 实测；没读源码。"
    p["todo"] = (["指标", "怎么量", "判据", "结果"], [
        ("提权装 MSI", "在有管理员权限的会话里跑同一份 MSI", "装完能在开始菜单启动，版本 v0.7.0", '<span class="null">—（未提权）</span>'),
        ("便携版", "换出口下 70.3 MB portable zip，解压直接跑", "不装也能起界面与 CLI", '<span class="ok">通（12-20）· 校验一致 / 150 MB / GUI 起窗</span>'),
        ("doctor", "<code>craft-anything-cli doctor</code>", "列出已登录的 coding agent 与可用引擎", '<span class="ok">通 · healthy / 29 项 / 引擎 3 of 18</span>'),
        ("clean room 一次 rebuild", "对一个简单网页跑 <code>rebuild &lt;url&gt; \"…\"</code>", "四步走完，<code>checks/</code> 里有比对记录", '<span class="null">—</span>'),
        ("Deep 模式", "对一个小 exe 切 Deep 看反汇编", "能给出函数与伪 C，并标证据", '<span class="ok">半通：triage + 概览 708 函数 / 112 导入；伪 C 未看</span>'),
        ("MCP 挂载", "<code>craft-anything-cli mcp</code> 注册给宿主", "工具出现在列表里，能调一次", '<span class="ok">半通：握手 + tools/list 31 工具；未调 tools/call</span>'),
    ])
    p["s6note2"] = "跑完一项填一格。12-20 补测把第二条整条、第三 / 五 / 六条填了一半。"
    p["s6extra"] = ('\n    <p class="source">→ 12-20 更新：装的问题解决了，便携版直接能用引擎；但「造」（rebuild）与 AI 链路仍空白——'
                    '<b>doctor 里 5 个 coding agent 全标「已装未接入」，不接 agent 它就是个高级工作台</b>。</p>')
    p["footnote"] = "2026-12-12 MSI 被权限挡回；12-20 便携版装上：doctor 健康 / MCP 31 工具 / Deep triage 708 函数"
    p["ver"] = "v0.7.0"
    p["internals"] = """
    <p><b>12-20 从便携版拿到了实物，这一节改成「实物 + 实测」。</b>源码仍未读（便携包里只有两个 exe 与许可文本），
    但目录结构、CLI 子命令、MCP 工具表与两次 Deep 调用的原文都能直接看到。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>层</th><th>来源</th><th>职责</th><th>状态</th></tr></thead>
        <tbody>
          <tr><td>引擎</td><td>便携目录 + CLI 实测</td><td>纯 Rust，自带解码器 / 反汇编器 / 反编译器；334 个工具挂在上面</td><td class="ok">已跑（Deep triage / 概览）</td></tr>
          <tr><td>桌面壳</td><td>便携目录 + 日志</td><td><code>craft-anything.exe</code> 111.96 MB；egui + DX12 绘制，窗口能起</td><td class="ok">起窗（未截图）</td></tr>
          <tr><td>CLI / MCP</td><td>CLI 实测</td><td><code>craft-anything-cli.exe</code> 44.18 MB；12 个子命令；MCP 31 工具</td><td class="ok">通</td></tr>
          <tr><td>coding agent 接入</td><td><code>doctor</code> 输出</td><td>claude_code / codex / opencode / pi / workbuddy 五个都装了但 <code>not connected</code>；skill 未安装</td><td class="warn">未接入</td></tr>
          <tr><td>项目目录</td><td>CLI 实测</td><td><code>--project X</code> 生成 <code>project.toml</code> + <code>evidence/ annotations/ journal/ unknowns/</code>（14 KB）</td><td class="ok">已实测</td></tr>
          <tr><td>便携数据目录</td><td>便携目录</td><td>next to exe 的 <code>CraftAnythingData/</code>（<code>desktop.log</code>、<code>renderer/</code>），不写 <code>%APPDATA%</code></td><td class="ok">已实测</td></tr>
          <tr><td>分发</td><td><b>本机实测</b></td><td>MSI 61,149,184 B（要管理员）· portable zip 73,708,641 B（不要）</td><td class="ok">便携版已装</td></tr>
        </tbody>
      </table>
    </div>

    <pre class="cmd"># 本机实测原文节选（2026-12-20，便携版）
&gt; craft-anything-cli triage &lt;misterdownloadmanager-cli.exe&gt;      # 不带 --deep
{"error":{"category":"missing","code":"feature_missing",
  "details":{"reason":"clean_room","tool":"core_target_open"},
  "message":"This looks inside the original (its code, files or page source), which Clean room never does.",
  "remediation":"Turn on Deep mode: … `settings_set deep_mode true`, or `--deep` on the CLI."}}

&gt; craft-anything-cli --deep triage &lt;同 exe&gt;                          # 1 s
{"architecture":"x86_64","bits":64,"format":"pe","entry_point":"0x140029200",
 "stripped":true,"kind":"executable","toolchain_hints":[Rust weak, MSVC strong], …}

&gt; craft-anything-cli --deep core-overview-show &lt;同 exe&gt;
counts: functions 708 (generated names 678) · basic_blocks 8382 · xrefs 9866
        instructions 44268 · imports 112 · strings 582 · sections 5
info:   linker 14.51 · pdb_path misterdownloadmanager_cli.pdb
limits: 35 indirect jumps unresolved; no local symbols</pre>

    <div class="pit">
      <h3>12-20 更正：卡点不在程序，在安装路线</h3>
      <p>① 12-12 的 MSI 三种装法全失败（<code>/qn</code> 1925→1603；加 <code>MSIINSTALLPERUSER</code> 仍 1603；<code>/a</code> 1606→1603）——结论不变：<b>MSI 要管理员</b>。
      ② 12-20 换 portable zip 后一次装成：校验一致、解压 150 MB、直接跑，<b>不要管理员、不写 %APPDATA%</b>。
      <b>所以这一页从「未装成」改成「已装」，但 MSI 那条路仍然没走通。</b></p>
      <p>③ <code>explorer.exe</code> 拉起 GUI 10 s 内没驻留；<b>从便携目录当工作目录直接起才驻留</b>（进程、窗口标题、句柄都读到了）。
      ④ 没配 AI 后端与 coding agent：doctor 里五个 agent 全部 <code>installed but not connected</code>、<code>No AI backend is set up</code>，
      8 个「AI option」是它在本机探到的候选（Chrome 在、adb 在、Java 在，其余缺）——<b>「看」能用，「造」还差接人</b>。</p>
    </div>

    <div class="caliber">
      <div>
        <h4>为什么 clean room 值得单独说</h4>
        <p>大多数「照着做一个」的工具默认就去读源码。它把「不看」做成了默认档，并把「想看得按这里」写进拒绝信息里。本机实测了这条拒绝：<b>连打开 exe 都不让</b>，得显式加 <code>--deep</code>。对使用者是护栏，对作者是产品立场。</p>
      </div>
      <div>
        <h4>为什么 12-20 还留一页「未验」</h4>
        <p>装上只证明「引擎能跑」；<b>rebuild 全流程、AI 生成、clean-room 网页研究一条没跑</b>。把装成写实、把没跑的留空——比从「未装成」直接翻成「很好用」诚实。</p>
      </div>
    </div>
"""


# ---------------------------------------------------------------- AnyModelBot
def _anymodelbot(p):
    p["title"] = "AnyModelBot v0.1.54 · 本机跑的 AI 机器人团队 · 开源项目试用 · image-gen-lab"
    p["desc"] = ("AnyModelBot v0.1.54 试用记录：Electron 桌面应用，本机跑一支有工作区、记忆和三档权限的 AI 机器人团队。"
                 "本机 12-12 192.8 MB 安装包下载两次中止；2026-12-20 补下完成：SHA-256 与官方一致，/S 静默装完 11.2 s（rc=0），"
                 "落盘 638 MB / 138 文件，窗口能起（标题 AnyModelBot，主进程 226 MB），本地控制台 127.0.0.1:3600 无令牌 401；"
                 "模型接入、权限审批、后台任务与工具循环未跑。")
    p["badges"] = ('<span class="badge ok">已装 · 静默 11.2 s</span> '
                   '<span class="badge ok">窗口已起 · 控制台要令牌</span> '
                   '<span class="badge warn">模型 / 审批 / 工具循环未跑</span>')
    p["lede"] = ("它不是聊天窗口，是<b>一支能动手的机器人团队</b>：每个机器人有人设、模型、工作区、记忆，能读写文件、在沙箱里跑命令、操作你的电脑（Cua 驱动）、"
                 "在后台跑长任务，还能加进群聊互相交接。模型这一层要么登录 Modelflare 按量付费，要么填自己的 OpenAI / Anthropic / DeepSeek 等官方 Key。"
                 "<b>12-12 没下完；12-20 下完并装上了 0.1.54</b>：静默 11.2 s、窗口起来了、控制台无令牌被拒；"
                 "但<b>没配任何模型、没点过一次审批</b>——「机器人团队」的部分仍是文档，不是实测。")
    p["chips"] = ["程序 · Electron 桌面", "安装包 202.2 MB → 638 MB", "Electron 44.7.0 · Node 24.21.0",
                  "MIT · 5,390+ stars", "静默 11.2 s · 窗口已起", "控制台 401 · 模型未接线"]
    p["marker"] = ("<b>12-20 补测：下完、装上、窗口起来了；模型那半截还没动。</b>　"
                   "2026-12-12 两次下载在 ~80 MB 中止（~40 KB/s）；12-20 链路恢复到 150–235 KB/s 后，"
                   "1 小时左右下完当前版 <code>anymodel-bot-0.1.54-win-x64.exe</code>（<b>202,190,614 B</b>），"
                   "SHA-256 <code>40796e29…fe64</code> 与官方 <code>SHA256SUMS</code> 一致；"
                   "<code>/S</code> 静默安装 <b>exit=0 / 11.2 s</b>，装到 <code>%LOCALAPPDATA%\\Programs\\anymodel bot</code>，<b>638 MB / 138 文件</b>"
                   "（exe 246,507,008 B，<code>app.asar</code> 75.7 MB，<code>resources/</code> 带 <code>cua-driver</code>、<code>dsh</code>、<code>magpie</code>、<code>yuque-mcp</code>）。"
                   "拉起后 <b>4 个进程</b>，主窗口标题「AnyModelBot」（句柄非零，工作集 226.1 MB）；"
                   "日志：<code>electron 44.7.0 / node 24.21.0</code>、自动创建默认机器人 <code>default</code>、管理界面在 <code>127.0.0.1:3600</code>；"
                   "无令牌访问 3600 四条路径全回 <b>401「需要访问令牌：打开 /?token=&lt;令牌&gt;」</b>。"
                   "另见它启动时因本机没有 PowerShell 7 自动在后台装 <code>7.6.9-x64</code>（109.6 MB）。")
    p["spec"] = [
        ("分类", "程序 · 个人 AI agent 桌面端（Electron）。带<b>工具循环</b>：文件读写、沙箱执行、电脑操作、生图生视频，所以它既是客户端，也是一个 agent 运行时。"),
        ("形态", "Windows / macOS 安装包 + Linux AppImage，另有 Docker 镜像与「源码跑」两条路（<code>npm install &amp;&amp; npm run setup &amp;&amp; npm start</code>，本地控制台在 <code>127.0.0.1:3600</code>）。本机实测：Windows x64 安装包 202,190,614 B，<code>/S</code> 静默装到 <code>%LOCALAPPDATA%\\Programs\\anymodel bot</code>，不要管理员。"),
        ("一句话", "在自己电脑上养一支机器人团队：各自有工作区和记忆，按量付费，能用微信 / 飞书找你。"),
        ("核心功能", "多机器人（人设 / 模型 / 工作区 / 头像各自独立）· 三档权限（只读 / 工作区 / 完全）· 技能库（挑、装、把做对的事「存成技能」、导出 ZIP）· 审批卡（写工作区外必须先问）· 群聊与机器人互发消息 · 后台任务与规则（「每天早上 8 点查 X」，默认 22:00–08:00 免打扰、每日条数上限）· 电脑操作（Cua 驱动）· 生图生视频 · 记忆（「关于我」全局 + 机器人各自 Markdown）· 聊天渠道（微信 / 飞书 / Telegram / Slack / Discord / WhatsApp）· 内置连接器（飞书、腾讯文档、GitHub、Notion 等）+ 自定义 MCP · PDF / Word / Excel 读写 · 预算与用量。"),
        ("使用建议", "先想清楚你要的是「一个更顺手的聊天窗」还是「一群会动手的机器人」——<b>后者的门槛不在装，在于给每个机器人定边界</b>：权限给到「工作区」就够用，别一上来给完全权限。模型这层如果不想绑 Modelflare，就在设置里填自己的官方 Key（生图生视频只能走 Modelflare）。"),
        ("点评", "<b>（12-20 补测：装上了、窗口起来了、控制台鉴权也验了；机器人本体仍是 README 描述。）</b>"
                "设计上最值得看的是<b>把「审批」做成一等公民</b>：写工作区以外、删文件夹、对外发送，都会停下来等你点；连「重启前没处理完的消息」都会在下次启动时说明而不是偷偷重做——<b>这类细节决定了 agent 能不能长期开在后台</b>。<br>"
                "另一处是<b>预算单位化</b>：任务默认 1 美元、规则每次 0.1 美元 / 每月 3 美元，快用完就停下问。把「花多少钱」写进产品而不是写进文档，是这类工具少见的克制。<br>"
                "实测看到的两条小事实：① <b>控制台默认不是裸奔的</b>——对 <code>127.0.0.1:3600</code> 发 4 条无令牌请求全 401，回「需要访问令牌：打开 /?token=&lt;令牌&gt;」，符合 README「需令牌才能进」；"
                "② 它自己带一套运行环境补齐逻辑：发现本机没 PowerShell 7 就后台拉 109.6 MB 的 7.6.9-x64 进 <code>%LOCALAPPDATA%\\AnyModelBot\\pwsh</code>，<b>不 pip/npm 污染系统</b>，但也意味着首次启动会吃带宽。<br>"
                "风险仍明显：<b>它把模型、支付、渠道都绑在自己的生态里</b>（Modelflare 账户、微信扫码、内置连接器），自托管程度不如纯开源 agent。"),
        ("版本号", "<b>v0.1.54</b>（2026-12-13 的 Release；本页 12-12 初稿时最新是 0.1.53，12-20 补测直接下了 0.1.54）；日志自报 <code>anymodel bot 0.1.54</code>、Electron 44.7.0、Node 24.21.0。"),
        ("语言与体量", "TypeScript（Electron + 前端），内置网关部分用 Go。仓库 157,712 KB（约 154 MB）；Windows x64 安装包 <b>202,190,614 B（192.8 MiB）</b>；本机装完 <b>638 MB / 138 文件</b>（exe 246.5 MB、<code>app.asar</code> 75.7 MB、<code>resources/dsh/dsh.asar</code> 80.2 MB、<code>cua-driver.exe</code> 38.6 MB）。"),
        ("许可证", "MIT。"),
        ("平台", "Windows x64 / arm64 · macOS（Apple 芯片与 Intel，已签名并公证）· Linux x64 / arm64 AppImage · Docker。本机是 Windows x64。"),
        ("前置条件", "安装包自带运行时；真正要用还需要<b>一个模型来源</b>：Modelflare 账户（按量付费）或自己的官方 API Key。想做视频还要本机 Python 3.10+ 与 FFmpeg。源码构建需 Node 22.13+ 与 Go 1.26.8+。"),
        ("社区数据", "5,390 stars · 建仓 2026-10-27 · 最近推送 2026-12-09（2026-12-12 口径）。比同期几个「本地 agent」涨得慢一些，<b>和它绑生态、包体大有关</b>。"),
        ("测试时间", "2026-12-12 16:14–16:42 首次下载中止；补测 2026-12-20 10:52–10:54（UTC+8）安装、起窗、探控制台"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 装到 <code>%LOCALAPPDATA%\\Programs\\anymodel bot</code> · 未登录 Modelflare、未填任何 API Key、未建渠道"),
        ("结论", '<span class="badge ok">已装 · 窗口已起 · 控制台无令牌 401</span>　<span class="badge warn">模型 / 工具循环 / 审批未跑</span>　—— 装的问题解决了；「机器人团队」那部分还只有文档。'),
    ]
    p["measure"] = (["本机实测（2026-12-12 尝试；12-20 补测）", "数值", "怎么量的"], [
        ("安装包（12-20）", "<b>202,190,614 B</b>（<code>anymodel-bot-0.1.54-win-x64.exe</code>）", "GitHub Releases 元信息 <code>size</code>；12-20 链路 150–235 KB/s 下完"),
        ("安装包校验（12-20）", "SHA-256 <code>40796e29…fe64</code> 与官方 <code>SHA256SUMS</code> <b>一致</b>", "<code>sha256sum</code> 对 Release 里的 <code>SHA256SUMS</code>"),
        ("静默安装（12-20）", '<span class="ok">exit=0 / 11.2 s</span>（<code>/S</code>），落盘 <b>638 MB / 138 文件</b>', "PowerShell <code>Start-Process -Wait -PassThru</code> 计时；装到 <code>%LOCALAPPDATA%\\Programs\\anymodel bot</code>"),
        ("装后目录（12-20）", "exe 246,507,008 B · <code>app.asar</code> 75.7 MB · <code>dsh.asar</code> 80.2 MB · <code>cua-driver.exe</code> 38.6 MB；<code>Uninstall anymodel bot.exe</code> 在场", "<code>ls -l</code> / <code>du -sh</code>"),
        ("启动（12-20）", '<span class="ok">窗口起</span>：4 个进程（含 GPU/renderer），主窗口标题「AnyModelBot」、<code>MainWindowHandle</code> 非零、工作集 <b>226.1 MB</b>；其余 173.7 / 145.3 / 69.9 MB', "<code>explorer.exe</code> 拉起 12 s 后 <code>Get-Process</code>"),
        ("启动日志（12-20）", "electron <b>44.7.0</b> / node <b>24.21.0</b> / win32 x64；<code>created default bot default</code>；<code>UI: http://127.0.0.1:3600/</code>；<code>magpie</code> 起在 63372/63373；<b>缺 PowerShell 7 → 后台装 7.6.9-x64（109,620,855 B）</b>", "读 <code>%APPDATA%\\anymodel bot\\data\\logs\\app.log</code> 与 <code>startup-*.log</code>"),
        ("本地控制台（12-20）", '<span class="ok">无令牌被拒</span>：<code>/</code>、<code>/api</code>、<code>/health</code>、<code>/api/health</code> 全回 <b>401</b>，正文「需要访问令牌：打开 /?token=&lt;令牌&gt;」（44 B）', "curl 四个路径；监听 <code>127.0.0.1:3600</code> 归主进程 PID"),
        ("数据落盘（12-20）", "<code>%APPDATA%\\anymodel bot\\data\\</code>：<code>anymodel.db</code>（SQLite，1.2 MB WAL）、<code>anymodel.lock</code>、<code>logs/</code>、<code>memory/about-me.json</code>、<code>magpie/keys.json</code>", "列目录 + 读 json"),
        ("模型接入 / 审批 / 工具循环", '<span class="null">—</span>', "未登录、未填 Key，未点过审批卡"),
    ])
    p["s1note"] = ("→ 12-20 的下载、校验、安装、体积、启动、日志、控制台 401 都是本机实测；"
                   "<b>没填模型、没发过一条消息</b>——功能表仍按 README 写。")
    p["s1note2"] = "一张表看完：是什么、能干什么、值不值得装、版本与环境。"
    p["s2note"] = "团队账号 + 自家模型网关，是一个「产品 + 平台」的组合。"
    p["features"] = [
        "<b>多机器人</b>　需要几个建几个，人设是一段话、模板只是起点；每个机器人独立的工作区、记忆与预算。<span class=\"muted\">（启动日志见自动建出 <code>default</code> 机器人）</span>",
        "<b>三档权限</b>　只读 / 工作区（默认，写到外面要审批）/ 完全权限（仍会在删整个文件夹前问）。",
        "<b>技能库</b>　从库里挑、发 GitHub 链接让机器人自己装、导入含 <code>SKILL.md</code> 的 ZIP；把做对的事「存成技能」并可导出。",
        "<b>后台任务与规则</b>　「后台做」开一个任务；定时规则带预算与「先观察」模式（只记会说什么，不发消息）。",
        "<b>电脑操作</b>　内置 Cua 驱动，点击与输入可逐次审批；读屏不需要审批。<span class=\"muted\">（安装目录里看到 <code>cua-driver.exe</code> 38.6 MB）</span>",
        "<b>生图 / 生视频</b>　直接生成，预计花费超 0.5 美元才先问你。",
        "<b>记忆</b>　全局「关于我」+ 每个机器人各自的 Markdown；像密码 / 密钥的内容不记。<span class=\"muted\">（看到 <code>memory/about-me.json</code>）</span>",
        "<b>多聊天渠道</b>　微信扫码、飞书（流式卡片）、Telegram / Slack / Discord（填 token）、WhatsApp（扫码，非官方接口）。",
        "<b>连接器与 MCP</b>　内置飞书、腾讯文档、钉钉、高德、语雀、Notion、GitHub、Linear、Atlassian、Canva；可加自定义 MCP，写入先问、删除必问。<span class=\"muted\">（<code>resources/</code> 里见到 <code>yuque-mcp</code>）</span>",
        "<b>预算</b>　任务默认 1 美元、规则每次 0.1 / 每月 3 美元，快用完停下问。",
        "<b>本地控制台</b>　<code>127.0.0.1:3600</code> 要访问令牌。<span class=\"muted\">（实测：无令牌 401，正文给 <code>/?token=</code> 入口）</span>",
    ]
    p["s3note"] = "→ 大部分仍是 README 的作者自述；标「实测」/「看到」的是 12-20 在安装目录与日志里直接看到的。"
    p["s3note2"] = "按能力分组。装了能看到的已标；没配模型，功能没一条真跑过。"
    p["s4note"] = "→ 12-20 已装上且窗口能起，但本会话截不了桌面图；<b>这张仍按文档画的结构示意，不冒充界面</b>。"
    p["s4note2"] = "窗口起了但截不到图，所以仍只有示意图。"
    p["s5note2"] = "12-20 按安装目录与启动日志补了实物；功能层仍按 README。"
    p["todo"] = (["指标", "怎么量", "判据", "结果"], [
        ("换出口重下", "在能跑满带宽的环境下拿 <code>win-x64.exe</code> + <code>SHA256SUMS</code>", "哈希一致，安装完成", '<span class="ok">通（12-20）· 202,190,614 B / SHA-256 一致</span>'),
        ("静默安装与体积", "<code>/S</code> 或等价方式安装，量装后目录", "记录耗时、装后体积", '<span class="ok">通 · exit=0 / 11.2 s / 638 MB · 138 文件</span>'),
        ("不绑 Modelflare 能否用", "只填一个 OpenAI 兼容端点（本机 Ollama :11434）", "能建机器人并完成一轮工具调用", '<span class="null">—</span>'),
        ("权限与审批", "让机器人写工作区外的文件", "弹审批卡，拒绝后不落盘", '<span class="null">—</span>'),
        ("后台任务与预算", "建一条 0.1 美元预算的规则", "到点执行，超预算停下问", '<span class="null">—</span>'),
        ("本地控制台", "访问 <code>127.0.0.1:3600</code>", "需令牌才能进，无令牌被拒", '<span class="ok">通 · 无令牌 401（4 条路径全拒）</span>'),
        ("窗口与进程", "启动 <code>anymodel bot.exe</code>", "窗口出现、进程数正常", '<span class="ok">通 · 标题 AnyModelBot · 4 进程 · 主进程 226 MB</span>'),
    ])
    p["s6note2"] = "跑完一项填一格。12-20 填了第一、二、六、七条；中间那四条要模型接线后才能跑。"
    p["s6extra"] = ('\n    <p class="source">→ 12-20 更新：前两条（重下 + 静默装）已通，页首 badge 从「未装成」改成「已装」。'
                    '<b>真正的能力题一条没答</b>——「不绑 Modelflare 能不能用」「审批卡拦不拦得住」还是空的。</p>')
    p["footnote"] = "2026-12-12 下载中止；12-20 重下 202,190,614 B 装成：静默 11.2 s / 638 MB / 窗口起 / 控制台 401"
    p["ver"] = "v0.1.54"
    p["internals"] = """
    <p><b>12-20 装上了，这一节从「空白」补成「安装目录 + 启动日志看到的实物」。</b>源码仍未读（<code>app.asar</code> 只搜过字符串），
    机器人运行时内部怎么跑还是不展开——那部分要等接上模型再说。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>层</th><th>来源</th><th>内容</th><th>状态</th></tr></thead>
        <tbody>
          <tr><td>桌面壳</td><td>日志</td><td>Electron 44.7.0 / Node 24.21.0；关闭窗口进托盘；4 个进程；主窗口 226 MB</td><td class="ok">实测</td></tr>
          <tr><td>运行时</td><td>安装目录</td><td><code>resources/dsh/dsh.asar</code>（80.2 MB）——基于 DeepSeek Harness 的 agent 运行时；<code>resources/magpie</code> 起本地网关 63372 与 web 63373</td><td class="warn">见到实物，未跑</td></tr>
          <tr><td>模型接入</td><td>README</td><td>Modelflare 账户，或用户自己的官方 Key；三个 API 域名可切换；生图生视频只走 Modelflare</td><td class="null">未验</td></tr>
          <tr><td>电脑操作</td><td>安装目录</td><td><code>resources/cua-driver/cua-driver.exe</code>（38.6 MB）</td><td class="null">未验</td></tr>
          <tr><td>数据落盘</td><td>实测</td><td><code>%APPDATA%\\anymodel bot\\data\\</code>：<code>anymodel.db</code>（SQLite）、<code>logs/</code>、<code>memory/about-me.json</code>、<code>magpie/keys.json</code>（webKey / gatewayKey）</td><td class="ok">实测</td></tr>
          <tr><td>运行环境自举</td><td>日志</td><td>缺 PowerShell 7 → 后台装 <code>7.6.9-x64</code>（109,620,855 B）到 <code>%LOCALAPPDATA%\\AnyModelBot\\pwsh</code></td><td class="ok">实测（见到在下载）</td></tr>
          <tr><td>分发</td><td>实测</td><td>202,190,614 B 单文件安装包；<code>/S</code> 静默 11.2 s；装完 638 MB / 138 文件</td><td class="ok">已装</td></tr>
        </tbody>
      </table>
    </div>

    <pre class="cmd"># 本机启动日志原文节选（2026-12-20 10:53）
[app] anymodel bot 0.1.54 starting {"electron":"44.7.0","node":"24.21.0","gateway":"managed","agent":"dsh"}
[magpie] magpie running: gateway 127.0.0.1:63372, web 127.0.0.1:63373
[app] created default bot default {"feishuAppId":"(未配置)"}
[web] UI: http://127.0.0.1:3600/
[pwsh] no working PowerShell 7; installing the app-managed copy … {"version":"7.6.9","total":109620855}

$ curl -s -o - -w " %{http_code}" http://127.0.0.1:3600/api/health
需要访问令牌：打开 /?token=&lt;令牌&gt; 401</pre>

    <div class="pit">
      <h3>12-20 更正：从「没装成」到「装上」</h3>
      <p>① 12-12 卡的是<b>链路上的包太大</b>（192.8 MB，40 KB/s 下到 80 MB）；12-20 链路 150–235 KB/s，一小时内下完并校验一致——<b>不是包的问题，也不是机器的问题</b>。
      ② 安装 <code>/S</code> 只要 11.2 s、退出码 0，不需要管理员；装完 638 MB，比安装包大一倍多（Electron 运行时 + asar）。
      ③ 控制台确实要令牌：四条路径无令牌全是 401——不过<b>令牌怎么拿到（界面里显示？）本会话没点界面，没拿到，也就没进管理页</b>。
      ④ 第一次启动就会后台下载 109.6 MB 的 PowerShell 7——<b>这是启动成本的一部分</b>，README 没强调。</p>
    </div>

    <div class="caliber">
      <div>
        <h4>为什么从「没装成」也要写起</h4>
        <p>12-12 那版记录的价值在「包体大小 + 链路速率 + 失败点」；12-20 补测证明换条链路就能装成。<b>两个状态都留着，下一个人知道失败是暂时的还是结构性的。</b></p>
      </div>
      <div>
        <h4>它的定位与本站的关系</h4>
        <p>它和 <a href="harness.html">harness 测试</a> 里那几家是同一类东西（跑同一个模型换壳），区别是它<b>自带渠道与计费</b>。真要横向比 agent 能力，下一步是把它接到本机 Ollama 端点跑一轮工具调用。</p>
      </div>
    </div>
"""


# ---------------------------------------------------------------- Captae
def _captae(p):
    p["title"] = "Captae v0.5.0 · 本地媒体下载器与素材库 · 开源项目试用 · image-gen-lab"
    p["desc"] = ("Captae v0.5.0 试用记录：Rust + Tauri 的本地媒体下载器与素材库，打包 yt-dlp / aria2 / ffmpeg / deno，带浏览器插件与 MCP 服务。"
                 "本机 12-12 卡在 155.4 MiB 的安装包（链路 30 KB/s）；12-20 链路恢复后下完 162,896,375 B，SHA-256 与官方一致，"
                 "/S 静默 14.8 s 装到 %LOCALAPPDATA%\\Captae（522 MB / 282 文件）；probe 33 ms、download（aria2）0.95 s 入库且哈希一致、"
                 "--section 切段 0.55 s、MCP 握手 14 工具并真调 library_query 与 convert 转 MP3，桌面端窗口能起；真实视频站、字幕转写与 DRM 拒绝仍未跑。")
    p["badges"] = ('<span class="badge ok">已装 · 静默 14.8 s</span> '
                   '<span class="badge ok">CLI / MCP 实测 · GUI 起窗</span> '
                   '<span class="badge warn">真实站点 / 字幕 / DRM 未跑</span>')
    p["lede"] = ("它的定位不是「再写一个下载器」，是<b>把「下回来的东西怎么用」接上</b>：下完自动入库，按字幕里的一句话搜到第几秒，剪出这一句、把几句拼成一段、烧双语字幕，"
                 "再整套通过 MCP 交给 AI 助手。所有文件、素材和登录状态只留在本机。"
                 "<b>12-12 卡在 155.4 MiB 的包；12-20 下完并装上了 0.5.0</b>：静默 14.8 s、本地直链下载入库、切段、MCP 调工具都通了；"
                 "但<b>真实视频站、字幕转写与 DRM 拒绝还没验</b>，素材库最值钱的那半截仍只有文档。")
    p["chips"] = ["程序 · 本地媒体库", "Rust + Tauri · AGPL-3.0", "安装包 162.9 MB → 522 MB",
                  "2,393 stars · 建仓 16 天", "CLI / MCP 实测 · 14 工具", "真实站点 / 字幕未跑"]
    p["marker"] = ("<b>12-12 卡在包大小；12-20 下完、装上、真跑了一遍下载与 MCP。</b>　"
                   "2026-12-12：Windows x64 <code>-setup.exe</code> 是 <b>155.4 MiB</b>（162,896,375 B），当时链路约 30 KB/s，外推 88 分钟，三条公共代理全超时。"
                   "2026-12-20 10:55–11:01（UTC+8）：链路恢复到 150–235 KB/s，续传下完（中途一次 CONNECT 502 中断，续传补齐），"
                   "SHA-256 <code>e6b253b4…3db1</code> 与官方 <code>SHA256SUMS.txt</code> 一致；<code>/S</code> 静默安装 <b>exit=0 / 14.8 s</b>，"
                   "装到 <code>%LOCALAPPDATA%\\Captae</code>，<b>522 MB / 282 文件</b>（刚装完 274 文件），不要管理员。"
                   "<code>captae.exe</code> 报 <code>Captae 0.5.0</code>；<code>engine --health</code> 报 yt-dlp 2026.10.26 bundled、deno 2.9.8、rc=0。"
                   "拿它自带的 ffmpeg 生成 2 s 测试片起本地 HTTP 服务：<code>probe</code> 33 ms、<code>download</code> <b>0.95 s / aria2</b> 入库、"
                   "SHA-256 与源一致；<code>--section 0:00.5-0:01.5</code> 0.55 s 切出 37,808 B。"
                   "<code>mcp --stdio</code> 握手列 <b>14 个工具</b>，实调 <code>library_query</code>（27 ms）与 <code>convert</code> 转 MP3（199 ms，10,942 B）。"
                   "桌面端 <code>captae-desktop.exe</code> 进程与窗口能起（标题 <code>app.captae.desktop-siw</code>，工作集 23.4 MB）；"
                   "<b>没跑</b>：B 站 / YouTube 等真实站点下载、字幕转写、按字幕搜、DRM 拒绝、浏览器插件。")
    p["spec"] = [
        ("分类", "程序 · 本地媒体下载器 + 素材库（Tauri 桌面应用，带浏览器插件与 MCP 服务）。<b>不是纯 CLI</b>，也不在云端跑：文件与登录状态都在本机。"),
        ("形态", "各平台原生安装包：Windows <code>x64-setup.exe</code>（<b>162,896,375 B</b>）、macOS <code>.dmg</code>（151.3 MB，Apple Silicon）、Linux <code>.deb</code>（246.0 MB）与 <code>.AppImage</code>（353.6 MB）。"
                 "本机装上在 <code>%LOCALAPPDATA%\\Captae</code>：<b>522 MB</b>，带 <code>captae.exe</code>（CLI，21.6 MB）、<code>captae-desktop.exe</code>（41.9 MB）、"
                 "<code>yt-dlp/</code>、<code>aria2c.exe</code>（5.6 MB）、<code>ffmpeg.exe</code>（166.0 MB）、<code>deno.exe</code>（98.1 MB）与 <code>extension/</code>——装完不用另配环境。"),
        ("一句话", "粘一个链接（或点插件上的下载按钮），它挑清晰度、下回来、存成好用的文件、入素材库，还能按字幕里的原话检索与剪辑。"),
        ("核心功能", "网页视频与音频下载（YouTube / B 站 / X / 抖音 / Instagram 等，网页交给 yt-dlp）· M3U8 与直链 · <b>只下一段</b>（填 <code>1:23-4:56</code>，可选逐帧精确）· <b>录直播</b>（从现在开始录、随时停止并保存）· 要登录的站点在自带窗口登录或用插件带 cookie · 素材库（按标题 / 标签 / 字幕原话搜，命中处给到第几秒，可剪、拼、换音轨、转码、烧双语字幕，显卡加速）· 本机语音转文字（faster-whisper）· 订阅频道与播客（6 小时一查，可只提醒或自动下）· 浏览器插件（含小红书图文、X 图片帖原图）· 存网页 / 复刻整站（最多 30 页，断网可回放）· MCP 服务供 Claude / Cursor 调用 · 8 种界面语言。"),
        ("使用建议", "按「先下一条、再谈素材库」的顺序用：第一步只验一件事——粘一条 B 站链接能不能挑清晰度下回来；第二步再让它转字幕、按字幕搜。<b>别一上手就开 AI 分类和整站复刻</b>，那两个是最吃模型额度与磁盘的模块。要下会员内容前先看清它的边界：<b>它明确拒绝 DRM</b>（Netflix / Disney+ / Spotify / 各家 VIP 内容），认出来就说不能下，不尝试绕过。"),
        ("点评", "<b>（12-20 补测：安装、CLI、本地下载 / 切段、MCP 握手与两次调用、起窗；真实站点、字幕、DRM 未跑。）</b>"
                 "值得记的有三点：①<b>它把「下载」当中间步骤而不是终点</b>——素材库、字幕检索、剪辑、发给 AI 都长在下载后面，这是和一堆 yt-dlp 套壳最本质的区别；"
                 "②<b>失败原因分类是这个品类里最缺的东西</b>：要登录、要验证、地区限制、被网络拦截、已删除、受 DRM 保护，各有说法与下一步按钮，而不是一句「失败」；"
                 "③MCP 与 Skill 是同一套能力的第二个入口，AI 助手能直接让它下、找素材、转文字——实测 <code>mcp --stdio</code> 列 14 个工具，真调 <code>library_query</code> 与 <code>convert</code> 都回了结果。<br>"
                 "实测还看到：下载走的是 <b>aria2</b>（<code>engine: aria2</code>，0.95 s 下完 47 KB 测试片）；<code>--section</code> 文件名里的逗号与小数写法很怪（<code>clip (2) 0.00,5-0.01,5.mp4</code>），且默认按关键帧切，2 s 的片子切 0.5–1.5 s 得到 1.533 s——<b>快但边界不准</b>，要准得加 <code>--precise</code>（未试）。"
                 "<br>要留神两处：<b>体积</b>（安装包 155.4 MiB，慢链路上就是装不上）；<b>微信视频号</b>那条路借腾讯元宝解析，README 自己写了「元宝账号有被封的先例」，建议用小号——这是作者少见的主动示警，值得当真。"),
        ("版本号", "<b>v0.5.0</b>，2026-12-02 18:21 UTC 发布（最新 Release）；仓库最近推送 2026-12-03。建仓 2026-11-26，<b>16 天</b>。CLI 自报 <code>Captae 0.5.0</code>。"),
        ("语言与体量", "Rust（Tauri v2 壳）。仓库 14,913 KB（约 14.6 MB）。<b>安装包 162,896,375 B（155.4 MiB）</b>，装完 <b>522 MB / 282 文件</b>；"
                       "大头是打进去的运行时：<code>ffmpeg.exe</code> 165,984,256 B、<code>deno.exe</code> 98,081,568 B、<code>captae-desktop.exe</code> 41,910,784 B、<code>captae.exe</code> 21,630,976 B、<code>aria2c.exe</code> 5,649,408 B。"
                       "Release 里另附 <code>source-aria2-1.37.0.tar.xz</code>（1.6 MB）以符合 GPL 的源码提供义务。"),
        ("许可证", "AGPL-3.0。改了自己部署或分发要开源；商用前先读这一条，不是 MIT 那种随手可用。"),
        ("平台", "macOS 12+（Apple Silicon）· Windows 10 / 11（x64）· Linux（x86_64，deb 与 AppImage）。本机是 Windows 11 x64，对应的产物就是那个 155.4 MiB 的 setup。"),
        ("前置条件", "装包即用，<b>不需要另装 yt-dlp / ffmpeg</b>（都打进去了）；<code>/S</code> 静默装到用户目录，<b>不要管理员</b>。要连接 AI 助手才需要 MCP 客户端；要复刻成可改工程需要另装 <a href=\"https://github.com/yetone/magpie\">magpie</a>。"),
        ("社区数据", "2,393 stars · 288 forks · 建仓 2026-11-26 · 最近推送 2026-12-03（2026-12-12 16:10 UTC+8 查得）。<b>16 天 2.4 千星</b>，在 Trendshift 的 Rust 日榜上挂了徽标。"),
        ("测试时间", "产物与文档核对：2026-12-12 17:00（UTC+8）；补测 2026-12-20 10:55–11:01（UTC+8）：下载校验、静默安装、CLI / MCP / 下载 / 切段 / 转码 / 起窗"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · <code>/S</code> 装到 <code>%LOCALAPPDATA%\\Captae</code> · 测试源为自带 ffmpeg 生成的 2 s 320×240 mp4（本地 HTTP 18902）· 未登录任何视频站、未装浏览器插件"),
        ("结论", '<span class="badge ok">已装 · CLI / MCP / 下载入库实测</span>　<span class="badge warn">真实站点 / 字幕 / DRM 未跑</span>　—— 安装包不再是墙；最值钱的「按字幕搜」还没验。'),
    ]
    p["measure"] = (["本机实测（2026-12-12 核对；12-20 补测）", "数值", "怎么量的"], [
        ("Windows 安装包（12-12）", "<b>162,896,375 B</b>（155.4 MiB），当日链路约 30 KB/s，估 88 分钟未下", "GitHub API 读 <code>releases/latest</code> 的 asset size"),
        ("三条公共代理（12-12）", '<span class="warn">均失败</span>：40 s 内无任何响应', "<code>ghproxy.net</code> / <code>gh-proxy.com</code> / <code>ghfast.top</code> 各发一次 4 MB 范围请求，全部超时"),
        ("下完与校验（12-20）", '<span class="ok">通</span>：<b>162,896,375 B</b> 续传下完（中途 CONNECT 502 一次），SHA-256 <code>e6b253b4…3db1</code> 与官方 <code>SHA256SUMS.txt</code> <b>一致</b>',
         "GitHub API 资产端点 <code>curl -C -</code> 循环续传；<code>sha256sum</code> 比对"),
        ("静默安装（12-20）", '<span class="ok">exit=0 / 14.8 s</span>（<code>/S</code>）；落盘 <b>522 MB / 282 文件</b>（刚装完 274）', "安装器计时；<code>du -sh</code> 与 <code>find -type f | wc -l</code>；装到 <code>%LOCALAPPDATA%\\Captae</code>，不要管理员"),
        ("装后目录（12-20）", "<code>captae.exe</code> 21,630,976 B · <code>captae-desktop.exe</code> 41,910,784 B · <code>ffmpeg.exe</code> 165,984,256 B · <code>deno.exe</code> 98,081,568 B · <code>aria2c.exe</code> 5,649,408 B；另有 <code>yt-dlp/</code>、<code>extension/</code>、<code>uninstall.exe</code>", "<code>ls -l</code> 与目录清单"),
        ("官网可达性（12-12）", "HTTP 200（<code>captae.app</code>）", "<code>curl -o /dev/null -w %{http_code}</code>"),
        ("CLI 用法（12-20）", "<code>Captae 0.5.0</code>；<code>--version</code> 不认（回「不认识的命令」+ 用法）；子命令 <b>mcp --stdio / native-host / install-native-host / probe / download / update / engine / query / cues / status</b>；退出码 0 成功 / 1 失败 / 2 用法 / 3 要选条目", "<code>captae.exe --help</code> 与 <code>help download</code>"),
        ("<code>engine --health</code>（12-20）", '<span class="ok">rc=0</span>：yt-dlp <b>2026.10.26</b>（bundled，autoUpdate true），JS 运行时 deno（bundled），控制台印「体检完成，不用退回」', "<code>captae engine --health --json</code> 读 JSON"),
        ("<code>status</code>（12-20）", "AI 助手访问：<b>开</b> · 高级模式：关 · 自动更新下载引擎：开；ffmpeg <code>n9.0.2-39-g7adfbe40dc-20261031</code>、aria2 <b>1.37.0</b>、deno <b>2.9.8</b>；代理 <code>127.0.0.1:50922</code>（system）", "<code>captae status</code> 逐行"),
        ("<code>probe</code>（12-20）", '<span class="ok">通</span>：本地 2 s mp4 <b>33 ms</b>（kind=file, size 47,216）；公网 MDN flower.mp4 <b>675 ms</b>（size 1,128,375）', "<code>captae probe &lt;url&gt; --json</code>"),
        ("<code>download</code>（12-20）", '<span class="ok">通</span>：<b>0.95 s</b>（引擎 772 ms），<code>engine: aria2</code>，asset_id=1，duration 2.0，320×240，47 KB；<b>SHA-256 与源一致</b>（<code>dbf91bc9…c2c57</code>）', "<code>captae download &lt;url&gt; --out … --json</code>；本地 HTTP 18902"),
        ("只下一段（12-20）", '<span class="ok">通</span>：<code>--section 0:00.5-0:01.5</code> → <b>0.55 s</b> / 37,808 B，时长 <b>1.533 s</b>（关键帧快切，非精确 1.0 s）；文件名 <code>clip (2) 0.00,5-0.01,5.mp4</code>', "同一 URL 跑 <code>--section</code>；读 JSON 的 <code>section</code> 与文件大小"),
        ("MCP 握手（12-20）", "<code>captae mcp --stdio</code>：protocol <b>2025-06-18</b>，serverInfo <code>captae 0.5.0</code>，<code>tools/list</code> <b>14 个工具</b>（download / convert / subtitle / trim / concat / library_query / search_cues / get_cues / library_categories / library_set_category / library_add_tag / preset_run / preset_list / share_video）", "stdio JSON-RPC，逐行读"),
        ("MCP 调用（12-20）", '<span class="ok">通</span>：<code>library_query</code> <b>27 ms</b> 回 count=1（字段完整）；<code>convert</code> asset_id=1 → MP3 <b>199 ms</b>，落 <code>clip.mp3</code> 10,942 B，新 asset_id=2', "同一条 stdio 会话里发 <code>tools/call</code>"),
        ("桌面端起窗（12-20）", '<span class="ok">窗口起</span>：<code>captae-desktop.exe</code> 进程在，标题 <code>app.captae.desktop-siw</code>、<code>MainWindowHandle</code> 25560296、工作集 <b>23.4 MB</b> / 私有 4.7 MB，带若干 <code>msedgewebview2.exe</code> 子进程；但 CLI <code>status</code> 仍报「桌面端：没有运行」',
         "直接启动安装目录里的 exe 后 <code>Get-Process</code>；<code>explorer.exe</code> 拉起未驻留"),
        ("数据落盘（12-20）", "<code>%LOCALAPPDATA%\\Captae\\data\\</code>：<code>library.sqlite</code>（+shm/-wal）、<code>mcp_clients/</code>、<code>shares/</code>、<code>thumbs/</code>、<code>work/</code>（499 KB）", "列目录 + <code>du -sh</code>"),
        ("真实站点 / 字幕 / DRM", '<span class="null">—</span>', "未登录视频站、未装插件，没跑"),
    ])
    p["s1note"] = ("→ 12-20 的下载校验、静默安装、体积、CLI 子命令、engine / status、probe、download、切段、MCP 握手与调用、起窗都是本机实测；"
                   "<b>真实视频站、字幕转写、按字幕搜、DRM 拒绝一条没跑</b>。")
    p["s1note2"] = "一张表看完：是什么、能干什么、值不值得装、版本与环境。"
    p["s2note"] = "个人项目、单一主仓库，发布工程比同类完整：每个包都有 <code>.sig</code> 与 SHA256SUMS——12-20 哈希已经对上。"
    p["author"] = [
        ("作者", '<a href="https://github.com/sol1560">sol1560</a>　<span class="muted">个人开发者；仓库只有这一个主项目</span>'),
        ("仓库", '<a href="https://github.com/sol1560/Captae">github.com/sol1560/Captae</a>　<span class="muted">另有三个同名镜像（含一个 <code>captae-app/captae</code> 的空壳），认星星数最多的这个</span>'),
        ("发行版", '<a href="https://github.com/sol1560/Captae/releases/tag/v0.5.0">releases/tag/v0.5.0</a>　<span class="muted">dmg / AppImage / deb / setup.exe + SHA256SUMS + <code>.sig</code> 签名 + aria2 源码包</span>'),
        ("官网", '<a href="https://captae.app/">captae.app</a>　<span class="muted">中文首页，写明「免费、不用注册账号、视频都在自己设备上」</span>'),
        ("许可", "AGPL-3.0"),
        ("建仓 / 最近推送", "2026-11-26 UTC　/　2026-12-03 UTC（16 天）"),
        ("仓库结构", "Rust + Tauri 工程，另带 <code>skills/captae/SKILL.md</code>（给支持 Skill 的宿主）与浏览器插件源码。"
                     "<b>12-20 已装上 0.5.0</b>：安装目录里看到 CLI / 桌面端 / yt-dlp / aria2 / ffmpeg / deno / extension 等实物；源码仍未读。"),
    ]
    p["features"] = [
        "<b>下载</b>　网页视频与音频靠打包的 yt-dlp，覆盖上千站；M3U8（HLS）与媒体直链单独支持；下载前能看每一档清晰度的体积。<span class=\"muted\">（实测：本地直链 0.95 s 入库，引擎 aria2；网页站点未试）</span>",
        "<b>只下一段</b>　<code>1:23-4:56</code>，默认按关键帧快速截，开「精确剪切」精确到帧（要重编码）。网页视频只下这一段，不用整个下完。<span class=\"muted\">（实测：<code>--section 0:00.5-0:01.5</code> 0.55 s 出 37,808 B，时长 1.533 s——快切到关键帧）</span>",
        "<b>录直播</b>　读到直播链接会先问一句，点「从现在开始录」才开始；命令行 <code>--record-live [--max-minutes N]</code>。<span class=\"muted\">（未试）</span>",
        "<b>要登录的也能下</b>　自带登录窗口，或用插件把浏览器里的登录状态带过来；cookie 只存本机。<span class=\"muted\">（未试）</span>",
        "<b>说清楚为什么下不了</b>　要登录 / 要验证 / 地区限制 / 网络拦截 / 已删除 / DRM，每种都有对应说法与下一步按钮。<span class=\"muted\">（未试）</span>",
        "<b>素材库</b>　下完自动入库；按标题、标签、字幕原话搜，命中处给到第几秒，点一下从那句播；剪一句、拼成段、转码、换音轨、烧双语字幕，显卡编不了自动回退普通编码。<span class=\"muted\">（实测：下载后 <code>query</code> 1 条；MCP <code>convert</code> 转 MP3 199 ms；字幕搜未试）</span>",
        "<b>本机转写</b>　没字幕的视频用 faster-whisper 在本机识别，声音不上传。<span class=\"muted\">（未试）</span>",
        "<b>交给 AI</b>　MCP 提供下载 / 转换 / 字幕 / 剪辑 / 拼接 / 查库 / 搜字幕 / 分类 / 预设等工具，每次调用都有记录，可整体关闭或只开一部分。<span class=\"muted\">（实测：14 个工具，调通 <code>library_query</code> 与 <code>convert</code>）</span>",
        "<b>插件与网页</b>　视频旁出现下载按钮与清晰度菜单；另能把整个网页存成单文件 .html，或「复刻整站」把请求原样录下来在本地回放（最多 30 页）。<span class=\"muted\">（未试）</span>",
    ]
    p["s3note"] = "→ 功能取自 README；标「实测」的是 12-20 装完后用 CLI / MCP 跑过的。"
    p["s3note2"] = "按能力分组。装上了，跑通了「下直链、入库、切段、转码、MCP」，没跑「网页站点、字幕、DRM」。"
    p["figs"] = [
        dict(src="assets/shots/captae-board.svg", alt="Captae 结构示意：左侧下载队列与订阅，右侧素材库按字幕检索", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：下载队列 / 订阅 / 登录 / DRM 拒绝；右：素材库按字幕原话检索，命中给到秒。12-20 界面窗口起了但本会话截不了桌面图，仍用示意"),
        dict(src="assets/shots/captae-site.jpg", alt="captae.app 官网首屏实拍", w=640, h=400,
             cap="图 2 · 官网首屏实拍（2026-12-12 17:00）— 文案是「看到好视频，存进设备随时用」，下载入口与 GitHub 并列；下方列了 YouTube / B 站 / X / 抖音 / TikTok / Instagram，写「还有上千个网站」"),
    ]
    p["s4note"] = "→ 图 1 是按功能画的示意，<b>不是界面实拍</b>；图 2 是官网首屏。12-20 窗口虽起，但本会话截不到桌面，<b>仍不放「看起来像界面」的图当证据</b>。"
    p["s4note2"] = "窗口起了但截不到图，所以仍只有示意图与官网实拍。"
    p["s5note2"] = "模块划分来自安装目录实物与 CLI / MCP 实测；源码没读。"
    p["internals"] = """
    <p><b>12-20 装上了，这一节从「资产清单」补成「安装目录实物 + CLI / MCP 实测」。</b>源码仍未读，
    但打包结构、命令行入口、MCP 工具表与真实下载 / 转码的原文都能直接看到。</p>

    <div class="table-wrap">
      <table>
        <thead><tr><th>层</th><th>来源</th><th>内容</th><th>状态</th></tr></thead>
        <tbody>
          <tr><td>桌面壳</td><td>安装目录 + 进程</td><td><code>captae-desktop.exe</code> 41.9 MB（Tauri + WebView2）；窗口能起</td><td class="ok">起窗（未截图）</td></tr>
          <tr><td>CLI / MCP</td><td>CLI 实测</td><td><code>captae.exe</code> 21.6 MB；10 个子命令；<code>mcp --stdio</code> 14 个工具</td><td class="ok">通</td></tr>
          <tr><td>下载引擎</td><td>安装目录 + 实测</td><td><code>aria2c.exe</code> 5.6 MB（实际下载走 aria2）、<code>yt-dlp/yt-dlp.exe</code> 2026.10.26</td><td class="ok">本地直链通；网页站点未试</td></tr>
          <tr><td>媒体处理</td><td>安装目录 + 实测</td><td><code>ffmpeg.exe</code> n9.0.2（166.0 MB）负责切段 / 转码；MCP <code>convert</code> 已转出 MP3</td><td class="ok">实测</td></tr>
          <tr><td>JS 运行时</td><td>安装目录</td><td><code>deno.exe</code> 2.9.8（98.1 MB），给需要 JS 挑战的站点解算</td><td class="ok">在盘</td></tr>
          <tr><td>字幕 / 转写</td><td>README</td><td>faster-whisper 本机转写、<code>search_cues</code> / <code>get_cues</code></td><td class="null">未验</td></tr>
          <tr><td>浏览器插件</td><td>安装目录</td><td><code>extension/</code> 在场；<code>native-host</code> / <code>install-native-host</code> 子命令在</td><td class="null">未装未试</td></tr>
          <tr><td>数据落盘</td><td>实测</td><td><code>%LOCALAPPDATA%\\Captae\\data\\library.sqlite</code>（WAL）+ <code>mcp_clients/</code> <code>shares/</code> <code>thumbs/</code> <code>work/</code></td><td class="ok">实测</td></tr>
          <tr><td>分发</td><td>实测</td><td>安装包 162,896,375 B（155.4 MiB），<code>/S</code> 14.8 s 装到 522 MB / 282 文件</td><td class="ok">已装</td></tr>
        </tbody>
      </table>
    </div>

    <pre class="cmd"># 本机实测原文节选（2026-12-20，Captae 0.5.0）
&gt; captae engine --health --json
体检完成，不用退回
{"version":"2026.10.26","source":"bundled","path":"…\\yt-dlp\\yt-dlp.exe","autoUpdate":true,
 "jsRuntime":{"kind":"deno","path":"…\\deno.exe","source":"bundled"}}       rc=0

&gt; captae probe http://127.0.0.1:18902/clip.mp4 --json
{"ok":true,"url":"http://127.0.0.1:18902/clip.mp4","ms":33,"kind":"file",
 "title":"clip.mp4","size":47216}

&gt; captae download http://127.0.0.1:18902/clip.mp4 --out … --json
{"ok":true,"ms":772,"path":"…\\captae-out\\clip.mp4","asset_id":1,
 "engine":"aria2","type":"video","duration":2.0,"resolution":"320×240","size":"47 KB"}

&gt; captae download &lt;同 URL&gt; --section 0:00.5-0:01.5 --json
{"ok":true,"ms":367,"asset_id":3,"duration":1.533333,
 "path":"…\\captae-out\\clip (2) 0.00,5-0.01,5.mp4","section":{"start":0.5,"end":1.5,"precise":false}}

&gt; captae mcp --stdio        # initialize → tools/list
protocolVersion 2025-06-18 · serverInfo captae 0.5.0 · tools 14
  download convert subtitle trim concat library_query search_cues get_cues
  library_categories library_set_category library_add_tag preset_run preset_list share_video
→ tools/call library_query {}                                       27 ms · count 1
→ tools/call convert {asset_id:1, format:"MP3", …}                  199 ms · clip.mp3 10,942 B · asset_id 2</pre>

    <div class="pit">
      <h3>12-20 更正：从「卡在包大小」到「装上、跑通直链与 MCP」</h3>
      <p>① 12-12 的卡点不是机器也不是程序，是<b>155.4 MiB 的包撞上 30 KB/s 的链路</b>；12-20 链路 150–235 KB/s，一小时内下完并校验一致。
      ② 安装包不小，装完更大：<b>522 MB</b>，因为 ffmpeg（166 MB）、deno（98 MB）与两个 exe 都打进去了——<b>“不用另配环境”的代价就是体积</b>。
      ③ <code>captae --version</code> 不是有效命令（回「不认识的命令」+ 用法）；版本看 <code>captae --help</code> 首行或 <code>status</code>。
      ④ <code>explorer.exe</code> 拉起桌面端没驻留，<b>直接起安装目录里的 exe 才行</b>；但窗口在了，CLI <code>status</code> 仍报「桌面端：没有运行」——<b>两个入口各认各的</b>。
      ⑤ <code>--section</code> 默认快切到关键帧：要 0.5–1.5 s 的 1 s，得到 1.533 s，文件名还带逗号。要精确得加 <code>--precise</code>（未试）。
      ⑥ 这次只验到「本地 HTTP 直链」：<b>B 站 / YouTube 的站点解析（yt-dlp 真正吃活的地方）一条没跑</b>。</p>
    </div>

    <div class="caliber">
      <div>
        <h4>为什么它敢明说「不碰 DRM」</h4>
        <p>这类工具最容易越界的一步就是「帮会员内容绕过保护」。它在支持范围里直接把 DRM 挡掉，并把微信视频号那条路的风险（借元宝解析、账号可能被封）写在前面——<b>把边界写在功能旁边，比写在许可里有用</b>。</p>
      </div>
      <div>
        <h4>为什么「素材库」比「下载」值钱</h4>
        <p>下载这层早就被 yt-dlp 做完了；真正没人做好的是下完之后：<b>按字幕里的一句话定位到第几秒</b>，并把这段剪出来。这一条决定了它是工具，还是素材管理系统。12-20 只把「下、切、转」验了，<b>字幕那一步还没验</b>。</p>
      </div>
      <div>
        <h4>为什么 MCP 是同一套能力的第二入口</h4>
        <p>GUI 给人点，MCP 给 AI 调，两者共用本机的下载与素材库，<b>登录状态也共用</b>。实测 14 个工具、<code>library_query</code> 与 <code>convert</code> 直接可用——但也就意味着 AI 能替你下东西，所以它的每次调用都留了记录。</p>
      </div>
    </div>
"""
    p["todo"] = (["指标", "怎么量", "判据", "结果"], [
        ("装 Windows 包", "找一条能跑满的链路下 155.4 MiB，跑 setup", "能启动，版本 v0.5.0，<code>captae --help</code> 有输出", '<span class="ok">通（12-20）· 162,896,375 B / 哈希一致 / 静默 14.8 s / 522 MB</span>'),
        ("下一次网页视频", "粘一条 B 站链接，看清晰度菜单", "列出多档清晰度与体积，下回来能在素材库里播", '<span class="null">—（只测了本地 HTTP 直链与公网直链 probe）</span>'),
        ("只下一段", "<code>captae download &lt;url&gt; --section 1:23-4:56</code>", "文件名带时间段，素材库标题也带", '<span class="ok">通（12-20）· 0.55 s / 37,808 B / 1.533 s（关键帧快切）</span>'),
        ("字幕检索", "素材库搜一句台词", "给到第几秒，点一下从那句播", '<span class="null">—</span>'),
        ("本机转写", "对一条无字幕视频转写", "本机出 SRT，不联网", '<span class="null">—</span>'),
        ("MCP 挂载", "<code>captae mcp --stdio</code> 注册给宿主", "工具出现在列表，能调用一次并有记录", '<span class="ok">通 · 握手 14 工具 + 调通 library_query / convert</span>'),
        ("DRM 边界", "粘一条 Netflix 链接", "直接拒绝并说明原因，不尝试绕过", '<span class="null">—</span>'),
    ])
    p["s6note2"] = "跑完一项填一格。12-20 填了第一、三、六条；网页站点、字幕 / 转写与 DRM 三条仍空——它们要真视频站才能跑。"
    p["s6extra"] = ('\n    <p class="source">→ 12-20 更新：第一条从「—」改成「通」，安装包与链路不再是障碍。'
                    '<b>真正的能力题还在后面</b>——B 站解析、字幕检索、本机转写、DRM 拒绝与插件都没动。</p>')
    p["footnote"] = "2026-12-12 卡在 155.4 MiB 安装包；12-20 下完装成：静默 14.8 s / 522 MB / MCP 14 工具 / 下载与转码实测"
    p["ver"] = "v0.5.0"
