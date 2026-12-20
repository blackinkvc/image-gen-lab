# -*- coding: utf-8 -*-
"""MDM 条目校正：把「安装包未测 / 需管理员」的推断换成 2026-12-12 17:30 的实测。

跑法：由 oss_data.py 在末尾 `import oss_mdm_override; oss_mdm_override.apply(PROJECTS)` 调用。
"""

C2 = "（2026-12-12 17:33 UTC+8 实测）"


def apply(projects):
    p = next(x for x in projects if x["slug"] == "misterdownload")

    p["title"] = "Mister Download Manager v0.5.2 · 纯 Rust 下载器 · 开源项目试用 · image-gen-lab"
    p["desc"] = ("Mister Download Manager v0.5.2 试用记录：纯 Rust 从零写的跨平台下载器，clean-room 实现，"
                 "自带浏览器扩展、yt-dlp / ffmpeg / torrent 与 MCP 服务。本机两条安装路径都走通："
                 "Inno Setup 安装包 17,065,873 B、静默装完 3.7 s、按用户安装不需要管理员；"
                 "便携版解压 43 MB。命令行实测下载 1.29 MB / 1.01 s / 17 段；MCP 层 6 个工具（1 个只读）；"
                 "2026-12-20 补测 GUI 起窗（标题 Mister Download Manager 0.5.2，工作集 42 MB），打开自动化 API 后 MCP 端到端实测：add_download 下一个 3 MiB 本地文件 1.5 s 内 Complete，SHA-256 一致；浏览器宿主注册仍被沙箱拦。")
    p["badges"] = ('<span class="badge ok">安装包已装 · 3.7 s</span> '
                   '<span class="badge ok">GUI 起窗 · MCP 端到端下载</span> '
                   '<span class="badge warn">浏览器接管未验</span>')

    p["lede"] = ("一句话：<b>用 Rust 从零写一个 IDM 的替代品</b>，而且是 clean-room——作者专门写了一节声明"
                 "「这不是反向工程项目」，不读 IDM 的二进制、不摸它的协议。"
                 "本机把两条安装路径都走了一遍：<b>Inno Setup 安装包静默装完只用 3.7 s，按用户安装、不需要管理员</b>"
                 "（这是上一版写错的一条，已在本页更正）；便携版解压 43 MB，"
                 "<b>命令行实测下载 1,293,448 B，用 1.009 s、17 段</b>，"
                 "<b>MCP 层 6 个工具能握手</b>；12-20 补测 <b>GUI 窗口起来了</b>，打开自动化 API 后 "
                 "<b>MCP 真下了一个 3 MiB 文件并校验一致</b>——这是它作为「agent 能遥控的下载器」第一次端到端跑通。")

    p["chips"] = ["程序 · 下载器", "纯 Rust · GPL-3.0", "安装包 17.1 MB · 装 3.7 s",
                  "按用户安装 · 无需管理员", "23,648 stars",
                  "本机实测 1.29 MB / 1.01 s", "MCP 端到端 · 实下 3 MiB"]

    p["marker"] = ("<b>两条安装路径都装上了，也真下了一次文件；12-20 补测 GUI 起窗 + MCP 端到端。</b>　"
                   "2026-12-12 17:30–17:35（UTC+8）：<code>setup.exe</code> 直连仍然 502，改从 <code>gh-proxy.org</code> 镜像按 Range 续传，"
                   "<b>17,065,873 B 下全</b>，SHA-256 与官方 <code>SHA256SUMS.txt</code> 逐字节一致；"
                   "Inno Setup 6.7.1 加 <code>/VERYSILENT /SUPPRESSMSGBOXES /NORESTART</code> → <b>rc=0 / 3.7 s</b>，"
                   "日志写明 <code>Administrative install mode: No</code>、根键 <code>HKEY_CURRENT_USER</code>、"
                   "<code>User privileges: None</code> → <b>不需要管理员</b>。装出 <b>72 个文件 / 46.19 MB</b>。"
                   "2026-12-20 10:35（UTC+8）：用 <code>explorer.exe</code> 拉起 <code>misterdownloadmanager.exe</code>，"
                   "<b>窗口真起来了</b>（标题「Mister Download Manager 0.5.2」，<code>MainWindowHandle</code> 非零，工作集 42 MB）；"
                   "此时 MCP 的 <code>list_downloads</code> 不再说「没在跑」，改口说<b>自动化 API 默认关</b>；"
                   "<code>misterdownloadmanager-cli api on</code> → <code>{\"api\": true}</code> 后，"
                   "<code>add_download</code> 下一个 3,145,728 B 的本地文件，<b>1.5 s 内 status Complete</b>、SHA-256 一致。"
                   "<b>仍没走通</b>：收尾步 <code>nmhost --register</code> 退出码 1（沙箱把 <code>reg.exe</code> 拉黑），浏览器原生消息宿主没注册成。")

    p["spec"] = [
        ("分类", "程序 · 下载管理器（GUI + CLI + MCP）。<b>不是 skill，也不是 agent 框架</b>；它自带一个自动化 API 与一个 MCP 服务，"
                 "可以被别的程序或 agent 遥控，但自己不调模型。"),
        ("形态", "两条安装路径，本机都走了：①<code>setup.exe</code>（<b>17,065,873 B</b>，Inno Setup 6.7.1）——"
                 "静默装到 <code>%LOCALAPPDATA%\\Programs\\Mister Download Manager</code>，"
                 "<b>72 文件 / 46.19 MB</b>，建开始菜单快捷方式、写 HKCU 卸载键、跑一次 <code>nmhost --register</code>；"
                 "②<code>portable.zip</code>（<b>19.9 MB</b>，解压即用）——解开 <b>43 MB</b>，"
                 "四个 exe：GUI（40.2 MB）、CLI（235 KB）、MCP（2.0 MB）、原生消息宿主（535 KB），外加 <code>extension/</code> 与 <code>data/</code>。"
                 "两条路装出来的二进制逐字节相同，差别只在注册表与快捷方式。"),
        ("一句话", "把「多线程分段下载 + 浏览器接管 + 视频/图集/种子」这套 IDM 式体验，用纯 Rust 重写一遍，并且公开源码。"),
        ("核心功能", "多线程分段下载（默认 8 连接，最多 128）· 浏览器扩展接管链接（Chrome / Edge / Brave / Opera / Firefox）· "
                     "<code>get</code> 直接下 URL、<code>resume</code> 从 <code>.mdm.json</code> 断点续传 · "
                     "视频与图集（装 yt-dlp / gallery-dl 后下站点视频与画廊，ffmpeg 负责合并音轨）· "
                     "种子（<code>torrent-create</code> / <code>torrent-info</code> / <code>torrent-get</code>，无 tracker 走 DHT）· "
                     "自动化 API（默认关，<code>api on</code> 后 CLI 可 <code>status</code> / <code>pause</code> / <code>start</code> / <code>remove</code>）· "
                     "MCP 服务（6 个工具，见 05）· 手机与浏览器配对遥控（<code>pair</code> 出二维码）· "
                     "校验和（MD5 / SHA-1 / SHA-256 / SHA-512 / CRC32）· 指定网卡 / 指定 DNS（含 DoH）。"),
        ("使用建议", "只想试一下：下 <code>portable.zip</code> 解压，直接 "
                     "<code>misterdownloadmanager-cli get &lt;URL&gt; -o 目录 -c 8 --json</code>，<b>不装、不要管理员</b>。"
                     "想用 MCP 遥控它：先把 GUI 开着，再跑一次 <code>misterdownloadmanager-cli api on</code>——"
                     "<b>自动化 API 默认关，只开一次就一直开着</b>（12-20 实测）；没开时 MCP 会回一句让你去开它的提示。"
                     "想让浏览器接管链接：直接跑 <code>setup.exe</code> 就行——<b>它按用户安装，不需要提权</b>（本机实测），"
                     "装完会自动注册原生消息宿主，但那一步在受限环境里可能被拒（本机就是）。"),
        ("点评", "<b>（安装包、便携版、CLI、真实下载、GUI 起窗、MCP 端到端六样都实测；浏览器接管没验。）</b>"
                 "工程上值得记的是<b>它把「反编译别人的下载器」这条路明确否掉了</b>：README 有单独一节讲 clean-room 边界，"
                 "代码签名策略也单独写——<b>在一个充满「破解版 IDM」的品类里，这是最难也最值钱的一条</b>。"
                 "<br>这轮补测有两点出乎意料：① <b>安装包根本不要管理员</b>——Inno Setup 的 "
                 "<code>Administrative install mode: No</code> 写在日志第一屏，之前那版把它写成「需要管理员」是纯推断，已改；"
                 "② <b>原生消息宿主是带 origin 白名单的</b>：<code>nmhost --help</code> 直接回 "
                 "<code>refusing caller: not the Mister Download Manager extension</code>，"
                 "<code>host.json</code> 里只放行两个扩展 ID——<b>不是随便一个页面就能借它下文件</b>，这层比多数同类项目严。"
                 "<br>12-20 补测又看到一条设计上的取舍：<b>自动化 API 默认关，还要在 GUI 开着时才可用</b>。"
                 "MCP 连上后先报「automation API is off」、让你跑 <code>cli api on</code>，开了才干活——"
                 "<b>默认不把下载能力暴露给任何进程</b>，代价是第一次用要手动开一次。"
                 "<br>要留神：① 仓库 <b>1.63 GB</b>，克隆一次能拖垮慢链路；② 视频/图集能力全靠外挂 yt-dlp / gallery-dl；"
                 "③ MCP 是<b>薄封装</b>——GUI 不在跑，<code>list_downloads</code> 就回 <code>isError</code>，它不能自己起服务。"),
        ("版本号", "<b>v0.5.2</b>，2026-11-09 22:07 UTC 发布（最新 Release）；CLI 自报 <code>mdm-cli 0.5.2</code>（便携版与安装版一致）；"
                   "安装器 <b>Inno Setup 6.7.1</b>；MCP <code>serverInfo</code> 报 <code>misterdownloadmanager 0.5.2</code>。"
                   "仓库最近推送 2026-12-12 08:05 UTC（今天还在改）。"),
        ("语言与体量", "纯 Rust。仓库 <b>1,712,395 KB（约 1.63 GB）</b>——大得不正常，主要压在测试素材与多平台产物上。"
                       "安装包 <b>17,065,873 B</b> → 装出 <b>46.19 MB</b>（其中 <code>extension/</code> 63 个文件 964 KB，"
                       "卸载器 <code>unins000.exe</code> 4.5 MB）；便携包 19.9 MB → 解压 43 MB。"),
        ("许可证", "GPL-3.0（代码）。两条路径都附 <code>LICENSE.txt</code> 与 <code>ATTRIBUTION.txt</code>；图标等三方素材许可见仓库的 flag-icons 许可文件。"),
        ("平台", "Windows 10 / 11（x64、ARM64、32 位）· Linux（deb / rpm / AppImage / tar.gz）· macOS（实验性）· Android 预览版另发。本机为 Windows 11 x64（10.0.26200）。"),
        ("前置条件", "便携版：解压即用。安装包：<b>按用户安装（<code>HKEY_CURRENT_USER</code>），不需要管理员</b>——"
                     "日志里 <code>User privileges: None</code> 也能装上。抓站点视频另需 yt-dlp；合并音轨需 ffmpeg；"
                     "图集需 gallery-dl——三者都能用 <code>install-*</code> 子命令装，且带签名/校验。"),
        ("社区数据", "23,648 stars · 1,998 forks · 41 open issues · 建仓 2026-10-29 · 最近推送 2026-12-12 08:05 UTC " + C2 + "。"
                     "六周两万三星，Rust 榜当日第一——<b>「IDM 的免费替代」这个需求一直都在，只是以前没有干净的实现</b>。"),
        ("测试时间", "2026-12-12 17:30–17:35（UTC+8）；便携版与 CLI 首测在 16:39–16:42；GUI 与 MCP 端到端补测 2026-12-20 10:35–10:36"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 安装包静默装到 <code>%LOCALAPPDATA%\\Programs\\Mister Download Manager</code>，"
                     "便携版解压到 <code>_trials/mdm/</code> · 12-20 用 <code>explorer.exe</code> 拉起 GUI（窗口标题与句柄非零），"
                     "MCP 端到端用本机 <code>127.0.0.1:18901</code> 临时 HTTP 服务作下载源"),
        ("结论", '<span class="badge ok">安装包可用 · 3.7 s · 免提权</span>　'
                 '<span class="badge ok">GUI 起窗 · MCP 端到端实测下载 3 MiB</span>　'
                 '<span class="badge warn">浏览器接管未验</span>　—— 两条路都装得上、能分段、JSON 可脚本化、'
                 'MCP 6 工具能从「握手」走到「真下一个文件并校验一致」；剩下的留给 06。'),
    ]

    p["measure"] = (["本机实测（2026-12-12；12-20 补测 GUI 与 MCP 端到端）", "数值", "怎么量的"], [
        ("安装包下载", "17,065,873 B 下全；SHA-256 <code>a8c9586f…ec31d</code> 与官方 <code>SHA256SUMS.txt</code> <b>逐字节一致</b>",
         "直连仍 502；改走 <code>gh-proxy.org</code> 镜像，<code>curl -C -</code> 从 6,516,371 B 续到 17,065,873 B，用时 121 s（≈87 KB/s）"),
        ("静默安装", "<b>rc=0 / 3.7 s</b>（Inno Setup 6.7.1，<code>/VERYSILENT /SUPPRESSMSGBOXES /NORESTART</code>）",
         "<code>Start-Process -Wait -PassThru</code> 计时 + 逐行读 <code>/LOG</code>；日志收尾为 <code>Installation process succeeded</code>"),
        ("是否要管理员", '<span class="ok">不需要</span>：日志写 <code>Administrative install mode: No</code> / '
                          '<code>Install mode root key: HKEY_CURRENT_USER</code> / <code>User privileges: None</code>',
         "读安装日志前 10 行；卸载键落在 <code>HKEY_CURRENT_USER\\…\\Uninstall\\{667DB4D8-…}_is1</code>"),
        ("安装体积", "<b>72 文件 / 46.19 MB</b>（顶层 9 个 + <code>extension/</code> 63 个 964 KB）",
         "装完对目录 <code>Get-ChildItem -Recurse</code> 求和"),
        ("快捷方式", "开始菜单 <code>…\\Programs\\Mister Download Manager.lnk</code>（按用户）；桌面无",
         "<code>Test-Path</code> 逐个探路径"),
        ("原生消息宿主注册", '<span class="warn">失败</span>：收尾步 <code>nmhost --register</code> 退出码 <b>1</b>，stderr <code>拒绝访问。(os error 5)</code>；'
                             '12-20 复跑同样 rc=1（本会话安全策略把 <code>reg.exe</code> 拉黑）',
         "读安装日志 <code>-- Run entry --</code> 段（<code>Process exit code: 1</code>）；12-12 / 12-20 两次单独重跑 <code>--register</code> 均 rc=1"),
        ("宿主清单", "内容正确：<code>name com.misterdownloadmanager.host</code>、<code>type stdio</code>、"
                     "<code>path</code> 指向安装目录真文件、<code>allowed_origins</code> 只放行 2 个扩展 ID",
         "读 <code>com.misterdownloadmanager.host.json</code>（374 B）"),
        ("宿主防冒用", '<code>nmhost --help</code> → <code>refusing caller: not the Mister Download Manager extension</code>（rc=0）',
         "直接拿非扩展身份调它，看是否有 origin 校验"),
        ("便携版校验", "SHA-256 <code>0907a6c6…7cf7</code> 与官方一致 → 之前那组下载数据取自官方原件",
         "<code>sha256sum</code> 对 <code>SHA256SUMS.txt</code>"),
        ("版本", "<code>mdm-cli 0.5.2</code>（安装版与便携版都回这个数）", "<code>misterdownloadmanager-cli --version</code>"),
        ("MCP 握手", "<b>6 个工具</b>（<code>add_download</code> / <code>list_downloads</code> / <code>pause_downloads</code> / "
                      "<code>remove_downloads</code> / <code>resume_downloads</code> / <code>start_queue</code>），"
                      "只有 <code>list_downloads</code> 标 <code>readOnlyHint: true</code>",
         "<code>initialize</code> + <code>tools/list</code> 走 stdio；<code>serverInfo</code> 报 0.5.2"),
        ("MCP 未起 GUI", '<code>list_downloads</code> 回 <code>isError: true</code>：'
                          '「isn&#39;t running… (not running: 系统找不到指定的路径。(os error 3))」',
         "12-12 <code>tools/call</code> 实测，确认它是封装而不是自带服务"),
        ("GUI 起窗（12-20）", '<span class="ok">通</span>：<code>misterdownloadmanager.exe</code> 窗口标题「Mister Download Manager 0.5.2」、'
                              '<code>MainWindowHandle</code> 非零、工作集 <b>42 MB</b>（另有 1 个 0.3 MB 的伴随进程）',
         "用 <code>explorer.exe</code> 拉起 8 s 后 <code>Get-Process</code> 读窗口与内存"),
        ("自动化 API（12-20）", '默认关：MCP 回「automation API is off. Ask the user to turn it on once with <code>misterdownloadmanager-cli api on</code>」；'
                                '开：<code>api on</code> → <code>{"api":true}</code> rc=0；<code>cli status</code> 回 JSON（2 条队列、7 个分类、'
                                '<code>free 142,263,820,288</code> 仅 <code>--json</code> 给）',
         "GUI 在跑时先调 MCP，再跑 <code>api on</code> 后重调；读 stdout"),
        ("MCP 端到端下载（12-20）", '<span class="ok">通</span>：<code>add_download</code> 下 3,145,728 B 本地文件 → <code>1.5 s</code> 内 '
                                    '<code>status Complete</code>、<code>downloaded = size = 3145728</code>、落盘 SHA-256 与源一致；'
                                    '<code>remove_downloads</code> 的 <code>ids</code> 必须是数字（传文件名报 deserialize 错）',
         "MCP stdio：<code>add_download</code> → 轮询 <code>list_downloads</code> → <code>remove_downloads {\"ids\":[1]}</code> → 列表回空"),
        ("真实下载（CLI）", "<b>1,293,448 B / 1.009 s / 17 段 / 峰值 2.11 MB/s</b>",
         "<code>get &lt;npmmirror tgz&gt; -o _test -c 8 --json</code>，读 <code>done</code> 事件的 <code>seconds</code> 与 <code>size</code>"),
        ("浏览器接管", '<span class="null">—</span>', "宿主注册被本会话安全策略挡住（reg.exe 黑名单），浏览器里点链接没验"),
    ])

    p["s1note"] = ("→ 下载、校验、安装、体积、版本、MCP 握手、真实传输、12-20 的 GUI 起窗与 MCP 端到端都是本机实测；"
                   "<b>浏览器接管、yt-dlp 链路一个都没测</b>。")

    p["features"] = [
        "<b>分段下载</b>　默认 8 连接、最多 128；<code>--checksum</code> 支持 MD5 / SHA-1 / SHA-256 / SHA-512 / CRC32，下完即校验。"
        "<span class=\"muted\">（实测：1.29 MB 分 17 段，1.009 s 完成，SHA-256 对得上）</span>",
        "<b>断点续传</b>　<code>resume</code> 从 <code>.mdm.json</code> 状态文件继续；<code>Ctrl+C</code> 视为暂停而不是失败。",
        "<b>浏览器接管</b>　扩展覆盖 Chrome / Edge / Brave / Opera / Firefox；安装包会替它注册原生消息宿主。"
        "<span class=\"muted\">（注册那一步本机被拒：rc=1 / os error 5；但宿主本身带 origin 白名单，见 05）</span>",
        "<b>视频与图集</b>　<code>install-ytdlp</code> / <code>install-ffmpeg</code> / <code>install-gallery-dl</code> "
        "按签名或 SHA-256 清单校验后安装；<code>video-info</code> 先列出可选清晰度再下。",
        "<b>种子</b>　<code>torrent-create</code> 做无 tracker 的 .torrent（靠 DHT）、<code>torrent-info</code> 列文件、<code>torrent-get</code> 下载。",
        "<b>自动化 API</b>　默认关，<code>api on</code> 打开后 CLI 可对运行中的 GUI 做 "
        "<code>status</code> / <code>pause</code> / <code>start</code> / <code>remove</code> / <code>delete</code>。"
        "<span class=\"muted\">（12-20 实测：api on → {\"api\":true}；CLI status 与 MCP 都随之可用）</span>",
        "<b>MCP 服务</b>　单独的 <code>misterdownloadmanager-mcp.exe</code>，stdin/stdout 说话就能挂给 agent。"
        "<span class=\"muted\">（实测：6 工具、1 只读；12-20 GUI 起后 add_download → Complete 端到端通，它仍然只是封装）</span>",
        "<b>配对遥控</b>　<code>pair</code> 打印地址、一次性代码与二维码，给手机或浏览器连。",
        "<b>网络细节可指定</b>　<code>--adapter</code> 绑指定网卡、<code>--dns</code> 指定系统 / DoH / 固定 DNS，不让系统默认兜底。",
    ]

    p["s3note"] = ("→ 命令名与选项取自 <code>--help</code> 实测；标「实测」的是本机跑过的（含 12-20 的 GUI 与 MCP 端到端），其余未验。")

    p["internals"] = """
    <p>两条安装路径装出来的二进制逐字节相同，差别只在<b>注册表与快捷方式</b>：安装版多一个卸载器、一个开始菜单项、一次宿主注册。
    本机没读到源码（整仓 1.63 GB），下面的模块划分按<b>产物与命令行为</b>归纳。</p>

    <pre class="cmd"># 安装版落地（本机实测，Inno Setup 6.7.1）
%LOCALAPPDATA%\\Programs\\Mister Download Manager\\    72 文件 / 46.19 MB
  misterdownloadmanager.exe        40,224,256 B   GUI
  misterdownloadmanager-cli.exe       235,520 B   CLI（20 个子命令）
  misterdownloadmanager-mcp.exe     2,017,792 B   MCP 服务（6 个工具）
  misterdownloadmanager-nmhost.exe    535,552 B   原生消息宿主（带 origin 白名单）
  com.misterdownloadmanager.host.json     374 B   宿主清单，allowed_origins 只放行 2 个扩展 ID
  extension/                         63 文件 964 KB
  unins000.exe                      4,466,222 B   卸载器
  unins000.dat                         36,932 B
  LICENSE.txt / ATTRIBUTION.txt

# 真实下载（本机实测，8 连接）
&gt; misterdownloadmanager-cli get "https://registry.npmmirror.com/…/dsh-our-free-model-2.1.0.tgz" -o ./_test -c 8 --json
{"connections":4,"downloaded":1028096,"event":"progress","segments":13,"size":1293448,"speed":2109725}
{"connections":0,"downloaded":1293448,"event":"progress","segments":17,"size":1293448,"speed":1633341}
{"event":"done","path":"./_test\\\\dsh-our-free-model-2.1.0.tgz","seconds":1.0089765,"size":1293448}

# MCP 层（本机实测，stdio）
&gt; echo '{"jsonrpc":"2.0","id":1,"method":"initialize",…}' | misterdownloadmanager-mcp.exe
{"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05","serverInfo":{"name":"misterdownloadmanager","version":"0.5.2"},…}}
&gt; tools/list   → 6 个；tools/call list_downloads（GUI 未跑）→ isError: "isn't running … (os error 3)"

# 12-20 补测：GUI 起窗 + 自动化 API + MCP 端到端
&gt; explorer.exe "…\\misterdownloadmanager.exe"
Get-Process → Mister Download Manager 0.5.2 · MainWindowHandle 非零 · WorkingSet 42 MB
&gt; tools/call list_downloads（GUI 在跑、API 未开）→ isError: "automation API is off. … `misterdownloadmanager-cli api on`"
&gt; misterdownloadmanager-cli api on          → {"api":true}
&gt; misterdownloadmanager-cli --json status    → {"downloads":[],"speed":0,"queues":[…2],"categories":[7],"free":142263820288}
&gt; tools/call add_download {"url":"http://127.0.0.1:18901/mdm-mcp-test.bin","file_name":"mdm-mcp-test.bin","folder":"…\\mdm-out"}
→ "Added … and started it. list_downloads shows its progress."
→ 1.5 s 后 list_downloads：id 1 · status Complete · downloaded 3145728 = size 3145728
→ 落盘文件 SHA-256 58fb9276…9fdb 与源一致；remove_downloads {"ids":[1]} → {"done":[1]}</pre>

    <div class="table-wrap">
      <table>
        <thead><tr><th>模块</th><th>体量</th><th>职责</th><th>从这里能看出</th></tr></thead>
        <tbody>
          <tr><td><code>misterdownloadmanager.exe</code></td><td>40.2 MB</td><td>GUI 主体，下载调度、分类、校验</td><td>4 个产物里最大的一个；Rust + 原生 UI，不是 Electron</td></tr>
          <tr><td><code>…-cli.exe</code></td><td>235 KB</td><td>无窗口下载、断点续传、改运行中 GUI 的状态</td><td>只有 235 KB 却能分段下载——说明内核在别处，CLI 只是薄前端</td></tr>
          <tr><td><code>…-mcp.exe</code></td><td>2.0 MB</td><td>把下载能力暴露成 6 个 MCP 工具</td><td>只读的仅 <code>list_downloads</code>；它<b>不自己起服务</b>，GUI 不在跑就回 <code>isError</code></td></tr>
          <tr><td><code>…-nmhost.exe</code></td><td>535 KB</td><td>浏览器扩展 ↔ 应用的桥</td><td><b>会校验调用方 origin</b>；安装包负责注册，便携版要手动</td></tr>
          <tr><td><code>unins000.exe</code></td><td>4.5 MB</td><td>卸载器 + 安装清单 <code>unins000.dat</code></td><td>Inno Setup 的标配；卸载条目落在 HKCU，说明是<b>按用户安装</b></td></tr>
          <tr><td><code>extension/</code></td><td>63 文件 / 964 KB</td><td>接管浏览器里的下载链接</td><td>Chrome 商店有正式版本，两条包内都带离线副本</td></tr>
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
        <h4>取舍 2 · 安装包按用户装，不碰系统目录</h4>
        <p>Inno Setup 日志头一行就写着 <code>Administrative install mode: No</code>、根键 <code>HKEY_CURRENT_USER</code>。
        <b>好处是免提权、卸载干净、多用户互不影响</b>；代价是原生消息宿主只能为本用户注册，换账号要重装。</p>
      </div>
      <div>
        <h4>取舍 3 · 四个二进制，共用内核</h4>
        <p>GUI 40 MB、CLI 235 KB，差了两个数量级——<b>CLI 是把内核抽出来之后的薄壳</b>。好处是服务器上可以只跑 CLI / MCP；代价是四个产物要一起维护，版本必须同步。</p>
      </div>
      <div>
        <h4>取舍 4 · 视频靠外挂 yt-dlp</h4>
        <p>不自己实现站点的取流，转手装 yt-dlp / ffmpeg / gallery-dl，并<b>用签名与 SHA-256 清单校验</b>。<b>好处是站点适配永远跟得上</b>；代价是「能不能下视频」取决于第三方装不装得上。</p>
      </div>
    </div>

    <div class="pit">
      <h3>四条别当结论</h3>
      <p>① <b>宿主注册被拒</b>：收尾步 <code>nmhost --register</code> 在本会话里报 <code>os error 5</code>（12-20 复跑同；沙箱把 <code>reg.exe</code> 列进黑名单），
      所以「装完自动接管浏览器」这条<b>仍未走完一遍</b>——清单与二进制都对，卡在写键；
      ② <b>GUI 只验到「窗口起来」</b>：12-20 窗口标题、句柄、工作集 42 MB 都读到了，但本会话截不了屏、点不了控件——界面观感、分类、配对、扩展联动一个都没看；
      ③ <b>只下了 1.29 MB + 3 MiB 两个小文件</b>：大文件分段的稳定性、限速、断点续传、校验失败重试都没测；
      ④ <b>1.63 GB 的仓库没克隆</b>：源码级结构、依赖、构建方式都是空白。</p>
    </div>

    <div class="caliber">
      <div>
        <h4>更正 · 上一版写错的一条</h4>
        <p>本页上一版把「安装包需要管理员权限」当作结论写了进去，依据只是 MSI 那类安装器的经验，<b>没有跑过 setup.exe</b>。
        本次补测证明相反：它是 Inno Setup 的按用户安装，<b><code>User privileges: None</code> 也能装完，3.7 s</b>。
        这类「看起来显然」的推断最容易安静地留在页面上，所以留这一格。</p>
      </div>
      <div>
        <h4>更正 · 宿主不是随便谁都能用</h4>
        <p>原先只写了「安装包会注册原生消息宿主」。实测发现 <code>nmhost</code> 会拒绝非扩展调用方
        （<code>refusing caller … not the Mister Download Manager extension</code>），
        清单里 <code>allowed_origins</code> 只有两个扩展 ID——<b>这是一道真实的防冒用检查</b>，比多数同类项目严。</p>
      </div>
    </div>
"""

    p["s5note2"] = ("按产物拆，源码没读到——整仓 1.63 GB，本机没克隆成功。"
                    "这台机器上是<b>安装版</b>的落地结构，便携版只少卸载器与快捷方式。")

    p["todo"] = (["指标", "怎么量", "判据", "结果"], [
        ("安装包路径", "拿 <code>setup.exe</code> 静默装一次，读日志与体积",
         "rc=0、落盘完整、清楚是否需要管理员",
         '<span class="ok">通 · rc=0 / 3.7 s / 免提权</span>'),
        ("宿主注册", "读安装日志的 <code>-- Run entry --</code>；再单独跑 <code>nmhost --register</code>",
         "注册键写成、返回 0",
         '<span class="warn">失败 · rc=1 / os error 5（沙箱 reg.exe 黑名单）</span>'),
        ("MCP 挂载", "把 <code>…-mcp.exe</code> 用 stdio 连上，列工具",
         "工具列表出现，字段与文档一致",
         '<span class="ok">通 · 6 工具 / 1 只读</span>'),
        ("MCP 端到端（12-20 补测）", "GUI 在跑 + <code>api on</code> 后用 MCP <code>add_download</code> 下一个 3 MiB 文件，再 <code>list_downloads</code> / <code>remove_downloads</code>",
         "状态到 Complete、字节数与 SHA-256 对得上、列表可清理",
         '<span class="ok">通 · 1.5 s Complete · SHA-256 一致</span>'),
        ("GUI 首屏", "启动 <code>misterdownloadmanager.exe</code>，截 1440×900", "分类树与下载列表正常渲染", '<span class="warn">半测：窗口起（标题/句柄/42 MB），截不了图</span>'),
        ("大文件分段", "下一个 ≥ 1 GB 的文件，8 / 16 / 32 连接各一次", "速度随连接数上升，段数与文件分块一致", '<span class="null">—</span>'),
        ("断点续传", "下到 50% 用 Ctrl+C 中断，再 <code>resume</code>", "从断点继续，最终 SHA 与源一致", '<span class="null">—</span>'),
        ("浏览器接管", "装扩展 → 点一个下载链接", "下载落到 MDM 而不是浏览器", '<span class="null">—</span>'),
        ("视频链路", "<code>install-ytdlp</code> + <code>video-get</code>", "签名校验通过，视频与音轨合并成功", '<span class="null">—</span>'),
        ("带校验下载", "<code>--checksum sha256:…</code> 故意给错值", "拒绝落盘或报错，不静默通过", '<span class="null">—</span>'),
    ])

    p["s6note2"] = "跑完一项填一格。判据写在跑之前，避免事后找理由。"
    p["s6extra"] = ('\n    <p class="source">→ 12-20 又填上一格：MCP 从「握手」走到「真下一个文件并校验一致」。'
                    '三条失败/待测里最要紧的仍是<b>宿主注册</b>（卡在沙箱，不是程序问题）与<b>带校验下载·故意给错值</b>。</p>')

    p["footnote"] = "2026-12-12 两条路径均实测：安装 3.7 s / 免提权；12-20 GUI 起窗 + MCP 端到端实下 3 MiB"
    p["ver"] = "v0.5.2"

    return projects
