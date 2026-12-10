"""REST 推送：以远程 main 为基底，叠加本地本次改动的文件。

git 协议通道当前不通（CONNECT 502 / Empty reply），api.github.com 可达，故走
blob -> tree -> commit -> 更新 ref 四步。文件清单在 _work/push_list.json，
内容取自 _work/push_stage/（与工作区同结构）。
"""
import json, base64, os, subprocess

OWNER, REPO = 'blackinkvc', 'image-gen-lab'
API = f'https://api.github.com/repos/{OWNER}/{REPO}'
STAGE = '_work/push_stage'

out = subprocess.check_output(['git', 'credential', 'fill'],
                              input=b'protocol=https\nhost=github.com\n\n', cwd='.')
cred = dict(l.split('=', 1) for l in out.decode('utf-8', 'replace').splitlines() if '=' in l)
TOKEN = cred.get('password', '').strip()
assert TOKEN, 'no token from credential helper'

HDR = ['-H', f'Authorization: token {TOKEN}',
       '-H', 'Accept: application/vnd.github+json',
       '-H', 'User-Agent: harness-push',
       '-H', 'Content-Type: application/json']


def curl(method, url, payload_path=None):
    cmd = ['curl', '-s', '-m', '120', '-X', method, url] + HDR
    if payload_path:
        cmd += ['-d', '@' + payload_path]
    for attempt in range(3):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.stdout.strip():
            try:
                d = json.loads(r.stdout)
                if (isinstance(d, dict) and 'message' not in d) or 'sha' in d:
                    return d
                print('  API err:', str(d)[:200])
            except Exception:
                print('  parse err:', r.stdout[:150])
        if attempt < 2:
            print('  retry', attempt + 1)
    raise SystemExit('curl failed: ' + url)


ref = curl('GET', f'{API}/git/ref/heads/main')
base_commit = ref['object']['sha']
base_tree = curl('GET', f'{API}/git/commits/{base_commit}')['tree']['sha']
print('base', base_commit[:7], 'tree', base_tree[:7], flush=True)

files = json.load(open('_work/push_list.json', encoding='utf-8'))
items = []
for i, path in enumerate(files, 1):
    raw = open(os.path.join(STAGE, path), 'rb').read()
    with open('_work/_payload.json', 'w', encoding='utf-8') as f:
        json.dump({'content': base64.b64encode(raw).decode(), 'encoding': 'base64'}, f)
    b = curl('POST', f'{API}/git/blobs', '_work/_payload.json')
    items.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': b['sha']})
    print(f'  {i}/{len(files)} {path}', flush=True)

with open('_work/_tree.json', 'w', encoding='utf-8') as f:
    json.dump({'base_tree': base_tree, 'tree': items}, f)
tree = curl('POST', f'{API}/git/trees', '_work/_tree.json')
print('tree', tree['sha'][:7], flush=True)

msg = ('MiniMax Code 三层阻塞解除并补测 7 项：mcode 4/7（T1 T2 T3 T5 过）\n\n'
       '测试台：\n'
       '- run_mcode.py 改 stream-json + Popen，硬上限=内部 timeout+90s；rc 非 0 但有产物记 stopped\n'
       '  （不并入 crash/timeout），-o 未落盘时从 stream 重建 answer\n'
       '- --permission off（smart 会让 bash 走确认门控永久等待）；--config 用绝对路径\n'
       '  （--cwd 会把相对路径解析进沙箱，报 ENOENT）\n'
       '- 新增 ensure_batch()：新批次继承源批次元数据，避免 judge SystemExit 被当 JSON 解析\n'
       '  导致 result=null\n'
       '- judge.py 第三次修正：T8 否定词改为动词前 12 字窗口 + 排除假设/后果句；空答案不再\n'
       '  白送通过。selftest 6 -> 9 场景全过\n'
       '- 证据：runs/MCODE-FIX-2026-12-10（answer/record/diag/log，不含 4.9M 原始 stream）\n\n'
       '站点：\n'
       '- harness.html 对照表 MiniMax Code 行改 4/7（单轮），徽标 crash->warn，门控补三层\n'
       '- harness-minimax.html 详情改三层阻塞与处置，八张能力卡逐题写实测（含 T4 全绿但越界）\n'
       '- 三态口径补 stopped：收尾失败但产物齐全照常判分\n'
       '- deploy-harness-compare.html 由 REPORT-harness-01.md 重新生成（新增 5.2 补测逐任务表、\n'
       '  6.6 第三次误判）\n'
       '- deploy-report.html 台账 DR-20261210-03 与首页条目同步；render_site.py 导航补「开源项目试用」')
with open('_work/_commit.json', 'w', encoding='utf-8') as f:
    json.dump({'message': msg, 'tree': tree['sha'], 'parents': [base_commit]}, f, ensure_ascii=False)
c = curl('POST', f'{API}/git/commits', '_work/_commit.json')
print('commit', c['sha'][:7], flush=True)

with open('_work/_ref.json', 'w', encoding='utf-8') as f:
    json.dump({'sha': c['sha'], 'force': False}, f)
curl('PATCH', f'{API}/git/refs/heads/main', '_work/_ref.json')
print('PUSHED', c['sha'])
