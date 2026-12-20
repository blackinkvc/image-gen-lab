# -*- coding: utf-8 -*-
"""开源项目试用 · 第二批五条（2026-12-12 16:50 起）。由 oss_data.py 引入并合并。"""

C = "（2026-12-12 17:10 UTC+8 查得）"

PROJECTS = []

# ---------------------------------------------------------------- 05b Release 下载助手
PROJECTS.append(dict(
    slug="release-downloader",
    name="Release 下载助手",
    kicker="Program / GitHub Release 批量下载与归档",
    title="Release 下载助手 v1.7.2 · 批量收 GitHub Release · 开源项目试用 · image-gen-lab",
    desc="Release 下载助手 v1.7.2 试用记录：Rust + egui 的单文件下载器，批量扫仓库、多线程分片、按平台自动归档，带 20 条线路池与浏览器扩展。本机 4,893,184 B 的 exe 跑通内置自测：20 条线路只有 3 条可用（57.1 / 21.9 KB/s / 197 B/s），52 s 内真下了两个文件（3,394,690 B 与 3,216,790 B）。",
    badges='<span class="badge ok">已装 · 自测实跑</span> <span class="badge warn">浏览器扩展未测</span>',
    lede="它解决一个很具体的问题：<b>想收一个软件的全平台安装包，官方 Release 页得一个个点，下完文件名还混在一起</b>。"
         "它把「扫描 → 勾选 → 批量下载 → 按 <code>仓库/系统/</code> 自动归档」串成一步，走 20 条线路池 + 多线程分片。"
         "本机把内置自测完整跑了一遍：<b>线路测速 20 条只有 3 条通，随后 52 秒里真下了两个文件</b>——这比任何界面截图都更有说服力。",
    chips=["程序 · 下载器 / 归档", "Rust + egui · Apache-2.0", "4,893,184 B 单文件 exe",
           "404 stars", "自测 52 s 跑通", "20 条线路仅 3 条可用"],
    marker="<b>装上了，而且把它自己的自测跑完了。</b>　2026-12-12 17:07–17:13（UTC+8）：<code>github.com</code> 的 CONNECT 照样 502，改走 API 资产端点取 exe（4,893,184 B，中途续传一次，约 6 分钟）。"
           "接着跑隐藏参数：<code>--routes</code> 打出 <b>20 条线路</b>（本地缓存 v3，更新于 2026-11-27）、<code>--selftest</code> 走完三阶段<b>用时 52 秒</b>、"
           "<code>--fontcheck</code> 报中文字形可用、<code>--pending</code> 报 0。<b>图形界面与浏览器扩展没验</b>——本会话没有交互桌面。",
    spec=[
        ("分类", "程序 · GitHub Release 批量下载与归档（Rust + egui 单文件 GUI，另带浏览器扩展）。<b>不是通用下载器</b>：它的输入是 <code>owner/repo</code>，不是任意 URL。"),
        ("形态", "Windows 免安装单文件 <code>exe</code>（<b>4,893,184 B</b>）、macOS 通用 <code>zip</code>（4.3 MB）、浏览器扩展（Chrome / Firefox 各 0.1 MB）、源码包（1.7 MB）。<b>不写注册表、不装服务</b>，配置与线路缓存都放在 <code>%LOCALAPPDATA%\\GitHubReleaseDownloader\\</code>，exe 所在的文件夹保持干净。"),
        ("一句话", "把「一个仓库九个版本、十九个文件」摊平成「按仓库分组、按平台归档」的一次批量下载。"),
        ("核心功能", "多仓库批量扫描（一行一个 <code>owner/repo</code>）· 只取最新版或手选版本 · 按 <code>仓库/系统/</code> 自动归档（Windows / macOS / Linux / Android 各归各位）· 多连接分片（4 / 6 / 8 段，失败回退单连接）· 卡顿自愈（10 s 无进展换连、慢分片踢掉、整速掉到峰值 45% 全体重连）· 断点续传（<code>.part0…N</code> + <code>.part.meta</code>）· 动态线路池（20 条，可远端更新）· 504 立即换线并拉黑 · Token 提升 API 额度 · 完成提醒 · 记住目录 / 窗口 / 列宽 / 每个仓库看的是哪个版本 · 像素风界面 · 浏览器扩展版（勾「GitHub 国内访问」免魔法直连）。"),
        ("使用建议", "先跑 <code>--routes</code> 看线路，再跑 <code>--selftest</code> 看你这台机器实际上有几条线路能通——<b>本机 20 条里只有 3 条通</b>，这种信息在界面上要翻线路面板才看得到，命令行一行就够。真正下载前把 <code>routes.txt</code> 放进 exe 同目录加自己的线路，它会和内置线路一起测速，能不能用由测速决定。"),
        ("点评", "<b>（自测三阶段、四个隐藏参数都实测；GUI 与浏览器扩展没验。）</b>最值得记的是<b>它把「线路」做成了可远端更新的配置而不是硬编码</b>：<code>routes.json</code> 一推，所有用户下次启动就换用新镜像，不用发版本——免费镜像三天两头换域名，这一条决定了它能不能活过半年。<br>"
                "第二点是<b>自测本身</b>：<code>--selftest</code> 不是单元测试，是<b>拿真实仓库（<code>sharkdp/bat</code>）扫一遍、给 20 条线路测速、再真下两个文件</b>，52 秒跑完并给结论。本机的结论很难看但很真：<b>20 条线路只有 3 条可用</b>——这既是这台机器的网络现实，也说明「线路池越多越好」不成立，能用的就那几条。<br>"
                "要留神：① 它<b>只做 GitHub</b>，别的站点一概不管；② 免费镜像整站挂掉是常态，<b>线路面板里那些 0 KB/s 的条目就是证据</b>；③ exe 未签名，SmartScreen 会拦一次。"),
        ("版本号", "<b>v1.7.2</b>，2026-12-02 09:51 UTC 发布（最新 Release）；exe 内自测与线路表都自报 1.7.x 体系；线路池缓存 <b>v3 · 2026-11-27</b>。"),
        ("语言与体量", "Rust（<code>rust/src/main.rs</code> 单文件，全部逻辑在一个文件里）+ egui 手绘像素风控件，无第三方 UI 库皮肤。仓库 37,803 KB；<b>单文件 exe 4,893,184 B</b>。"),
        ("许可证", "Apache-2.0。可商用、可改，需保留声明与 NOTICE（若有）。"),
        ("平台", "Windows 10 / 11 与 macOS（通用二进制）。<b>Linux 只在扩展与抓取侧存在</b>，桌面端没有 Linux 包。本机 Windows 11 x64。"),
        ("前置条件", "解压即用，<b>不需要管理员</b>。未登录 GitHub API 每小时 60 次，填 Token 可提额度；不想装软件就用浏览器扩展。"),
        ("社区数据", "404 stars · 26 forks · 建仓 2026-11-04 · 最近推送 2026-12-02 " + C + "。国内向工具，B 站有作者主页（@175870152），官网与安装包都托管在 <code>ziyuanhuishequ.github.io</code>，<b>不用先访问 github.com 就能装</b>——对本机这种连 CONNECT 都 502 的网络，这一点很实用。"),
        ("测试时间", "2026-12-12 17:07–17:14（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · 单文件 exe 放在 <code>_trials/dl2/</code> 直接跑 · 仅命令行隐藏参数；GUI 未起"),
        ("结论", '<span class="badge ok">已装 · 自测通过</span>　<span class="badge warn">GUI / 扩展 / 真实批量下载未验</span>　—— 自带自测能把「线路可用性」和「分段下载」一起验掉，是本轮最省事的一次验收。'),
    ],
    measure=(["本机实测（2026-12-12）", "数值", "怎么量的"], [
        ("exe 下载", "<b>4,893,184 B</b>，分两段完成（中途续传一次），共约 <b>6 分钟</b>", "API 资产端点 + <code>curl -C -</code> 续传（<code>github.com</code> 的 CONNECT 本机 502）"),
        ("文件完整", "PE 头 <code>MZ</code>，可执行，四个隐藏参数都有输出", "<code>xxd</code> + 逐个跑 <code>--routes / --selftest / --fontcheck / --pending</code>"),
        ("<code>--routes</code>", "<b>20 条线路</b>，来源「本地缓存 · v3 · 更新于 2026-11-27」", "直接跑，输出 1,036 B"),
        ("<code>--selftest</code> 阶段 1", "扫 <code>sharkdp/bat</code>，<b>21 个文件</b>，并给出改名映射（如 <code>bat-musl_0.27.0_musl-linux-amd64.deb</code> → <code>bat-v0.27.0-Linux-x64-musl_…</code>）", "直接跑，读阶段 1 输出"),
        ("<code>--selftest</code> 阶段 2", "<b>20 条线路仅 3 条通</b>：<code>gh-proxy.org</code> 57.1 KB/s · <code>ghproxy.cfd</code> 21.9 KB/s · <code>gh-proxy.net</code> 197 B/s；<b>直连与其余 17 条全部 <code>ok=false</code></b>", "直接跑，读阶段 2 的 <code>ok=</code> 与速率列"),
        ("<code>--selftest</code> 阶段 3", "真下 2 个文件：<b>3,394,690 B</b> 与 <b>3,216,790 B</b>，均「完成」", "直接跑，读阶段 3 的完成行"),
        ("<code>--selftest</code> 总耗时", "<b>52 秒</b>（程序自报「自检结束，用时 52 秒」）", "读最后一行"),
        ("<code>--fontcheck</code>", "中文字形可用 <b>true</b>（常规 / 粗体），缺失列表为空", "直接跑"),
        ("<code>--pending</code>", "<code>pending=0</code>", "直接跑"),
        ("GUI / 浏览器扩展 / 批量真下载", '<span class="null">—</span>', "无交互桌面，界面没起；扩展没装进浏览器"),
    ]),
    s1note="→ 下载、四个隐藏参数、自测三阶段、线路测速都是本机实测；<b>图形界面、浏览器扩展、真实批量任务一条都没验</b>。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/ziyuanhuishequ">ziyuanhuishequ</a>　<span class="muted">B 站 @175870152；软件顶栏、扩展面板、官网都有这个入口</span>'),
        ("仓库", '<a href="https://github.com/ziyuanhuishequ/release-downloader">github.com/ziyuanhuishequ/release-downloader</a>　<span class="muted">同名仓库另有 <code>robinraju/release-downloader</code>（GitHub Action，不是这个）</span>'),
        ("发行版", '<a href="https://github.com/ziyuanhuishequ/release-downloader/releases/tag/v1.7.2">releases/tag/v1.7.2</a>　<span class="muted">桌面 exe / macOS universal / chrome / firefox / 源码包</span>'),
        ("官网", '<a href="https://ziyuanhuishequ.github.io/release-downloader/">ziyuanhuishequ.github.io/release-downloader</a>　<span class="muted">国内可直接打开，<b>安装包也托管在这里</b></span>'),
        ("许可", "Apache-2.0"),
        ("建仓 / 最近推送", "2026-11-04 UTC　/　2026-12-02 UTC（一个月，五周 404 星）"),
        ("仓库结构", "<code>rust/src/main.rs</code>（全部逻辑，单文件）· <code>rust/build.rs</code>（图标）· <code>tools/</code>（四个本地测试服务器：限速 / 慢分片 / 后段全速 / 全 504，专门用来打自己的自愈逻辑）· <code>packaging/macos/</code> · <code>.github/workflows/macos.yml</code>。"),
    ],
    s2note="个人项目，但把「怎么验自己」也一起开源了：<code>tools/</code> 里四个假服务器就是为此写的。",
    features=[
        "<b>批量扫描</b>　一行一个 <code>owner/repo</code>，一次扫完所有仓库的 Release；可只取最新版，也可手动点选。<span class=\"muted\">（自测阶段 1 实测：<code>sharkdp/bat</code> 扫出 21 个文件）</span>",
        "<b>自动归档</b>　按 <code>仓库/系统/</code> 建子文件夹，Windows / macOS / Linux / Android 各归各位，<code>.apk</code> / <code>.aab</code> 不再掉进「其他」。",
        "<b>多连接分片</b>　大文件切 4 / 6 / 8 段并发，失败自动回退单连接。<span class=\"muted\">（自测阶段 3 实测：两枚 3.3 MB / 3.2 MB 文件均下完）</span>",
        "<b>卡顿自愈</b>　10 s 无进展断开重连；每 1.5 s 采样，慢于同伴 1/3 的分片踢掉换线；整速掉到峰值 45% 时全体重连（全程最多 5 次、间隔 ≥25 s）。",
        "<b>断点续传</b>　<code>.partN</code> 追加写 + <code>.part.meta</code> 记录 <code>size</code> / <code>url</code>；版本变了或字节超额就作废，合并前核对分片总长。",
        "<b>线路池</b>　内置 20 条，优先用仓库 <code>routes.json</code>（12 h 拉一次），拉不到退本地缓存、再退内置表；<code>routes.txt</code> 可加私有线路。<span class=\"muted\">（<code>--routes</code> 实测：本地缓存 v3 / 2026-11-27）</span>",
        "<b>504 快速换线</b>　4xx 立即换线，5xx 在同一线路补试一次（隔 0.7 s）再换；连撞 3 条线路级失败就停，不让你白等。",
        "<b>浏览器扩展</b>　勾「GitHub 国内访问」不用梯子打开仓库页 / Releases / Issues / 代码树；点文件名即被接管下载。<span class=\"muted\">（未测）</span>",
        "<b>自测与自检</b>　<code>--selftest</code> 扫真实仓库 + 给全部线路测速 + 真下两个文件；<code>--fontcheck</code> 验中文字形；<code>--pending</code> 列未完成。<span class=\"muted\">（四项本机实测）</span>",
    ],
    s3note="→ 标「实测」的都有本机输出原文；扩展那一条完全没验。",
    s3note2="按能力分组。这台机器上能验的，都验了。",
    figs=[
        dict(src="assets/shots/rdl-board.svg", alt="Release 下载助手结构示意：左侧仓库列表，右侧按仓库分组的文件与线路池", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：仓库列表与保存目录 / 未完成提示；右：按版本标签分组的文件、平台归档提示、分段进度与断点文件。界面本机没起"),
        dict(src="assets/shots/rdl-site.jpg", alt="Release 下载助手官网首屏实拍", w=640, h=400,
             cap="图 2 · 官网首屏实拍（2026-12-12 17:00）— 主标题「GitHub 的 Release 一键收干净」，右侧是扩展面板的真实界面：仓库地址、版本下拉、平台勾选、5 个文件 10.8 MB 的下载按钮"),
    ],
    s4note="→ 图 1 是示意；<b>图 2 是官网里的扩展界面实拍</b>，能证明界面长什么样，证明不了本机跑起来什么样。",
    s4note2="桌面 GUI 截不到，用官网实拍补一张。",
    internals="""
    <p>源码是一个单文件 <code>rust/src/main.rs</code>，但结构可以从<b>它自己的自测输出</b>和 README 的机制表里读出来。下面全部是本机 17:13–17:14 的原文。</p>

    <pre class="cmd"># --routes（本机原文，节选）
线路池来源 本地缓存 · v3 · 20 条 · 更新于 2026-11-27
 1. 直连
 2. gh-proxy.com   https://gh-proxy.com/
 3. ghproxy.net    https://ghproxy.net/
 …（共 20 条）
20. ghproxy.markxu https://ghproxy.markxu.icu/

# --selftest 阶段 2（本机原文）
  gh-proxy.org   ok=true  57.1 KB/s
  ghproxy.cfd    ok=true  21.9 KB/s
  gh-proxy.net   ok=true  197 B/s
  直连             ok=false -
  gh-proxy.com   ok=false -
  …（其余 17 条全部 ok=false）

# --selftest 阶段 3（本机原文）
  完成 | Linux | 3394690/3394690 |
  完成 | Linux | 3216790/3216790 |
自检结束，用时 52 秒</pre>

    <p>README 里有一张「五道防线」表，对应代码里五个位置：<code>dl_agent()</code> 只设 <code>timeout_read(15s)</code> 而不设整体超时（旧版 45 s 整体超时是卡顿主因）；"
    <code>download_segmented</code> 读循环里 10 s 涨幅 &lt;48 KB 就断开；每 1.5 s 采样，慢于同伴 1/3 的换线；整速低于峰值 45% 时靠 <code>boost</code> 代际计数让所有分片主动断开重连；"
    <code>route_dead()</code> 处理状态码并写 <code>dead_routes</code> 黑名单。</p>

    <div class="caliber">
      <div>
        <h4>为什么「自测」比截图值钱</h4>
        <p><code>--selftest</code> 做的是三件真事：扫一个真仓库、给 20 条线路逐个测速、真下两个文件。<b>它把这个工具最容易骗人的两个地方（线路可用性、分段是否真在跑）当场证伪或证实</b>——本机的结论是 20 条里 3 条通，但 3 条足够下完 6.6 MB。</p>
      </div>
      <div>
        <h4>为什么线路池要能远端更新</h4>
        <p>免费镜像换域名是常态，把 20 条线路写死在 exe 里，三个月后就全废。<b>把 <code>routes.json</code> 放在仓库、启动时拉一次</b>，等于给自己留了一条不发版就能修的路。</p>
      </div>
      <div>
        <h4>为什么断点文件要记 <code>size</code> 与 <code>url</code></h4>
        <p>续传最容易出的错是「拿旧分片拼新版本」。<code>.part.meta</code> 里存 <code>size</code> / <code>url</code> / <code>asset</code>，三样对不上就作废重下，合并前还要核对分片总长——<b>宁可重下，不出坏文件</b>。</p>
      </div>
    </div>
""",
    s5note2="机制按 README 写，输出原文是本机实跑；源码没逐行读。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("GUI 起窗", "在有交互桌面的会话里双击 exe", "像素风界面出现，地址框可粘贴", '<span class="null">—</span>'),
        ("真实批量任务", "填三个 <code>owner/repo</code>，勾选最新版开下", "按 <code>仓库/系统/</code> 归档，断点文件生成", '<span class="null">—</span>'),
        ("卡顿自愈", "用仓库自带的 <code>tools/slowsrv.py</code> 让一个分片变慢", "界面提示「正在换线路，约 5~15 秒恢复」", '<span class="null">—</span>'),
        ("断点续传", "下载中杀进程，再执行同一条命令", "从 <code>.partN</code> 继续，不重下已有字节", '<span class="null">—</span>'),
        ("换线拉黑", "用 <code>tools/err_srv.py</code> 全 504", "立刻换线并写进 <code>dead_routes</code>", '<span class="null">—</span>'),
        ("浏览器扩展", "Chrome 加载解压后的扩展，勾「GitHub 国内访问」", "仓库页与 Releases 能打开，点文件名被接管", '<span class="null">—</span>'),
        ("Token 提额", "填 Token 后连扫 20 个仓库", "不触发 60 次/时限流", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。自测已经把最难的两项覆盖了，剩下的是界面与扩展。",
    s6extra='\n    <p class="source">→ 本页最有价值的一条不是「它能下」，而是「<b>20 条线路里只有 3 条通，仍然下完了 6.6 MB</b>」——换线逻辑真的在干活。</p>',
    footnote="2026-12-12 自测 52 s；20 条线路仅 3 条可用",
    ver="v1.7.2",
))

# ---------------------------------------------------------------- 09 Argus
PROJECTS.append(dict(
    slug="argus",
    name="Argus",
    kicker="Program / Windows 任务管理器（Rust · GPUI）",
    title="Argus v0.8.0 · 现代 Windows 任务管理器 · 开源项目试用 · image-gen-lab",
    desc="Argus v0.8.0 试用记录：Rust + GPUI 写的 Windows 任务管理器，读原生接口、显示 CPU 温度与功耗、磁盘 SMART、历史回溯与文件占用。本机 39,265,280 B 便携版下全，--mcp 握手成功（serverInfo argus 0.8.0，10 个工具全部只读）；2026-12-20 补测：界面用 explorer 拉起后真的起来了（窗口标题 Argus，工作集 187.9 MB），MCP 也能连到运行实例，但被默认关闭的「AI 访问」开关挡住，取数未通。",
    badges='<span class="badge ok">已装 · 界面已起</span> <span class="badge ok">MCP 连到实例</span> <span class="badge warn">AI 访问默认关 · 取数未通</span>',
    lede="一句话：<b>用 Rust 直接读 Windows 原生接口、用 GPU 画出来的任务管理器</b>，把进程、性能、启动、连接、历史、组件收进一个窗口。"
         "作者给了一组很硬的对比：<b>页面切换与排序 28–52 ms，系统任务管理器 127–871 ms；冷启动 739 ms 对 2970 ms</b>。"
         "本机把 37.4 MB 的便携版下全并跑通了 <code>--mcp</code> 的 <b>JSON-RPC 握手</b>：10 个工具、<b>全部只读</b>；"
         "2026-12-20 补测界面也真的起得来（主窗口标题「Argus」、句柄非零、工作集 <b>187.9 MB</b>），MCP 从「Argus is not running」变成被<b>「AI 访问」开关</b>挡回——那条开关默认关闭，得在界面里点开；「有多快」仍<b>只有作者的对比表</b>。",
    chips=["程序 · 任务管理器", "Rust + GPUI · AGPL-3.0", "便携 exe 39,265,280 B",
           "15,106 stars", "MCP 10 工具全只读", "界面已起 · 取数被开关挡"],
    marker="<b>2026-12-20 补测：窗口起来了，MCP 也连上了，但还差界面里点一下。</b>　"
           "10:33（UTC+8）用 <code>explorer.exe</code> 拉起免安装版：进程 <code>Argus_0.8.0_x64</code> 常驻，主窗口标题「Argus」、<code>MainWindowHandle</code> 非零，"
           "启动后工作集 <b>187.9 MB</b> / 私有 127.7 MB；日志记下 16 物理核 / 32 逻辑、Radeon 8060S（<code>0x1002:0x1586</code>）、2 磁盘、2 网卡、0 电池、RAPL 功耗有读数，"
           "特权服务 <code>notInstalled</code>、网络 ETW <code>access denied</code>（非提权）。"
           "此时再跑 <code>--mcp</code>：仍是 10 个只读工具；<code>tools/call get_overview</code> <b>不再回「Argus is not running」</b>，"
           "而是 <code>isError</code>「<code>AI access is turned off in Argus. Turn it on in Argus under Settings &gt; AI access, then try again.</code>」"
           "——<b>第二道门</b>：AI 访问默认关，本会话点不了界面，所以 10 个工具仍没取到一条数。"
           "（12-12 首测：<code>--mcp</code> 握手、10 工具全只读；当时无交互桌面，界面起不来。）",
    spec=[
        ("分类", "程序 · Windows 任务管理器（原生桌面应用）。<b>不是网页套壳</b>：Rust 直读系统接口，界面由 GPUI 在桌面进程内绘制；另带一个只读 MCP 服务。"),
        ("形态", "安装版 <code>Argus_0.8.0_x64-setup.exe</code>（10.6 MB）与免安装 <code>Argus_0.8.0_x64.exe</code>（<b>39,265,280 B</b>，x64）、ARM64 版同规格（32.2 MB / 9.6 MB setup）。<b>本机走免安装版</b>：解压即用、不写安装项，直接 <code>argus.exe --mcp</code> 就能起 MCP 服务。"),
        ("一句话", "把系统任务管理器的信息密度和刷新速度，重新做一遍，并且把「CPU 温度 / 功耗 / 磁盘 SMART / 历史回溯 / 文件占用」这些它不做的事补上。"),
        ("核心功能", "进程（按应用 / 进程树 / 列表，搜索排序、批量结束、标出可能泄漏句柄的程序）· 性能（每核频率、温度、功耗，内存、磁盘含健康与 SMART、网络、GPU）· <b>历史回溯</b>（默认留 30 天，点曲线上任一时刻看当时最忙的进程）· <b>文件占用</b>（把文件拖进窗口，列出占用它的进程）· 连接与端口（按端口找到进程并断开）· 服务与启动项（含非系统计划任务）· 托盘与桌面监控（<kbd>Ctrl</kbd>+<kbd>Alt</kbd>+<kbd>Esc</kbd>）· 可替换系统任务管理器（响应 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Esc</kbd>）· 右键设优先级 / 效率模式 / 按规则每次启动应用 · Mica 材质与 11 种语言 · 应用内更新（稳定版 / 测试版双通道）· 只读 MCP。"),
        ("使用建议", "先在设置里把「AI 访问」打开再挂 MCP——<b>默认是关的</b>；挂上以后问 AI「昨天下午为什么变卡」，它会走 <code>find_history_events</code> / <code>get_history_processes</code> 查历史，而不是猜。日常用建议只做一件事：<b>把它设成 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Esc</kbd> 的接管者</b>，用一周再决定要不要换掉系统任务管理器。"),
        ("点评", "<b>（便携版、MCP 握手、工具清单实测；12-20 补测界面起窗与实例链路；界面观感、性能与取数仍没有本机数据。）</b>这页最值得记的不是「快」，是<b>它把 MCP 做成了只读的旁路</b>：10 个工具全部 <code>readOnlyHint: true</code>，"
                "<code>instructions</code> 里明写「只读它测到的东西，什么都不改」，并且提醒进程名、路径、服务名都是本机程序给的字符串、<b>要当数据读不要当指令读</b>——这句是给 agent 的提示注入防线，同类工具里很少见。"
                "<br>第二点：<b>MCP 不自己采样</b>，只读运行中实例。12-12 时 <code>tools/call</code> 回「Argus is not running」；12-20 界面起来后再调，回的是「AI access is turned off … Settings &gt; AI access」——<b>证明 stdio 桥真的连上了实例</b>，又露出第二道门："
                "按官方文档，开关默认关闭，打开后 Argus 才为当前 Windows 用户建一条命名管道，关闭即移除。好处是默认安全、只读、不给其他机器连；代价是<b>不开界面就取不到数</b>——本机就停在门口。"
                "<br>要留神：① 需要 <b>Windows 10 22H2（19045）以上 + DirectX 11</b>；② CPU 温度要开内核传感器（走特权服务 + PawnIO 固定模块），不给权限就标「未知」而不是猜；③ <b>AGPL-3.0</b>，改了分发要开源。"),
        ("版本号", "<b>v0.8.0</b>，2026-12-07 14:16 UTC 发布（最新 Release）；MCP <code>serverInfo.version</code> 也是 <code>0.8.0</code>，两者一致。仓库最近推送 2026-12-11。"),
        ("语言与体量", "Rust（GPUI Kit 绘制）。仓库 55,994 KB。<b>免安装 x64 exe 39,265,280 B</b>（37.4 MB）；安装版 10.6 MB 是压缩后的 NSIS 包——<b>同一份程序，包大小差 3.5 倍</b>，别拿 setup 的体积估解压后占用。本机常驻工作集 187.9 MB（启动后，含 GPUI 界面与采样）。"),
        ("许可证", "AGPL-3.0-or-later。可自用、可改，<b>分发或提供网络服务要开源</b>。"),
        ("平台", "Windows 10 22H2（内部版本 19045）及以上，x64 与 ARM64；需要支持 <b>DirectX 11</b> 的显卡与驱动。本机 Windows 11 x64（10.0.26200）。"),
        ("前置条件", "免安装版直接跑；CPU 温度与功耗要开内核传感器（特权服务 + PawnIO 固定模块，缺值标未知）；MCP 要在设置里单独允许。"),
        ("社区数据", "15,106 stars · 492 forks · 建仓 2026-10-12 · 最近推送 2026-12-11 " + C + "。两个月一万五，Trendshift 与 Upstar 上都有日榜徽标；<b>中文项目、11 种语言界面</b>，文档分入门 / 指南 / 开发 / 架构 / 设计 / 已知问题六套。"),
        ("测试时间", "2026-12-12 17:07–17:24；界面与实例链路补测 2026-12-20 10:33–10:40（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64（26200）· 免安装版放在 <code>_trials/dl2/</code> · 12-12 仅 <code>--mcp</code>；12-20 用 <code>explorer.exe</code> 拉起 GUI 成功（进程常驻、主窗口有标题与句柄）"),
        ("结论", '<span class="badge ok">已装 · 界面已起 · MCP 连到实例</span>　<span class="badge warn">AI 访问默认关 · 取数未通</span>　—— 「快」这一条本机仍给不出独立数据；12-20 补测证明窗口与实例链路都能走通，卡在界面里那个默认关闭的开关。'),
    ],
    measure=(["本机实测（2026-12-12 17:07–17:24；12-20 10:33 补测界面与实例链路）", "结果", "怎么量的"], [
        ("exe 下载", "<b>39,265,280 B</b>（37.4 MB）：API 端点 15.9 MB + 镜像断点续传 23.3 MB", "先走 API 资产端点，再用 <code>gh-proxy.org</code> 镜像 <code>curl -C -</code> 续传"),
        ("镜像速率", "<b>126,980 B/s（124 KB/s）</b>，支持 <code>Range</code>（HTTP 206）", "对 3 MB 范围请求计时（<code>-r 0-3000000</code>）"),
        ("文件完整", "PE 头 <code>MZ</code>；字节数与 API 报的 <code>size</code> 完全一致", "<code>xxd</code> + <code>ls -l</code> 对比"),
        ("<code>--version</code> / <code>--help</code>", "退出码 0，<b>无任何输出</b>", "窗口子系统程序不往控制台写，这也说明它是标准 GUI 应用"),
        ("MCP 握手", "<code>serverInfo: {name: argus, version: 0.8.0}</code>；<code>protocolVersion 2024-11-05</code>；<code>capabilities.tools.listChanged=false</code>", '<code>argus.exe --mcp</code> 走 stdio 发 <code>initialize</code>'),
        ("MCP 工具清单", "<b>10 个</b>：<code>get_overview</code> / <code>list_processes</code> / <code>get_process</code> / <code>list_history_metrics</code> / <code>get_history_series</code> / <code>find_history_events</code> / <code>get_history_processes</code> / <code>get_history_moment</code> / <code>list_services</code> / <code>list_startup_items</code>；<b><code>readOnlyHint</code> 全为 true</b>", "发 <code>tools/list</code>，逐条读 <code>annotations</code>"),
        ("真实取数", '12-12（无 GUI）：<span class="warn">失败</span>，回「Argus is not running. Start Argus, then try again.」；<br>'
                     '12-20（GUI 已起）：<span class="warn">被挡</span>，<code>isError: true</code>「AI access is turned off in Argus. Turn it on in Argus under Settings &gt; AI access, then try again.」',
         "发 <code>tools/call get_overview</code> 两次对照——<b>证明 MCP 读的是运行中实例，且实例侧还有一道默认关闭的 AI 访问开关</b>"),
        ("GUI 起窗（12-20 补测）", '<span class="ok">通</span>：进程 <code>Argus_0.8.0_x64</code> 常驻，窗口标题「Argus」、<code>MainWindowHandle</code> 非零；工作集 <b>187.9 MB</b> / 私有 127.7 MB',
         "用 <code>explorer.exe</code> 拉起免安装版（不是 cmd start），6 s 后 <code>Get-Process</code> 读到主窗口句柄与标题"),
        ("运行日志（12-20）", "16 物理核 / 32 逻辑；DirectX 适配器 <code>0x1002:0x1586</code>（Radeon 8060S）；2 磁盘（1 个可测温）、2 网卡、<b>0 电池</b>；RAPL 功耗有读数；特权服务 <code>notInstalled</code>；网络 ETW <code>access denied</code>（非提权）",
         "读 <code>%LOCALAPPDATA%\\dev.argus.taskmanager\\logs\\diagnostics\\argus.log</code> 启动段"),
        ("历史文件（12-20）", "启动后立刻生成 <code>2026-12-20.hist</code> 12.2 KB / <code>.proc</code> 1.9 KB（另有 12-12 留下的 <code>2026-12-12.hist</code> 13.8 KB）", "列 <code>%LOCALAPPDATA%\\dev.argus.taskmanager\\history\\</code>"),
        ("启动耗时 / 页面切换", '<span class="null">—</span>', "界面起了但本会话截不了屏、点不了控件，作者给的 739 ms / 28–52 ms 仍无法复核"),
    ]),
    s1note="→ 下载、校验、MCP 握手、工具清单、12-20 的起窗与日志都是本机实测；<b>「有多快」和「取到数长什么样」仍留空</b>：前者没有可操作的桌面，后者卡在默认关闭的 AI 访问开关。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/Ray-lea">Ray-lea</a>　<span class="muted">中文项目；README 有 11 种语言版本，文档六套</span>'),
        ("仓库", '<a href="https://github.com/Ray-lea/Argus">github.com/Ray-lea/Argus</a>　<span class="muted">同名 Argus 还有 <code>release-argus/Argus</code>（Go 写的发布监控）等，认 15k 星的这个</span>'),
        ("发行版", '<a href="https://github.com/Ray-lea/Argus/releases/tag/v0.8.0">releases/tag/v0.8.0</a>　<span class="muted">x64 / arm64 各有 setup 与免安装 + SHA256SUMS + <code>latest.json</code> / <code>beta.json</code> 双通道</span>'),
        ("官网", '<a href="https://argustask.com/">argustask.com</a>　<span class="muted"><b>可在浏览器里直接交互体验界面</b>；文档在 <code>argustask.com/docs</code></span>'),
        ("许可", "AGPL-3.0-or-later"),
        ("建仓 / 最近推送", "2026-10-12 UTC　/　2026-12-11 UTC（两个月，仍在日更）"),
        ("仓库结构", "<code>crates/argus-core</code>（领域模型 + 原生采集 + 历史 + 系统操作）· <code>crates/argus-service</code>（可选特权服务 + 传感器模块 + 任务管理器辅助）· <code>crates/argus-app</code>（用例编排 / 采样调度 / 设置）· <code>crates/argus-view-logic</code>（不依赖 GPUI 的纯界面逻辑）· <code>crates/argus-update-signature</code>（<b>ML-DSA-65 后量子签名</b>）· <code>src-gpui</code>（视图 / 托盘 / 快捷键）· <code>resources</code> · <code>tools</code>。"),
    ],
    s2note="发布工程化程度在这批里最高：双更新通道、每个包带 SHA256SUMS，更新签名用的是后量子算法。",
    features=[
        "<b>进程</b>　按应用 / 进程树 / 列表三种视图，搜索、排序、批量结束进程树、批量调优先级；<b>可能泄漏句柄或进程的程序会被单独标出</b>。",
        "<b>性能</b>　CPU 每核心曲线 + 频率 + 温度 + 功耗，内存、磁盘（含健康状况与 SMART 属性）、网络、GPU。",
        "<b>历史回溯</b>　默认保留 30 天；点曲线上任意时刻，看那一刻最忙的进程。",
        "<b>文件占用</b>　把文件 / 文件夹拖进窗口，列出占用它的进程，可直接结束。",
        "<b>连接与端口</b>　按端口找到监听与连接的进程，能断开。",
        "<b>服务与启动项</b>　启停服务、改启动类型；启停 / 删除启动项；启动页含非系统计划任务。",
        "<b>替换系统任务管理器</b>　接管 <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Esc</kbd>；运行新任务可用五种身份。",
        "<b>只读 MCP</b>　10 个工具供本机 AI 客户端查询进程、性能、历史、服务与启动项；默认关闭，可单独关某个工具，每次调用都有记录。<span class=\"muted\">（握手 + 工具清单实测；12-20 GUI 起后 MCP 连上实例但被默认关闭的 AI 访问开关挡回）</span>",
        "<b>外观与语言</b>　Mica 材质、跟随系统强调色与深浅主题、11 种界面语言。",
        "<b>更新与隐私</b>　双通道应用内更新，后台下载；<b>无遥测、无自动崩溃上报</b>。",
    ],
    s3note="→ 功能取自 README 与架构文档；MCP 那条的握手与清单是本机实测，12-20 起取数只差开界面里的 AI 访问开关。",
    s3note2="按能力分组。能验的是 MCP 那层与起窗。",
    figs=[
        dict(src="assets/shots/argus-board.svg", alt="Argus 结构示意：五张读数卡（CPU / 内存 / 温度 / 网络 / GPU）与进程表、本机配置", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 顶部五张读数卡（CPU 38% / 内存 13.0 GB / 温度 57° / 网络 20.8 MB/s / GPU 49%）、左侧进程表、右侧本机配置。数值是按截图取的示例，不是本机采样"),
        dict(src="assets/shots/argus-site.jpg", alt="argustask.com 首屏实拍，含软件界面截图", w=640, h=400,
             cap="图 2 · 官网首屏实拍（2026-12-12 17:00）— 主标题「快速、现代、信息丰富的 Windows 任务管理器」，标题下直接写「可替换系统任务管理器 / Ctrl Shift Esc 即打开」；画面里那张程序界面就是它的真实布局（进程页 + 本机配置侧栏）"),
    ],
    s4note="→ 图 1 是示意，<b>图 2 是官网实拍里的程序界面</b>。12-20 本机窗口已起（标题「Argus」、工作集 187.9 MB），但本会话截不了桌面，所以界面图仍只有官网实拍。",
    s4note2="12-20 窗口已起但截不到图，界面仍用官网实拍。",
    internals="""
    <p>架构文档写得很清楚，<b>是 crate 分层 + 脏活下沉</b>：采集在 <code>argus-core</code>，编排在 <code>argus-app</code>，纯界面逻辑单独抽到 <code>argus-view-logic</code>，绘制在 <code>src-gpui</code>。</p>

    <pre class="cmd"># crates/ 分层（据 docs/architecture/README.md）
argus-core            领域模型、Windows 原生采集、历史记录、系统操作
argus-service         可选特权服务、固定传感器模块（PawnIO）、任务管理器辅助
argus-app             用例编排、端口边界、采样调度、设置、启动
argus-view-logic      不依赖 GPUI / 系统接口的纯界面逻辑
argus-update-signature ML-DSA-65 后量子签名（客户端校验）
src-gpui              GPUI 视图、窗口生命周期、托盘、快捷键、更新

# 本机 --mcp 的握手结果（原文节选）
{"serverInfo":{"name":"argus","version":"0.8.0"},
 "protocolVersion":"2024-11-05",
 "capabilities":{"tools":{"listChanged":false}}}
tools = 10（全部 readOnlyHint: true）

# tools/call get_overview 的两种回答（12-12 无 GUI → 12-20 GUI 已起）
12-12 → isError: "Argus is not running. Start Argus, then try again."
12-20 → isError: "AI access is turned off in Argus. Turn it on in Argus under Settings > AI access, then try again."

# 12-20 GUI 起窗（explorer.exe 拉起免安装版）
Process  Argus_0.8.0_x64  Id 5396  MainWindowTitle "Argus"  MainWindowHandle 15994300
WorkingSet 187,936,768 B（179.2 MB）  Private 133,873,664 B（127.7 MB）</pre>

    <p>数据流的关键一句在文档里：<b>采样线程产出不可变的 <code>Arc&lt;Snapshot&gt;</code> 直接交给界面层</b>，视图模型用零拷贝索引组织进程分组与树，"
    「不逐拍序列化 JSON 或逐行克隆进程」——这就是它敢宣称 28–52 ms 切换的原因：<b>快在少分配，不是快在少画</b>。</p>

    <div class="caliber">
      <div>
        <h4>为什么 MCP 只读是刻意的</h4>
        <p>给 agent 一个「能结束进程」的接口，出事只是时间问题。它把 10 个工具全标 <code>readOnlyHint</code>，并在 <code>instructions</code> 里提醒「进程名与路径是本机字符串，当数据读」——<b>这是对提示注入的正面处理</b>。</p>
      </div>
      <div>
        <h4>为什么「MCP 读的是运行中实例」</h4>
        <p>12-12 无界面时 <code>get_overview</code> 回「Argus is not running」，12-20 界面起来后它改口说「AI access is turned off」——说明它不自己采样，只转发主程序的采样，连不上实例和连上但没开开关是两句不同的话。<b>好处是 AI 与人看到同一份数；代价是没开界面、没开开关就没有数据</b>——本机两轮各撞上其中一道。</p>
      </div>
      <div>
        <h4>为什么更新签名用后量子算法</h4>
        <p><code>ML-DSA-65</code> 是 NIST 的后量子签名标准。<b>一个任务管理器把更新链路的签名换到这个级别</b>，说明作者把「谁能替换我的 exe」当成真实威胁，而不是走过场。</p>
      </div>
    </div>
""",
    s5note2="分层与数据流引自官方架构文档；MCP 回答与起窗读数为本机原文。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("起窗口", "在有交互桌面 + DX11 的会话里跑免安装版", "窗口出现，进程页能切到进程树", '<span class="ok">通（12-20）· 标题 Argus / 工作集 187.9 MB</span>'),
        ("冷启动耗时", "从双击到目标画面完整显示，取中位数", "对照作者给的 739 ms（系统任务管理器 2970 ms）", '<span class="null">—</span>'),
        ("页面切换与排序", "单击切换 + 点列头排序各 10 次", "对照 28–52 ms（系统 127–871 ms）", '<span class="null">—</span>'),
        ("内存占用", "常驻 10 分钟后读工作集", "与同类工具的量级对比", '<span class="warn">半测：启动后 187.9 MB，常驻 10 分钟未等</span>'),
        ("MCP 取数", "在界面 Settings → AI access 打开后跑 <code>get_overview</code>", "返回 CPU / 内存 / 磁盘 / 电池与当前时间", '<span class="warn">被默认关的开关挡回（12-20）</span>'),
        ("历史回溯", "跑够一天后查历史", "点曲线某时刻能列出当时最忙的进程", '<span class="null">—</span>'),
        ("文件占用", "把一个大文件拖进窗口", "列出占用进程并可结束", '<span class="null">—</span>'),
        ("CPU 温度", "打开内核传感器", "读出温度与功耗；不给权限时标「未知」而不是猜", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。12-20 补测把第一条从「起不来」改成了「通」，第二条仍是空白。",
    s6extra='\n    <p class="source">→ 12-20 更新：界面能起、日志能读、MCP 能连到实例；剩下的取数只差界面里那个开关，本会话点不到。'
            '<b>「装上」与「好用」之间仍隔着一层没有本机数据的东西</b>。</p>',
    footnote="2026-12-12 便携版 37.4 MB 下全；12-20 界面已起（187.9 MB），MCP 被 AI 访问开关挡回",
    ver="v0.8.0",
))


# ---------------------------------------------------------------- 06 Captae
PROJECTS.append(dict(
    slug="captae",
    name="Captae",
    kicker="Program / 本地媒体下载与素材库",
    title="Captae v0.5.0 · 本地媒体下载器与素材库 · 开源项目试用 · image-gen-lab",
    desc="Captae v0.5.0 试用记录：Rust + Tauri 的本地媒体下载器与素材库，打包 yt-dlp / aria2 / ffmpeg / faster-whisper，带浏览器插件与 MCP 服务。本机卡在 155.4 MB 的 Windows 安装包（链路实测约 30 KB/s，估 88 分钟），只记产物清单、文档口径与官网实拍，没有本机运行数据。",
    badges='<span class="badge warn">未装 · 卡在包大小</span> <span class="badge ok">产物与文档已核</span>',
    lede="它的定位不是「再写一个下载器」，是<b>把「下回来的东西怎么用」接上</b>：下完自动入库，按字幕里的一句话搜到第几秒，剪出这一句、把几句拼成一段、烧双语字幕，"
         "再整套通过 MCP 交给 AI 助手。所有文件、素材和登录状态只留在本机。"
         "<b>本机没装成</b>——Windows 安装包 155.4 MB，按这条链路的实测速率要 88 分钟，专这一页只到产物清单与文档。",
    chips=["程序 · 本地媒体库", "Rust + Tauri · AGPL-3.0", "Windows 安装包 155.4 MB",
           "2,393 stars", "建仓 16 天", "本机未装 · 未跑出一条数据"],
    marker="<b>这一页没有一条本机运行数据，说清楚为什么。</b>　2026-12-12 17:00（UTC+8）核产物：Windows x64 的 <code>-setup.exe</code> 是 <b>155.4 MB</b>，"
           "本机到 GitHub 实测约 <b>30 KB/s</b>（同一时段 1.55 MB 的包用了 53.3 s），线性外推 <b>约 88 分钟</b>；<code>ghproxy.net</code> / <code>gh-proxy.com</code> / <code>ghfast.top</code> 三条公共代理各等 40 s 无响应。"
           "所以下面所有判断都来自<b>文档与官网</b>，凡是没跑过的都在 06 里挂着，不写成结论。",
    spec=[
        ("分类", "程序 · 本地媒体下载器 + 素材库（Tauri 桌面应用，带浏览器插件与 MCP 服务）。<b>不是纯 CLI</b>，也不在云端跑：文件与登录状态都在本机。"),
        ("形态", "各平台原生安装包：Windows <code>x64-setup.exe</code>（155.4 MB）、macOS <code>.dmg</code>（151.3 MB，Apple Silicon）、Linux <code>.deb</code>（246.0 MB）与 <code>.AppImage</code>（353.6 MB）。<b>体积大是因为把 yt-dlp、aria2、ffmpeg 和 faster-whisper 的运行时一起打进去了</b>，装完不用另配环境。"),
        ("一句话", "粘一个链接（或点插件上的下载按钮），它挑清晰度、下回来、存成好用的文件、入素材库，还能按字幕里的原话检索与剪辑。"),
        ("核心功能", "网页视频与音频下载（YouTube / B 站 / X / 抖音 / Instagram 等，网页交给 yt-dlp）· M3U8 与直链 · <b>只下一段</b>（填 <code>1:23-4:56</code>，可选逐帧精确）· <b>录直播</b>（从现在开始录、随时停止并保存）· 要登录的站点在自带窗口登录或用插件带 cookie · 素材库（按标题 / 标签 / 字幕原话搜，命中处给到第几秒，可剪、拼、换音轨、转码、烧双语字幕，显卡加速）· 本机语音转文字（faster-whisper）· 订阅频道与播客（6 小时一查，可只提醒或自动下）· 浏览器插件（含小红书图文、X 图片帖原图）· 存网页 / 复刻整站（最多 30 页，断网可回放）· MCP 服务供 Claude / Cursor 调用 · 8 种界面语言。"),
        ("使用建议", "按「先下一条、再谈素材库」的顺序用：第一步只验一件事——粘一条 B 站链接能不能挑清晰度下回来；第二步再让它转字幕、按字幕搜。<b>别一上手就开 AI 分类和整站复刻</b>，那两个是最吃模型额度与磁盘的模块。要下会员内容前先看清它的边界：<b>它明确拒绝 DRM</b>（Netflix / Disney+ / Spotify / 各家 VIP 内容），认出来就说不能下，不尝试绕过。"),
        ("点评", "<b>（没有任何本机运行数据，以下全部是读文档与官网的判断。）</b>值得记的有三点：①<b>它把「下载」当中间步骤而不是终点</b>——素材库、字幕检索、剪辑、发给 AI 都长在下载后面，这是和一堆 yt-dlp 套壳最本质的区别；②<b>失败原因分类是这个品类里最缺的东西</b>：要登录、要验证、地区限制、被网络拦截、已删除、受 DRM 保护，各有说法与下一步按钮，而不是一句「失败」；③MCP 与 Skill 是同一套能力的第二个入口，AI 助手能直接让它下、找素材、转文字。<br>要留神两处：<b>体积</b>（155–354 MB 的安装包，在慢链路上就是装不上）；<b>微信视频号</b>那条路借腾讯元宝解析，README 自己写了「元宝账号有被封的先例」，建议用小号——这是作者少见的主动示警，值得当真。"),
        ("版本号", "<b>v0.5.0</b>，2026-12-02 18:21 UTC 发布（最新 Release）；仓库最近推送 2026-12-03。建仓 2026-11-26，<b>16 天</b>。"),
        ("语言与体量", "Rust（Tauri v2 壳）。仓库 14,913 KB（约 14.6 MB）。<b>安装包 155.4 MB</b>，其中大头是打进去的 yt-dlp / aria2 / ffmpeg / faster-whisper；Release 里另附 <code>source-aria2-1.37.0.tar.xz</code>（1.6 MB）以符合 GPL 的源码提供义务。"),
        ("许可证", "AGPL-3.0。改了自己部署或分发要开源；商用前先读这一条，不是 MIT 那种随手可用。"),
        ("平台", "macOS 12+（Apple Silicon）· Windows 10 / 11（x64）· Linux（x86_64，deb 与 AppImage）。本机是 Windows 11 x64，对应的产物就是那个 155.4 MB 的 setup。"),
        ("前置条件", "装包即用，<b>不需要另装 yt-dlp / ffmpeg</b>（都打进去了）。要连接 AI 助手才需要 MCP 客户端；要复刻成可改工程需要另装 <a href=\"https://github.com/yetone/magpie\">magpie</a>。"),
        ("社区数据", "2,393 stars · 288 forks · 建仓 2026-11-26 · 最近推送 2026-12-03 " + C + "。<b>16 天 2.4 千星</b>，在 Trendshift 的 Rust 日榜上挂了徽标。"),
        ("测试时间", "产物与文档核对：2026-12-12 17:00（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · <b>未安装</b>；官网 <code>captae.app</code> 可达（HTTP 200）并实拍一张"),
        ("结论", '<span class="badge warn">未装 · 无本机数据</span>　—— 卡在 155.4 MB 的包与 30 KB/s 的链路；文档与产物清楚，功能边界（DRM、视频号）写得比同类老实。'),
    ],
    measure=(["本机实测（2026-12-12 17:00）", "结果", "怎么量的"], [
        ("Windows 安装包", "<b>155.4 MB</b>，未下", "GitHub API 读 <code>releases/latest</code> 的 asset size"),
        ("估算下载时间", "约 <b>88 分钟</b>（按 30 KB/s）", "同一时段 1.55 MB 的包实测 53.3 s，线性外推"),
        ("三条公共代理", '<span class="warn">均失败</span>：40 s 内无任何响应', "<code>ghproxy.net</code> / <code>gh-proxy.com</code> / <code>ghfast.top</code> 各发一次 4 MB 范围请求，全部超时"),
        ("官网可达性", "HTTP 200（<code>captae.app</code>）", "<code>curl -o /dev/null -w %{http_code}</code>"),
        ("安装 / 启动 / 下载", '<span class="null">—</span>', "包没下来，一项都没跑"),
        ("MCP 挂载", '<span class="null">—</span>', "同上"),
    ]),
    s1note="→ 本页唯一的硬数字是包大小、速率与代理失败；<b>功能全部来自 README 与官网</b>，没有一条是本机跑出来的。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/sol1560">sol1560</a>　<span class="muted">个人开发者；仓库只有这一个主项目</span>'),
        ("仓库", '<a href="https://github.com/sol1560/Captae">github.com/sol1560/Captae</a>　<span class="muted">另有三个同名镜像（含一个 <code>captae-app/captae</code> 的空壳），认星星数最多的这个</span>'),
        ("发行版", '<a href="https://github.com/sol1560/Captae/releases/tag/v0.5.0">releases/tag/v0.5.0</a>　<span class="muted">dmg / AppImage / deb / setup.exe + SHA256SUMS + <code>.sig</code> 签名 + aria2 源码包</span>'),
        ("官网", '<a href="https://captae.app/">captae.app</a>　<span class="muted">中文首页，写明「免费、不用注册账号、视频都在自己设备上」</span>'),
        ("许可", "AGPL-3.0"),
        ("建仓 / 最近推送", "2026-11-26 UTC　/　2026-12-03 UTC（16 天）"),
        ("仓库结构", "Rust + Tauri 工程，另带 <code>skills/captae/SKILL.md</code>（给支持 Skill 的宿主）与浏览器插件源码。<b>本机没装包，源码级结构未读</b>。"),
    ],
    s2note="个人项目、单一主仓库，发布工程比同类完整：每个包都有 <code>.sig</code> 与 SHA256SUMS。",
    features=[
        "<b>下载</b>　网页视频与音频靠打包的 yt-dlp，覆盖上千站；M3U8（HLS）与媒体直链单独支持；下载前能看每一档清晰度的体积。",
        "<b>只下一段</b>　<code>1:23-4:56</code>，默认按关键帧快速截，开「精确剪切」精确到帧（要重编码）。网页视频只下这一段，不用整个下完。",
        "<b>录直播</b>　读到直播链接会先问一句，点「从现在开始录」才开始；命令行 <code>--record-live [--max-minutes N]</code>。",
        "<b>要登录的也能下</b>　自带登录窗口，或用插件把浏览器里的登录状态带过来；cookie 只存本机。",
        "<b>说清楚为什么下不了</b>　要登录 / 要验证 / 地区限制 / 网络拦截 / 已删除 / DRM，每种都有对应说法与下一步按钮。",
        "<b>素材库</b>　下完自动入库；按标题、标签、字幕原话搜，命中处给到第几秒，点一下从那句播；剪一句、拼成段、转码、换音轨、烧双语字幕，显卡编不了自动回退普通编码。",
        "<b>本机转写</b>　没字幕的视频用 faster-whisper 在本机识别，声音不上传。",
        "<b>交给 AI</b>　MCP 提供下载 / 转换 / 字幕 / 剪辑 / 拼接 / 查库 / 搜字幕 / 分类 / 预设等工具，每次调用都有记录，可整体关闭或只开一部分。",
        "<b>插件与网页</b>　视频旁出现下载按钮与清晰度菜单；另能把整个网页存成单文件 .html，或「复刻整站」把请求原样录下来在本地回放（最多 30 页）。",
    ],
    s3note="→ 全部取自 README 与官网的功能章节；<b>没有一条经过本机验证</b>。",
    s3note2="按能力分组。这一节是文档口径，不是实测。",
    figs=[
        dict(src="assets/shots/captae-board.svg", alt="Captae 结构示意：左侧下载队列与订阅，右侧素材库按字幕检索", w=640, h=400,
             cap="图 1 · 结构示意（不是截图）— 左：下载队列 / 订阅 / 登录 / DRM 拒绝；右：素材库按字幕原话检索，命中给到秒。界面本机没起过"),
        dict(src="assets/shots/captae-site.jpg", alt="captae.app 官网首屏实拍", w=640, h=400,
             cap="图 2 · 官网首屏实拍（2026-12-12 17:00）— 文案是「看到好视频，存进设备随时用」，下载入口与 GitHub 并列；下方列了 YouTube / B 站 / X / 抖音 / TikTok / Instagram，写「还有上千个网站」"),
    ],
    s4note="→ 图 1 是按功能画的示意，<b>不是界面实拍</b>；图 2 是官网首屏，能证明产品定位与支持站点，证明不了本机好不好用。",
    s4note2="没有界面截图：包没下下来。",
    internals="""
    <p>没装成，所以下面按 <b>Release 资产与 README 的模块说明</b>归纳，不装作读过源码。</p>

    <pre class="cmd"># v0.5.0 的 Windows 侧资产（API 读得，未下载）
Captae_0.5.0_x64-setup.exe          155.4 MB   NSIS 安装包
Captae_0.5.0_x64-setup.exe.sig        0.0 MB   签名（更新校验用）
SHA256SUMS.txt                        0.0 MB   校验清单
source-aria2-1.37.0.tar.xz            1.6 MB   GPL 合规：aria2 源码
latest.json                           0.0 MB   Tauri 更新通道（稳定版）</pre>

    <p>打包思路很清楚：<b>把「下视频」需要的那一整套运行时塞进安装包</b>——yt-dlp 负责解析站点，aria2 负责分段与续传，ffmpeg 负责合并音轨与转码，"
    faster-whisper 负责本机转写。代价是 155–354 MB 的安装包，好处是装完不用再折腾环境；<b>这也是它在本机装不上的直接原因</b>。</p>

    <div class="caliber">
      <div>
        <h4>为什么它敢明说「不碰 DRM」</h4>
        <p>这类工具最容易越界的一步就是「帮会员内容绕过保护」。它在支持范围里直接把 DRM 挡掉，并把微信视频号那条路的风险（借元宝解析、账号可能被封）写在前面——<b>把边界写在功能旁边，比写在许可里有用</b>。</p>
      </div>
      <div>
        <h4>为什么「素材库」比「下载」值钱</h4>
        <p>下载这层早就被 yt-dlp 做完了；真正没人做好的是下完之后：<b>按字幕里的一句话定位到第几秒</b>，并把这段剪出来。这一条决定了它是工具，还是素材管理系统。</p>
      </div>
      <div>
        <h4>为什么 MCP 是同一套能力的第二入口</h4>
        <p>GUI 给人点，MCP 给 AI 调，两者共用本机的下载与素材库，<b>登录状态也共用</b>。这对「让 AI 帮我找一段素材」是刚需，但也就意味着 AI 能替你下东西——所以它的每次调用都留了记录。</p>
      </div>
    </div>
""",
    s5note2="按资产与文档写；源码没读，本机没跑。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("装 Windows 包", "找一条能跑满的链路下 155.4 MB，跑 setup", "能启动，版本 v0.5.0，<code>captae --version</code> 有输出", '<span class="null">—</span>'),
        ("下一次网页视频", "粘一条 B 站链接，看清晰度菜单", "列出多档清晰度与体积，下回来能在素材库里播", '<span class="null">—</span>'),
        ("只下一段", "<code>captae download &lt;url&gt; --section 1:23-4:56</code>", "文件名带时间段，素材库标题也带", '<span class="null">—</span>'),
        ("字幕检索", "素材库搜一句台词", "给到第几秒，点一下从那句播", '<span class="null">—</span>'),
        ("本机转写", "对一条无字幕视频转写", "本机出 SRT，不联网", '<span class="null">—</span>'),
        ("MCP 挂载", "<code>captae mcp --stdio</code> 注册给宿主", "工具出现在列表，能调用一次并有记录", '<span class="null">—</span>'),
        ("DRM 边界", "粘一条 Netflix 链接", "直接拒绝并说明原因，不尝试绕过", '<span class="null">—</span>'),
    ]),
    s6note2="跑完一项填一格。第一条最关键——它挡住整页。",
    s6extra='\n    <p class="source">→ 这条链路（30 KB/s）下，>60 MB 的包基本过不去；这一页的价值只到「产物长什么样、文档说了什么」。</p>',
    footnote="2026-12-12 卡在 155.4 MB 安装包；三条代理全超时",
    ver="v0.5.0",
))

