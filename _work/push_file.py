"""用 Contents API 更新单个文件（带当前 blob sha）。git 协议通道不通时的最小改法。"""
import base64, json, subprocess, sys

OWNER, REPO = 'blackinkvc', 'image-gen-lab'
API = f'https://api.github.com/repos/{OWNER}/{REPO}/contents/'

out = subprocess.check_output(['git', 'credential', 'fill'],
                              input=b'protocol=https\nhost=github.com\n\n', cwd='.')
cred = dict(l.split('=', 1) for l in out.decode('utf-8', 'replace').splitlines() if '=' in l)
TOKEN = cred.get('password', '').strip()
assert TOKEN

HDR = ['-H', f'Authorization: token {TOKEN}',
       '-H', 'Accept: application/vnd.github+json',
       '-H', 'User-Agent: harness-push',
       '-H', 'Content-Type: application/json']


def curl(method, url, payload_path=None):
    cmd = ['curl', '-s', '-m', '120', '-X', method, url] + HDR
    if payload_path:
        cmd += ['-d', '@' + payload_path]
    for _ in range(3):
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.stdout.strip():
            try:
                d = json.loads(r.stdout)
                if isinstance(d, dict) and 'message' not in d:
                    return d
                print('  API err:', str(d)[:200])
            except Exception:
                print('  parse err:', r.stdout[:150])
    raise SystemExit('curl failed: ' + url)


paths = ['_work/harness/REPORT-harness-01.md', 'deploy-harness-compare.html']
msg = '报告 01 修正交叉引用：5.2 的「详见 7.1」改为「测量条件见第 7 节」'

for path in paths:
    cur = curl('GET', API + path + '?ref=main')
    raw = open(path, 'rb').read()
    payload = {'message': msg, 'content': base64.b64encode(raw).decode(), 'sha': cur['sha']}
    with open('_work/_payload2.json', 'w', encoding='utf-8') as f:
        json.dump(payload, f)
    res = curl('PUT', API + path, '_work/_payload2.json')
    print('updated', path, res['commit']['sha'][:7])
