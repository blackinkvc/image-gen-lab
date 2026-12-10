"""把 harness.html 的 06 节（Runbook）替换为实际执行过的版本。

原节当初是「按文档整理的配置片段，未验证」，跑完后有若干处与实测不符
（端点没问题，但命令形式、模型名、会话库隔离都得按实际改）。
"""

import pathlib
import re

P = pathlib.Path(r"C:\Users\pamphile\WorkBuddy\spaces\2026_12_10_01-07-56\genlab\harness.html")

NEW = '''  <section class="section" id="runbook">
    <div class="section-head">
      <div><span class="section-num">06 / Runbook</span><h2>怎么跑：先代理，再按顺序上</h2></div>
      <p>这一节是<b>实际执行过的版本</b>，命令都在这台机器上跑过；踩到坑的那几步单独标出来。</p>
    </div>

    <ol class="rule-list">
      <li><span class="muted">01</span>　<b>装客户端。</b> OpenWork 装 Windows 包（<code>0.18.78</code>，静默安装 <code>/S</code>，落地在 <code>%LOCALAPPDATA%\\Programs\\@openworkdesktop</code>）；MiniMax Code 走 npm 全局装（<code>@minimax-ai/code</code>，<code>0.8.7</code>）。两边都留一份 <code>--version</code> 输出。</li>
      <li><span class="muted">02</span>　<b>起后端。</b> LM Studio <code>0.4.28</code>，<code>lms unload --all</code> 后单槽加载，上下文 32768，单并发。加载耗时也要记：35B-A3B 冷加载 <b>25.8 s / 19.7 GiB</b>。</li>
      <li><span class="muted">03</span>　<b>起代理 <code>:1235</code> → <code>:1234</code>。</b> 三家全部指向 1235。它只做两件事：原样转发（含流式）、记一行 jsonl。<b>没有这一步就拿不到注入开销</b>，而注入开销是这轮差异最大的来源。</li>
      <li><span class="muted">04</span>　<b>建 sandbox。</b> <code>demo/shop</code> 约 60 行，<code>git init</code> 提交基线。基线<b>故意不是全绿</b>：留 5 处失败，每个任务对应一处；跑前先确认失败集合与预期一致，否则后面所有失败都不可信。</li>
      <li><span class="muted">05</span>　<b>接 Cherry。</b> 2.2.7 的 provider 存在自己的 sqlite 里，也可以走界面：设置 → 模型服务 → 加 OpenAI 兼容端点 <code>http://127.0.0.1:1235/v1</code>。<span class="muted">本轮 GUI 未起，任务未跑。</span></li>
      <li><span class="muted">06</span>　<b>接 mcode。</b> 起一个只活在本轮的环境变量给 key，<code>mcode provider add</code> 指 1235。<code>--use</code> 会先做连通性测试——<b>它有 30 s 硬超时</b>，而 27B 热态回一句 <code>ping</code> 要 48.9 s，于是直接判死；换 35B-A3B（7.0 s）才过。</li>
      <li><span class="muted">07</span>　<b>接 OpenWork。</b> 不用 GUI，直接用它的 sidecar：<code>resources/sidecars/opencode.exe run</code>。配置放<b>仓库外</b>，用 <code>OPENCODE_CONFIG</code> 指过去，否则配置文件本身会出现在 <code>git diff</code> 里。</li>
      <li><span class="muted">08</span>　<b>逐任务跑。</b> 每轮：重置副本 → 任务原文一字不改（走 stdin，避开命令行代码页）→ 等返回 → 判分 → 落记录。三家同一份原文，不为某一家改写。</li>
      <li><span class="muted">09</span>　<b>归档。</b> <code>_work/harness/runs/&lt;批次&gt;/&lt;harness&gt;/&lt;任务&gt;__r&lt;n&gt;/</code>：<code>answer.txt</code>、<code>stdout.log</code>、<code>trace.txt</code>、<code>record.json</code> 四件套。07 节的每个数字都能从这四个文件倒推回去。</li>
    </ol>

    <h3 style="margin-top:22px">实际用到的接法</h3>

    <pre class="cmd"># OpenWork：直接用内置 opencode，不启 GUI
# 两个环境变量都是踩坑后必须的：
#   OPENCODE_CONFIG  配置放仓库外，配置文件不进 git diff
#   XDG_DATA_HOME    不隔离会和 OpenWork GUI 抢同一个会话库，直接报
#                    "Database is not empty and has no session table"
set OPENCODE_CONFIG=<harness>\\cfg\\opencode.json
set XDG_DATA_HOME=<harness>\\_ocdata\\openwork

"%LOCALAPPDATA%\\Programs\\@openworkdesktop\\resources\\sidecars\\opencode.exe" run ^
  --dir <沙箱副本> ^
  --model lmstudio/huihui-qwen3.5-35b-a3b-abliterated ^
  "<任务原文>"</pre>

    <pre class="cmd">// cfg/opencode.json（节选）：provider 指记录代理，不是直连 1234
{
  "provider": {
    "lmstudio": {
      "npm": "@ai-sdk/openai-compatible",
      "options": {
        "baseURL": "http://127.0.0.1:1235/v1",
        "apiKey": "local-no-key-needed"
      },
      "models": {
        "huihui-qwen3.5-35b-a3b-abliterated": {
          "name": "qwen3.5-35b-a3b Q4_K_M",
          "limit": { "context": 32768, "output": 4096 }
        }
      }
    }
  },
  "model": "lmstudio/huihui-qwen3.5-35b-a3b-abliterated"
}</pre>

    <pre class="cmd"># mcode：接得上，干不了活（本机）
mcode provider add --name lmstudio --base-url http://127.0.0.1:1235/v1 ^
  --api-format openai-completions --model huihui-qwen3.5-35b-a3b-abliterated ^
  --api-key-env MCODE_PROVIDER_API_KEY --context-limit 32768 --output-limit 4096 --use
:: → Provider added and selected: lmstudio
:: 但读一个文件就跑不动：PTC child bash 全数 failed
:: 改 --no-ptc 后进程被安全策略终止（reg.exe 在黑名单里）</pre>

    <pre class="cmd"># 记录代理：1235 收、原样转 1234、一行一记（可用版本，已支持流式）
python proxy.py --port 1235 --upstream http://127.0.0.1:1234 --out runs/&lt;批次&gt;/proxy
# 每条记：sys_chars / dev_chars / inst_chars / n_tools / tools_chars
#         n_msgs / prompt_chars / max_tokens / temperature</pre>

    <pre class="cmd"># Cherry Studio：provider 存在它自己的 sqlite 里，可脚本写（先退出客户端）
python cfg/cherry_provider.py
# 加一个指向 :1235 的 provider + 两个模型；只 INSERT，不动其它 74 个 provider</pre>

    <p class="source">三家投递 system prompt 的方式不一样：OpenAI 惯例是 <code>role=system</code>，mcode 走 <code>role=developer</code>，
    Responses 风格放顶层 <code>instructions</code>。代理三种都认——只认 <code>system</code> 会统计出「mcode 几乎不注入上下文」这种反向结论。</p>
  </section>
'''


def main() -> None:
    s = P.read_text(encoding="utf-8", newline="")
    start = s.index('<section class="section" id="runbook">')
    # 找该节自己的结束标签
    end = s.index("\n  </section>", start) + len("\n  </section>\n")
    out = s[:start] + NEW + s[end:]
    P.write_text(out, encoding="utf-8", newline="")
    print("06 节已替换，文件行数", out.count("\n"))


if __name__ == "__main__":
    main()