# ---------------------------------------------------------------- 07 BatteryHub
PROJECTS.append(dict(
    slug="batteryhub",
    name="BatteryHub",
    kicker="Program / 任务栏电量读数（C++ · Win32）",
    title="BatteryHub v1.1.2 · 任务栏显示无线外设电量 · 开源项目试用 · image-gen-lab",
    desc="BatteryHub v1.1.2 试用记录：纯 C++/Win32 的任务栏小工具，把鼠标、键盘、耳机、手柄的电量画在通知区左边。本机便携版 1.55 MB 下完解压 3.7 MB，--dump / --list / --json 三条命令行全部跑通，抓到 Logitech G705 33%（经接收器）；2026-12-20 补测进程能用 explorer 拉起并常驻（工作集 6.8 MB），但托盘型程序无主窗口句柄，任务栏读数仍未验。",
    badges='<span class="badge ok">便携版已装 · CLI 实测</span> <span class="badge ok">进程可常驻</span> <span class="badge warn">任务栏显示未验</span>',
    lede="一个 2.3 MB 的 exe，干一件很窄的事：<b>把无线鼠标、键盘、耳机、手柄的电量画在 Windows 任务栏通知区左边</b>。"
         "驱动按 VID:PID 认设备，<b>只发只读查询</b>，认不出来的设备一律不写；任务栏那块是 <code>Shell_TrayWnd</code> 的子窗口，资源管理器重启后自己重建。"
         "本机三条命令行全通：<code>--dump</code> 36 行枚举、<code>--list</code> 读到 <b>G705 33%</b>、<code>--json</code> 交出稳定字段；"
         "12-20 补测 GUI 进程能用 <code>explorer.exe</code> 拉起并常驻（6.8 MB），但它是托盘程序、没有主窗口句柄，任务栏上的像素仍没看到。",
    chips=["程序 · 任务栏小工具", "C++ / Win32 · GPL-3.0", "便携 1.55 MB → 解压 3.7 MB",
           "28 stars", "--list 实测 33%", "进程可常驻 · 任务栏像素未验"],
    marker="<b>命令行全通；12-20 补测 GUI 进程能拉起来常驻，但任务栏上长什么样仍没看到。</b>　"
           "2026-12-12：下便携 zip（1,625,930 B / 53.3 s），解压 <b>3.7 MB</b>、两个 exe；"
           "<code>--dump</code> 打出 36 行 HID 枚举、<code>--list</code> 读到 <b>Logitech G705 Mouse 33%（经 Logitech 接收器）</b>、<code>--json</code> 给出 <code>percent / charging / asleep / millivolts</code> 这些字段；"
           "<code>cmd start</code> 拉起后 <code>tasklist</code> 查不到进程。"
           "12-20 补测：改用 <code>explorer.exe</code> 拉起，<code>BatteryHub.exe</code> 进程真在了并常驻（同 explorer 的会话 1，工作集 6.8 MB，<code>%LOCALAPPDATA%\\WirelessBattery\\updates</code> 目录已生成），"
           "但 <code>MainWindowHandle</code> 为 <b>0</b>——它本来就是挂在通知区的托盘程序，本会话没有可交互的桌面，托盘图标、任务栏读数、面板都看不到也点不到。",
    spec=[
        ("分类", "程序 · Windows 任务栏小工具（C++ / Win32，无运行时、无后台服务）。<b>不是驱动、不是 MCP</b>：它自己读 HID 与蓝牙电量，把结果画在任务栏上。"),
        ("形态", "<code>BatteryHub-Setup-1.1.2.exe</code>（3.1 MB，默认按用户安装、不要管理员）或 <code>BatteryHub-1.1.2-portable.zip</code>（1.55 MB，解压即用）。<b>本机走便携版</b>：解开只有 <code>BatteryHub.exe</code>（2,383,872 B）、<code>headsetcontrol.exe</code>（1,425,408 B）和两份许可文本。"),
        ("一句话", "把「我的无线鼠标还有多少电」从厂商驱动的小窗口，变成任务栏上一行随时能看见的数字。"),
        ("核心功能", "任务栏读数（<code>🎧 30% 🖱 93%</code>，用 Windows 图标字体画）· 低电变红（≤15%）· 充电亮 <code>⚡</code>、充满变绿 <code>✓</code> · 设备睡眠时变暗显示最后已知值 · 同类型两个设备各加三字母角标（<code>MX</code> / <code>PRO</code>）· 电量历史与洞察 · 智能电量提醒（实验性）· 多品牌驱动（罗技 / 雷蛇 / 赛睿 / 海盗船 / HyperX / Glorious / Keychron / ATK / VXE / Pulsar / DualSense / Xbox 等）· 命令行 <code>--list</code> / <code>--json</code> / <code>--dump</code> / <code>--demo</code> / <code>--quit</code> · 自带更新（下载后校验签名里的 SHA-256 才装）。"),
        ("使用建议", "先跑 <code>BatteryHub.exe --list</code>：<b>能列出电量就说明你的设备被认了</b>，再考虑装成开机自启。要排查「为什么我的鼠标没显示」，用 <code>--dump</code> 拿 VID:PID 去 README 的设备表里对——<b>品牌名对得上不代表型号对得上</b>，这张表是按型号与接收器 ID 写的。设备被它读坏过（少见但有过），在 <code>HKCU\\Software\\WirelessBattery</code> 的 <code>IgnoreDevices</code> 里按 <code>VID:PID</code> 拉黑。"),
        ("点评", "<b>（便携版、三条 CLI、12-20 进程常驻都实测；任务栏渲染、托盘面板、电量历史没验。）</b>三条实测里最值钱的是 <code>--json</code>：字段固定、可脚本消费，<b>一个任务栏小工具把「能被别的程序读」当一等公民</b>，这在同类里很少见。<br>第二点值得记的是<b>安全边界写得很硬</b>：每个厂商驱动只按 VID:PID 认设备、只发只读查询、未知设备一律不写，泛化回退（HID / 蓝牙 / XInput / HeadsetControl）只处理没被厂商驱动认领的设备。读电量这件事一旦开始乱写 HID 报告，是会真的把设备搞挂的。<br>要留神：① exe 是 <b>2.38 MB</b>，README 里「~350 KB」说的是它自己那部分资源占用，别以为是包体积；② 任务栏图标在 Win11 默认进 <code>^</code> 溢出区，得手动拖出来；③ <b>未签名</b>，SmartScreen 会拦一次。"),
        ("版本号", "<b>v1.1.2</b>，2026-11-29 13:36 UTC 发布（最新 Release）。仓库 2026-11-24 建仓、2026-11-29 最后推送——<b>发版即停更</b>，功能面到此为止。"),
        ("语言与体量", "C++ / Win32，无运行时、无后台服务。仓库 973 KB。<b>便携 zip 1,625,930 B</b>，解压 <b>3.7 MB</b>；主程序 2,383,872 B，HeadsetControl 助手 1,425,408 B。"),
        ("许可证", "GPL-3.0。名字沿革：原项目 <code>krisgfx9/Wireless-Device-Battery-Monitor</code>，v1.1.0 起改名 BatteryHub（升级会保留设置、自启与电量历史）。"),
        ("平台", "Windows 10 / 11。另有实验性 Linux 构建（同一套命令行，程序名换 <code>wireless-battery</code>）。本机 Windows 11 x64（10.0.26200）。"),
        ("前置条件", "便携版解压即用，<b>不要管理员</b>；安装版默认按用户装，也免提权（装给所有用户才要管理员）。多数设备不需要厂商驱动；少数耳机靠随包的 HeadsetControl。"),
        ("社区数据", "28 stars · 2 forks · 建仓 2026-11-24 · 最近推送 2026-11-29 " + C + "。<b>小项目</b>，但 README 里那张设备兼容表是逐型号、逐接收器 VID:PID 写的，还标了哪些是硬件实测过——<b>功夫全在表里</b>。"),
        ("测试时间", "2026-12-12 16:57–17:10；进程常驻补测 2026-12-20 10:34（UTC+8）"),
        ("测试环境", "EVO-X2 · Windows 11 x64（26200）· 便携版解压到 <code>_trials/bh/</code> · 命令行 + 12-20 用 <code>explorer.exe</code> 拉起 GUI 进程（常驻，无主窗口句柄）"),
        ("结论", '<span class="badge ok">便携版可用 · CLI 实测通 · 进程可常驻</span>　<span class="badge warn">任务栏渲染 / 历史 / 提醒未验</span>　—— 能认设备、能出电量、能出 JSON、GUI 进程也能挂住；画在任务栏上那一步留给 06。'),
    ],
    measure=(["本机实测（2026-12-12）", "数值", "怎么量的"], [
        ("便携包下载", "1,625,930 B（1.55 MB）/ <b>53.3 s</b> / 约 <b>30 KB/s</b>", "GitHub API 资产端点直下（<code>github.com</code> 的 CONNECT 在本机是 502）"),
        ("解压体量", "<b>3.7 MB</b>，4 个文件", "<code>unzip</code> + <code>du -sh</code>"),
        ("主程序", "2,383,872 B；HeadsetControl 助手 1,425,408 B", "<code>ls -l</code>"),
        ("<code>--dump</code>", "<b>36 行</b> HID 枚举；AULA F10870（<code>0C45:800A</code>，4 个 HID 接口）、Logitech 接收器（<code>046D:C547</code>）、蓝牙侧列出 ANKER AeroClip 2 / Divoom MiniToo", "直接跑，另存 <code>%TEMP%\\BatteryHub-dump.txt</code>"),
        ("<code>--list</code>", "<b>Logitech G705 Mouse [Logitech receiver] 33%</b>（key <code>logi:unit:559D6229</code>）", "直接跑；<b>这一行就是「工具真的读到了电量」</b>"),
        ("<code>--json</code>", '稳定字段：<code>percent 33 / charging false / asleep false / connected true / millivolts 0 / graceSec 1800</code>', "直接跑，输出可 JSON 解析"),
        ("GUI 驻留", '12-12 <code>cmd start</code>：<span class="warn">失败</span>（<code>tasklist</code> 查无进程）；<br>'
                     '12-20 <code>explorer.exe</code> 拉起：<span class="ok">通</span>，<code>BatteryHub.exe</code> 常驻同会话（session 1），工作集 <b>6.8 MB</b>，'
                     '<code>MainWindowHandle</code> = 0（托盘程序无主窗口），<code>%LOCALAPPDATA%\\WirelessBattery\\updates</code> 已生成',
         "先 cmd start（无进程），再 explorer.exe 拉起后 <code>Get-Process</code> / <code>Win32_Process</code> 复核"),
        ("任务栏读数 / 历史 / 提醒 / 更新", '<span class="null">—</span>', "进程在，但没有可交互桌面：托盘图标、面板、气泡都看不到也点不到"),
    ]),
    s1note="→ 下载、解压、三条命令行、真实电量都是本机实测；<b>「画在任务栏上」这一步没有截图能证明</b>，明确标掉。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/ekmope">ekmope</a>　<span class="muted">README 明说「原项目 krisgfx9/Wireless-Device-Battery-Monitor，本项目是 AI 修改自用」</span>'),
        ("仓库", '<a href="https://github.com/ekmope/BatteryHub">github.com/ekmope/BatteryHub</a>　<span class="muted">同名项目有几个，认这个（28★，仓库名就叫 BatteryHub）</span>'),
        ("发行版", '<a href="https://github.com/ekmope/BatteryHub/releases/tag/v1.1.2">releases/tag/v1.1.2</a>　<span class="muted">Setup（3.1 MB）+ portable zip（1.55 MB）+ SHA256SUMS + HeadsetControl 源码包</span>'),
        ("原项目", '<a href="https://github.com/krisgfx9/Wireless-Device-Battery-Monitor">krisgfx9/Wireless-Device-Battery-Monitor</a>　<span class="muted">本仓库是它的改名与续作</span>'),
        ("许可", "GPL-3.0"),
        ("建仓 / 最近推送", "2026-11-24 UTC　/　2026-11-29 UTC（五天内发完版，之后没再动）"),
        ("仓库结构", "<code>src/drivers/</code> 一家厂商一个驱动 · <code>lang/</code> 每种语言一个 UTF-8 文本 · <code>res/</code> 图标 · <code>docs/</code> 逐协议的抓包笔记（<code>nuphy.md</code> / <code>darkrim.md</code> / <code>hyperx_haste_2.md</code> 等）。"),
    ],
    s2note="AI 改自用的分支项目，但设备协议笔记比原版更全，兼容表按型号写。",
    features=[
        "<b>任务栏读数</b>　<code>🎧 30%  🖱 93%</code> 挂在通知区左边，跟随深浅色与 DPI 缩放。<span class=\"muted\">（本机未验：12-20 进程已能常驻，但没有可交互桌面看托盘）</span>",
        "<b>低电 / 充电 / 充满</b>　≤15% 数字变红；充电亮蓝 <code>⚡</code>，插着电充满变绿 <code>✓</code>。",
        "<b>睡眠与断开</b>　设备睡了就变暗显示最后一个已知值（可关）；显式报离线的设备可选显灰 <code>×</code>，<b>不会因为一次没读到就判断开</b>。",
        "<b>同类型两个</b>　两个鼠标（或两个手柄）各加最多三字母角标，从名字里取（<code>MX</code> / <code>PRO</code>），取不出区分就编号。",
        "<b>广度</b>　罗技 / 雷蛇 / 赛睿 / 海盗船 / HyperX / Glorious / Keychron / ATK / VXE / Pulsar / 雷柏系（Kysona）/ DualSense / Xbox 手柄 / 三星 Buds / 任何 Windows 报得出电量的蓝牙设备。",
        "<b>命令行</b>　<code>--list</code>（人读）· <code>--json</code>（脚本读，字段固定）· <code>--dump</code>（排查用，全量 HID / USB / 蓝牙）· <code>--demo</code>（假设备，截图用）· <code>--quit</code>。<span class=\"muted\">（<code>--list</code> / <code>--json</code> / <code>--dump</code> 本机实测）</span>",
        "<b>电量历史与提醒</b>　历史曲线与「该充电了」的提醒（提醒标为实验性）。<span class=\"muted\">（未验）</span>",
        "<b>自带更新</b>　后台查稳定版（启动 30 s 后、之后每 24 h），点更新才下载；<b>校验签名清单里的 SHA-256 与 GitHub 报的一致才装</b>。",
        "<b>不打扰</b>　更新信息只在菜单里出现，不弹窗；不含遥测，不上报设备信息。",
    ],
    s3note="→ 功能取自 README；<code>--list</code> / <code>--json</code> / <code>--dump</code> 标「实测」的三条是本机跑过的。",
    s3note2="按能力分组，能验的都标了。",
    figs=[
        dict(src="assets/shots/batteryhub-board.svg", alt="BatteryHub 结构示意：任务栏通知区左侧的电量读数，与 --dump 枚举结果", w=640, h=400,
             cap="图 1 · 结构示意 + 本机 <code>--dump</code> 真实输出 — 下半那六行是 17:10 跑出来的原文（AULA F10870 / Logitech 接收器 / 蓝牙 MX Master 3 B 25%），<b>上半的任务栏是示意图</b>"),
    ],
    s4note="→ 只有一张图，而且是「示意 + 真实输出」拼的：<b>任务栏那块没有截到</b>——12-20 进程虽然能常驻，但没有可交互桌面看托盘。",
    s4note2="界面截不到，所以图里只有命令行证据。",
    internals="""
    <p>它只有两层：<b>一层按 VID:PID 认设备并读电量，一层把结果画到任务栏</b>。本机实测到的正是第一层。</p>

    <pre class="cmd"># 本机 --dump 的真实输出（截取，17:10）
VID:PID    IF  UsagePg:Usage  In  Out Feat  Product
0C45:800A   1  0001:0006      9   2   0   AULA F10870
0C45:800A   3  FF13:0001     65  65  65   AULA F10870
046D:C547   1  0001:0006     17   2   0   USB Receiver
046D:C547   2  FF00:0001      7   7   0   USB Receiver

# 本机 --list 的真实输出
Logitech G705 Mouse  [Logitech receiver]  {Logitech}  33%   (logi:unit:559D6229)

# 本机 --json 的一个元素
{"key":"logi:unit:559D6229","name":"Logitech G705 Mouse","via":"Logitech receiver",
 "kind":"mouse","percent":33,"charging":false,"asleep":false,"connected":true,
 "millivolts":0,"graceSec":1800}</pre>

    <p>第二层是 Win32 里比较脏的活：任务栏那块读数是 <code>Shell_TrayWnd</code> 的<b>分层子窗口</b>，摆在 <code>TrayNotifyWnd</code> 左边，"
    Explorer 重启后要自己重建。<b>这一层本机没验</b>——它需要真实桌面会话，而本会话没有。</p>

    <div class="caliber">
      <div>
        <h4>为什么「只读」不是一句口号</h4>
        <p>HID 报告写错字段是真能把设备搞挂的（尤其小厂的 2.4G 接收器）。它把每个厂商驱动的查询写成只读、未知设备一律不碰，泛化回退只处理没人认领的设备——<b>这条边界是这类工具能活下来的前提</b>。</p>
      </div>
      <div>
        <h4>为什么兼容表比代码重要</h4>
        <p>同一个品牌的不同型号走不同协议，同一个型号的接收器与 USB 线又是两个 ID。README 那张表逐型号、逐 <code>VID:PID</code> 写，还标了哪些上过硬件——<b>用户真正需要的不是源码，是「我这只能不能读」</b>。</p>
      </div>
      <div>
        <h4>为什么 <code>--json</code> 值得单说</h4>
        <p>任务栏小工具通常只服务眼睛。<b>它把「能被别的程序读」做成一等公民</b>：字段固定、加字段向后兼容，于是同一份数据能进 Rainmeter、能进自己的脚本、能进监控面板。</p>
      </div>
    </div>
""",
    s5note2="命令行部分按实测原文写；任务栏那层按 README 写，本机没验。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("任务栏渲染", "在有交互桌面的会话里起 GUI", "通知区左侧出现 🎧 / 🖱 读数，深浅色都跟得上", '<span class="warn">半测：进程常驻（6.8 MB），托盘像素未看到</span>'),
        ("低电与充电状态", "把某只设备放到 15% 以下 / 插上充电", "数字变红 / 出现 <code>⚡</code>，充满变 <code>✓</code>", '<span class="null">—</span>'),
        ("睡眠与断开", "让设备睡一会儿再唤醒", "变暗显示最后已知值，不跳变、不误判断开", '<span class="null">—</span>'),
        ("同类型双设备", "同时接两个鼠标", "两个图标各带三字母角标", '<span class="null">—</span>'),
        ("电量历史", "跑一天看历史页", "有曲线与「最耗电时段」", '<span class="null">—</span>'),
        ("自带更新", "菜单里点「检查更新」", "只在菜单提、下载后校验签名才装", '<span class="null">—</span>'),
        ("内存占用", "GUI 常驻 10 分钟后量", "对照 README 说的约 2 MB", '<span class="warn">起步 6.8 MB（12-20 启动后不久），10 分钟未等</span>'),
    ]),
    s6note2="跑完一项填一格。第一条 12-20 走到了一半——进程能常驻了，但托盘界面还是看不到。",
    s6extra='\n    <p class="source">→ <code>--list</code> 已经证明「能读到电量」；剩下全是「怎么显示」的问题。12-20 补测把 GUI 从「起不来」推到「进程在、没主窗口」。</p>',
    footnote="2026-12-12 便携版 1.55 MB / 53.3 s；--list 读到 G705 33%；12-20 进程可常驻 6.8 MB",
    ver="v1.1.2",
))

