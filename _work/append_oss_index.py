# -*- coding: utf-8 -*-
"""把第二批五条插进 oss.html 的 01 / Index 列表末尾（保留 CRLF）。"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

ENTRIES = """
      <a class="entry shot-row" href="oss-release-downloader.html">
        <span class="entry-no">10</span>
        <span class="thumb"><img src="assets/shots/rdl-board.svg" alt="Release 下载助手仓库列表与分片下载示意" width="320" height="200" loading="lazy"></span>
        <span class="entry-body">
          <b>Release 下载助手 <span class="badge ok">已装 · 自测通</span> <span class="badge warn">扩展未测</span></b>
          <span>程序 · GitHub Release 批量下载与归档：一行一个 <code>owner/repo</code>，多线程分片、按 <code>仓库/系统/</code> 归档、20 条线路池。<b>v1.7.2</b> · Apache-2.0 · 404 stars。exe 4,893,184 B；内置自测三阶段跑完 52 s，<b>20 条线路只有 3 条可用</b>（57.1 / 21.9 KB/s / 197 B/s），仍真下完两个文件（3.39 MB + 3.22 MB）。界面与浏览器扩展未验。</span>
        </span>
        <span class="entry-arrow">→</span>
      </a>
      <a class="entry shot-row" href="oss-captae.html">
        <span class="entry-no">11</span>
        <span class="thumb"><img src="assets/shots/captae-board.svg" alt="Captae 下载队列与字幕素材库示意" width="320" height="200" loading="lazy"></span>
        <span class="entry-body">
          <b>Captae <span class="badge warn">未装 · 卡在包大小</span></b>
          <span>程序 · Rust + Tauri 的本地媒体下载器与素材库，打包 yt-dlp / aria2 / ffmpeg / faster-whisper，带浏览器插件与 MCP。<b>v0.5.0</b> · AGPL-3.0 · 2,393 stars。Windows 安装包 <b>155.4 MB</b>，本机链路约 30 KB/s（估 88 min）、三条公共代理全超时；只核了产物与文档，<b>没有一条本机运行数据</b>。</span>
        </span>
        <span class="entry-arrow">→</span>
      </a>
      <a class="entry shot-row" href="oss-batteryhub.html">
        <span class="entry-no">12</span>
        <span class="thumb"><img src="assets/shots/batteryhub-board.svg" alt="BatteryHub 任务栏电量读数与设备枚举示意" width="320" height="200" loading="lazy"></span>
        <span class="entry-body">
          <b>BatteryHub <span class="badge ok">便携版已测</span> <span class="badge warn">任务栏未验</span></b>
          <span>程序 · C++/Win32 的任务栏电量读数，按 VID:PID 认设备、只发只读查询。<b>v1.1.2</b> · GPL-3.0 · 28 stars。便携 1.55 MB → 解压 3.7 MB；<code>--dump</code> 枚举 36 行、<code>--list</code> 读到 Logitech G705 <b>33%</b>（经接收器）、<code>--json</code> 字段固定。GUI 在无桌面会话挂不住，任务栏渲染未验。</span>
        </span>
        <span class="entry-arrow">→</span>
      </a>
      <a class="entry shot-row" href="oss-mu-ebook-scout.html">
        <span class="entry-no">13</span>
        <span class="thumb"><img src="assets/shots/ebook-board.svg" alt="mu-ebook-scout 十源并行搜索示意" width="320" height="200" loading="lazy"></span>
        <span class="entry-body">
          <b>mu-ebook-scout <span class="badge ok">已装 · 搜索实测</span> <span class="badge warn">六源失败</span></b>
          <span>CLI + MCP + skill · 十个公版书源并行搜索，<b>只给链接</b>、要下载得显式 <code>get</code>。<b>v1.4.0</b> · MIT · 2 stars · 零依赖。pip 装成 1.4.0；实跑「论语」<b>155.0 s</b>，10 源中 <b>6 源超时或 404</b>，8 条命中<b>全部来自 ctext.org</b>。</span>
        </span>
        <span class="entry-arrow">→</span>
      </a>
      <a class="entry shot-row" href="oss-argus.html">
        <span class="entry-no">14</span>
        <span class="thumb"><img src="assets/shots/argus-board.svg" alt="Argus 读数卡、进程表与本机配置示意" width="320" height="200" loading="lazy"></span>
        <span class="entry-body">
          <b>Argus <span class="badge ok">已装 · MCP 握手通</span> <span class="badge warn">界面未起</span></b>
          <span>程序 · Rust + GPUI 的 Windows 任务管理器：CPU 温度与功耗、磁盘 SMART、30 天历史回溯、文件占用，另有只读 MCP。<b>v0.8.0</b> · AGPL-3.0 · 15,106 stars。便携 exe 39,265,280 B；MCP <b>10 个工具全部 <code>readOnlyHint</code></b>，取数回「Argus is not running」——界面在无桌面会话起不来，<b>「多快」无本机数据</b>。</span>
        </span>
        <span class="entry-arrow">→</span>
      </a>
"""

def main():
    p = os.path.join(ROOT, "oss.html")
    s = io.open(p, encoding="utf-8", newline="").read()
    if "oss-argus.html" in s:
        print("already inserted")
        return
    marker = '<p class="source">→ 详情页字段与口径见下方 02'
    i = s.index(marker)
    j = s.rfind("    </div>", 0, i)
    block = ENTRIES.replace("\n", "\r\n")
    s = s[:j] + block + s[j:]
    io.open(p, "w", encoding="utf-8", newline="").write(s)
    print("inserted, entries:", s.count('class="entry shot-row"'))

if __name__ == "__main__":
    main()