# ---------------------------------------------------------------- 08 mu-ebook-scout
PROJECTS.append(dict(
    slug="mu-ebook-scout",
    name="mu-ebook-scout",
    kicker="CLI + MCP + Skill / 公版电子书多源搜索",
    title="mu-ebook-scout v1.4.0 · 十个书源并行的电子书搜索器 · 开源项目试用 · image-gen-lab",
    desc="mu-ebook-scout v1.4.0 试用记录：零依赖 Python 写的公版书多源搜索器，CLI / MCP / Skill 三个入口，只给链接不自动下载。本机 pip 装成 1.4.0，实跑一次「论语」：10 个源并行，耗时 155 s，6 个源超时或 404，8 条命中全部来自 ctext.org。",
    badges='<span class="badge ok">已装 · CLI 实测</span> <span class="badge warn">命中率本机偏低</span>',
    lede="一句话：<b>一次查询并行问十个合法书源</b>，把结果排好序递给你，<b>但只给链接、不替你下载</b>——要下再单独 <code>get</code>，且只认它自己列的来源。"
         "本机实跑「论语」：<b>155.0 s、10 个源、8 条命中、6 个源失败</b>，命中全部来自 ctext.org 一个源。这个结果很有信息量：<b>它的设计是「个别源挂了不拖垮整次搜索」，而不是保证命中</b>。",
    chips=["CLI + MCP + Skill", "Python 零依赖 · MIT", "源码 1.2 MB · 12 个源模块",
           "2 stars", "实测 155 s / 8 条", "六源超时或 404"],
    marker="<b>装上了，也真搜了一次，但只搜出一个源。</b>　2026-12-12 17:05（UTC+8）：<code>git clone</code> 被 schannel 掐断，改走 <code>codeload</code> 取到 1,215,148 B 源码包，"
           "<code>pip install --no-deps --user .</code> 装成 <b>1.4.0</b>（依赖列表是空的，装得很快）；"
           "随后 <code>bookscout search \"论语\" --json</code>：<b>155.0 s</b>，<b>10 个源里 6 个失败</b>（五个 30 s 超时、一个 HTTP 404），<b>8 条结果全部来自 ctext.org</b>。",
    spec=[
        ("分类", "CLI + MCP server + Agent Skill 壳，<b>同一内核三个入口</b>。不是下载器：默认只返回「去哪能看 / 去哪能下」，下载要显式再走一步。"),
        ("形态", "<code>pip install mu-ebook-scout</code>（或 <code>pip install \"mu-ebook-scout[mcp]\"</code> 带 MCP 依赖）。可执行名 <code>bookscout</code>，三个子命令：<code>search</code> / <code>get</code> / <code>mcp</code>。<b>仓库不发 Release 资产</b>，只有源码。"),
        ("一句话", "把「翻十个网站找一本公版书」压成一次查询，并且<b>绝不在你没点头的时候下东西</b>。"),
        ("核心功能", "十个内置源并行搜索（ctext.org 古籍 / 维基文库 / CBETA 佛藏繁简自动转 / Project Gutenberg / Standard Ebooks / Open Library / Google Books / LibriVox 有声书 / GitHub 公版书库（文硕阁·殆知阁）/ GitHub 书单索引）· 单源 30 s 超时、失败跳过并如实上报 · 结果按可用性与命中类型排序 · 零命中给手动入口与合法借阅渠道 · <code>get</code> 才下载，先做魔数校验 · MCP server 与 Skill 壳供 agent 调用 · 中英双语界面与文档。"),
        ("使用建议", "先用 <code>--lang zh</code> 或 <code>--source</code> 限定范围：<b>本机经验是「一次问十个源」在慢网络下代价很高</b>（155 s 里大头是等超时）。要复现某一本，<code>--source ctext,gutenberg</code> 只问两个源会快得多。<code>get</code> 之前先看清楚它给的 <code>availability</code> 与许可字段，别把「能下」当「可以随便用」。"),
        ("点评", "<b>（CLI 实跑过一次；MCP 与 Skill 没挂过，<code>get</code> 没下过文件。）</b>三个判断："
                "①<b>「只给链接不下载」是这页最该记的立场</b>——同类工具默认帮你把文件拖下来，它反过来把下载做成需要二次确认的动作，且 <code>--url</code> 只接受内置源的已知结果、custom 源一律拒绝；"
                "②<b>失败上报是诚实的</b>：<code>failed_sources</code> 单独一个字段，把「谁超时、谁 404」写进 JSON，不是悄悄少几行；"
                "③<b>设计上的取舍很清醒</b>：个别源挂了不拖垮整次搜索，代价就是本机这次 8 条全来自一个源。<br>"
                "要留神：<b>2 stars 的项目，源的可用性没人持续跟</b>——本机六个源不通，可能是网络，也可能是源改版了；<code>零依赖</code> 是优点，但也意味着每个源的抓取都得自己维护。"),
        ("版本号", "<b>v1.4.0</b>（<code>pyproject.toml</code> 与 <code>bookscout --version</code> 一致）。仓库不发 Release 资产，<b>git tag 是唯一版本锚点</b>；仓库最近推送 2026-09-11，<b>三个月没动</b>。"),
        ("语言与体量", "Python ≥3.10。<b>依赖是空列表</b>（<code>mcp</code> 为可选 extra），这一点很少见：不带第三方库，抓取全靠标准库自己写。仓库 1,219 KB；源码包 1,215,148 B。"),
        ("许可证", "MIT。可改可商用，保留版权声明即可。"),
        ("平台", "任意有 Python 的地方（Windows / macOS / Linux）。本机 Windows 11 + Python 3.13.12。"),
        ("前置条件", "Python ≥3.10。<b>装完要注意 Scripts 目录不在 PATH</b>：本机 <code>bookscout</code> 落在 <code>%APPDATA%\\Python\\Python313\\Scripts</code>，不加进 PATH 就得用全路径或 <code>python -m bookscout</code>。"),
        ("社区数据", "2 stars · 0 forks · 建仓 2026-09-09 · 最近推送 2026-09-11 " + C + "。<b>个人小项目</b>，但文档、双语 README 与在线主页都在，作者另有 mu-skill 系列。"),
        ("测试时间", "2026-12-12 17:05（装）／17:06–17:08（搜索，155.0 s）"),
        ("测试环境", "EVO-X2 · Windows 11 x64 · Python 3.13.12 · <code>pip install --no-deps --user</code> · 未装 <code>mcp</code> extra"),
        ("结论", '<span class="badge ok">已装 · 搜索实测通</span>　<span class="badge warn">六源失败 · MCP 未挂</span>　—— 能搜、能出 JSON、失败如实上报；命中面窄是这条网络的现实，不全是它的问题。'),
    ],
    measure=(["本机实测（2026-12-12 17:05）", "数值", "怎么量的"], [
        ("取源码", '<code>git clone</code> <span class="warn">失败</span>（<code>schannel: server closed abruptly</code>）→ 改走 <code>codeload</code>，<b>1,215,148 B</b>', "先 clone，再 <code>curl codeload/.../zip/refs/heads/main</code>"),
        ("安装", "<b>1.4.0</b>，<code>dependencies = []</code>，秒级完成", "<code>python -m pip install --no-deps --user .</code>"),
        ("入口", "<code>bookscout 1.4.0</code>，三个子命令 <code>search</code> / <code>get</code> / <code>mcp</code>", "<code>--version</code> 与 <code>--help</code>"),
        ("一次搜索", "<b>155.0 s</b>，10 个源，<b>count = 8</b>", '<code>bookscout search "论语" --json</code>，读 <code>count</code> 与总耗时'),
        ("失败源", "<b>6 / 10</b>：Wikisource、GitHub 公版书库、Open Library、GitHub 书单索引、CBETA 各 <b>30 s 超时</b>；LibriVox <b>HTTP 404</b>", "读 <code>failed_sources</code> 与 stderr 的 <code>timed out</code> / <code>failed:</code> 行"),
        ("命中分布", "8 条<b>全部来自 ctext.org</b>（論語 / 論語注疏 / 論語集注 / 女論語 / 定州漢墓竹簡 / 石鼓論語答問 / 論語全解 / 論語商），<code>hit_type</code> 均为 <code>online_fulltext</code>", "按 <code>results[].source</code> 去重"),
        ("可下载性", "8 条 <code>download_url</code> 全为 <code>null</code>", "读 <code>download_url</code> 字段"),
        ("<code>get</code> / <code>mcp</code>", '<span class="null">—</span>', "没下文件、没挂 MCP 客户端"),
    ]),
    s1note="→ 安装、版本、一次完整搜索、失败明细、命中分布都是本机实测；<code>get</code> 与 <code>mcp</code> 没跑。",
    s1note2="一张表看完：是什么、能干什么、值不值得装、版本与环境。",
    author=[
        ("作者", '<a href="https://github.com/muippt">muippt</a>　<span class="muted">中文技术博主，另有 mu-skill 系列仓库与公众号</span>'),
        ("仓库", '<a href="https://github.com/muippt/mu-ebook-scout">github.com/muippt/mu-ebook-scout</a>　<span class="muted">搜索 <code>mu-ebook-scout</code> 只有这一个结果</span>'),
        ("发行版", '<span class="muted">无 Release 资产</span>　—— 只能从源码或 PyPI 装；<b>版本锚点靠 git tag</b>'),
        ("官网", '<a href="https://muippt.github.io/mu-ebook-scout/">muippt.github.io/mu-ebook-scout</a>　<span class="muted">双语落地页，带「工具对比」「工作流」章节</span>'),
        ("许可", "MIT"),
        ("建仓 / 最近推送", "2026-09-09 UTC　/　2026-09-11 UTC（<b>三个月没动</b>）"),
        ("仓库结构", "<code>src/bookscout/</code>（<code>cli.py</code> / <code>mcp_server.py</code> / <code>core/</code> / <code>sources/</code>）+ <code>skills/mu-ebook-scout/</code> + <code>docs/index.html</code>。"),
    ],
    s2note="个人项目，文档与官网比代码更新得勤；源码三个月没动，源的可用性没人跟。",
    features=[
        "<b>十源并行</b>　ctext.org / 维基文库 / CBETA（繁简自动转）/ Gutenberg / Standard Ebooks / Open Library / Google Books / LibriVox / GitHub 公版书库 / GitHub 书单索引，<b>单源 30 s 超时</b>，挂了就跳过并上报。",
        "<b>只给链接</b>　默认只返回「去哪看 / 去哪下」，<code>download_url</code> 该空就空；<b>下载必须显式 <code>get</code></b>。",
        "<b>下载要二次确认</b>　<code>get &lt;n&gt;</code> 选第几条，<code>--yes</code> 跳过确认（非 TTY 必需）；文件先过魔数校验才算成功。",
        "<b>只认自己的源</b>　<code>--url</code> 只接受内置公版源的已知结果，<b>custom 源一律拒绝</b>——防止被当成任意 URL 下载器。",
        "<b>零命中不空手</b>　返回手动入口与合法借阅 / 购买渠道，而不是一句「未找到」。",
        "<b>中文古籍这块很实</b>　ctext 的先秦两汉典籍、CBETA 佛藏（繁简自动转换）、维基文库全文，别的工具基本不做。",
        "<b>有声书同榜</b>　LibriVox 两万多部公版有声书与电子书一起排。<span class=\"muted\">（本机这次它回 404）</span>",
        "<b>三个入口</b>　CLI 给人用，MCP server 与 Agent Skill 壳给 agent 用，同一内核。<span class=\"muted\">（MCP 未挂）</span>",
        "<b>零依赖</b>　<code>dependencies = []</code>，抓取全部用标准库写；<code>mcp</code> 是唯一可选 extra。",
    ],
    s3note="→ 功能取自 README 与 <code>--help</code>；标「实测」的只有搜索那一条。",
    s3note2="按能力分组，源的实际情况见 01 实测表。",
    figs=[
        dict(src="assets/shots/ebook-board.svg", alt="mu-ebook-scout 示意：终端里十源并行搜索，只有 ctext 回结果", w=640, h=400,
             cap="图 1 · 本机那次搜索的真实结果（示意排版，数字全是真的）— 左：10 源里 6 个失败（五个 30 s 超时 + 一个 404）；右：8 条命中全部来自 ctext，<code>count = 8</code>"),
        dict(src="assets/shots/ebook-site.jpg", alt="mu-ebook-scout 在线主页首屏实拍", w=640, h=400,
             cap="图 2 · 在线主页实拍（2026-12-12 17:00）— 主标题是「别再十个网站挨个翻，一搜下载心仪电子书」，下方说明「只帮你找到并排序合法链接，你明确要求才下载」"),
    ],
    s4note="→ 图 1 的每个数字都来自本机 <code>--json</code> 输出，但版式是画的；图 2 是官网实拍。",
    s4note2="命令行截图没留，用真实结果画了一张。",
    internals="""
    <p>结构很直：<b><code>sources/</code> 一个源一个模块，<code>core/</code> 负责并发与排序，<code>cli.py</code> 与 <code>mcp_server.py</code> 是同一内核的两个入口</b>。"
    本机能确认的是模块清单和行为，不是内部实现细节。</p>

    <pre class="cmd"># src/bookscout/sources/（本机解包后实读）
cbeta.py  ctext.py  custom.py  github_books.py  github_lists.py
google_books.py  gutenberg.py  librivox.py  openlibrary.py
standard_ebooks.py  wikisource.py  _http.py

# 本机那次搜索的失败明细（stderr 原文，节选）
正在搜索 10 个来源……
source wikisource timed out after 30s
source github_books timed out after 30s
source openlibrary timed out after 30s
source github_lists timed out after 30s
source librivox failed: HTTP 404 for https://librivox.org/api/feed/audiobooks?...&title=%E8%AE%BA%E8%AF%AD</pre>

    <p>十二个模块 = <b>十个内置源</b> + <code>custom</code>（用户自定义源，被 <code>get</code> 拒绝的那一类）+ <code>_http.py</code>（公共请求层）。"
    「10 个来源」这个数字对得上：搜索时打的就是十行。</p>

    <div class="caliber">
      <div>
        <h4>为什么「6 / 10 失败」不全是它的问题</h4>
        <p>这台机器连 GitHub 的 CONNECT 都是 502、<code>raw.githubusercontent.com</code> 直接不通，五个 30 s 超时里有几个就是这条链路造成的。<b>它的问题在于：一次问十个源在这种网络下要等满 155 秒</b>，而 <code>--source</code> 能避开的这一层，文档里没有放在显眼位置。</p>
      </div>
      <div>
        <h4>为什么「不自动下载」值得单独写一段</h4>
        <p>这类工具的诱惑是替你把文件拖下来，然后顺便把「这文件能干什么用」也替你决定了。<b>它把下载压成需要二次确认的动作</b>，并且拿 <code>--url</code> 只放行内置源的已知结果——这是一条产品立场，不是技术限制。</p>
      </div>
      <div>
        <h4>为什么零依赖在这个品类里少见</h4>
        <p>抓十个不同站点，通常第一反应是上 <code>requests</code> + <code>bs4</code>。<b>用标准库写意味着装完就没有依赖地狱</b>，代价是每个源的解析与重试都得自己维护——三个月没更新，这份代价就显出来了。</p>
      </div>
    </div>
""",
    s5note2="模块清单与失败明细是本机实读；排序与校验细节按 README 写。",
    todo=(["指标", "怎么量", "判据", "结果"], [
        ("限定两个源的搜索", "<code>bookscout search --source ctext,gutenberg</code>", "耗时显著下降，且 gutenberg 能回结果", '<span class="null">—</span>'),
        ("英文书搜索", '搜 "Pride and Prejudice"', "Gutenberg / Standard Ebooks 至少一个回结果", '<span class="null">—</span>'),
        ("<code>get</code> 下载", "<code>bookscout get 1 --yes</code>", "下回来、魔数校验通过、文件能打开", '<span class="null">—</span>'),
        ("MCP 挂载", "装 <code>[mcp]</code> extra，<code>bookscout mcp</code> 注册给宿主", "工具出现在列表，能搜一次", '<span class="null">—</span>'),
        ("拒绝任意 URL", "<code>get --url &lt;随便一个 https&gt;</code>", "明确拒绝，并说明只认内置源", '<span class="null">—</span>'),
        ("官方主页可达性", "在线页可用", "文档与示例可读", "200（已核）"),
    ]),
    s6note2="跑完一项填一格。第一条最省事，也最能证明「源可用性」到底是谁的问题。",
    s6extra='\n    <p class="source">→ 本页所有判断都成立于「一条 30 KB/s、GitHub 被掐、多个源超时」的链路；换条网络重跑 06 第一条，结论可能会变。</p>',
    footnote="2026-12-12 155.0 s / 10 源 / 8 条 / 6 源失败",
    ver="v1.4.0",
))
