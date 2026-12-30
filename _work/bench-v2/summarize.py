#!/usr/bin/env python3
"""Summarize one lm-eval local-chat-completions run into a single page-ready JSON.

Usage:
  python summarize.py --results out/v2-mmlupro-qwen3.5-4b.json \
      --samples out/samples_mmlu_pro_math_2026-12-29T20-33-43.jsonl \
      --log out/run-mmlupro-qwen35-4b.log --out out/summary-qwen3.5-4b-mmlupro.json
"""
import argparse
import glob
import json
import math
import os
import re
import sys


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def parse_server_durations(server_log, t0, t1):
    """Return list of request durations (s) for /v1/chat/completions between t0 and t1 (HH:MM:SS)."""
    out = []
    if not server_log or not os.path.exists(server_log):
        return out
    with open(server_log, encoding='utf-8', errors='replace') as f:
        for line in f:
            if '/v1/chat/completions' not in line or 'POST' not in line:
                continue
            m = re.search(r'(\d\d:\d\d:\d\d).*?\|\s*([\d.]+)(ms|s)\s*\|', line)
            if not m:
                continue
            ts = m.group(1)
            if ts < t0 or ts > t1:
                continue
            v = float(m.group(2))
            if m.group(3) == 'ms':
                v /= 1000.0
            out.append(v)
    return out


def hhmmss(ts):
    return ts[11:19]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', required=True)
    ap.add_argument('--samples', required=True)
    ap.add_argument('--log', default='')
    ap.add_argument('--server-log', default=os.path.expandvars(r'%LOCALAPPDATA%\Ollama\server.log'))
    ap.add_argument('--out', required=True)
    a = ap.parse_args()

    res = json.load(open(a.results, encoding='utf-8'))
    subjects = {}
    invalid_total = 0
    empties = 0
    chars = []
    doc_n = 0
    correct = 0
    per_subject = {}
    for fp in sorted(glob.glob(a.samples)):
        with open(fp, encoding='utf-8') as f:
            for line in f:
                d = json.loads(line)
                doc_n += 1
                fr = d.get('filtered_resps') or []
                fr_s = fr[0] if fr else ''
                if isinstance(fr_s, list):
                    fr_s = fr_s[0] if fr_s else ''
                if fr_s == '[invalid]':
                    invalid_total += 1
                resp = ''
                try:
                    resp = d['resps'][0][0]
                except Exception:
                    pass
                if not resp.strip():
                    empties += 1
                chars.append(len(resp))
                em = d.get('exact_match')
                if em is None:
                    em = 1.0 if str(fr_s).strip() == str(d.get('target')).strip() and fr_s != '[invalid]' else 0.0
                correct += em
                task = d.get('task_name') or d.get('task') or ''
                per_subject.setdefault(task, {'n': 0, 'correct': 0, 'invalid': 0})
                per_subject[task]['n'] += 1
                per_subject[task]['correct'] += em
                if fr_s == '[invalid]':
                    per_subject[task]['invalid'] += 1

    # subject breakdown from results json (keys are the 14 subject tasks)
    for k, v in (res.get('results') or {}).items():
        mk = next((x for x in v if x.startswith('exact_match') and 'stderr' not in x), None)
        em = v.get(mk) if mk else None
        if em is not None:
            subjects[k] = {'acc_pct': round(float(em) * 100, 1), 'n': v.get('sample_len')}

    group = (res.get('groups') or {}).get('mmlu_pro', {})
    gk = next((x for x in group if x.startswith('exact_match') and 'stderr' not in x), None)
    acc = group.get(gk) if gk else None
    if acc is None:
        acc = (correct / doc_n) if doc_n else 0.0
    acc = float(acc)
    k_correct = acc * doc_n
    lo, hi = wilson(k_correct, doc_n)

    dur = []
    if a.log and os.path.exists(a.log):
        txt = open(a.log, encoding='utf-8', errors='replace').read()
        ts = re.findall(r'\d{4}-\d\d-\d\d:(\d\d:\d\d:\d\d)', txt)
        if ts:
            dur = parse_server_durations(a.server_log, ts[0], ts[-1])

    out = {
        'model': (res.get('config') or {}).get('model_args', {}).get('model') or '',
        'task': 'mmlu_pro',
        'n_docs': doc_n,
        'correct': k_correct,
        'accuracy_pct': round(acc * 100, 2),
        'ci95_low_pct': round(lo * 100, 2),
        'ci95_high_pct': round(hi * 100, 2),
        'invalid': invalid_total,
        'invalid_pct': round(invalid_total / doc_n * 100, 2) if doc_n else None,
        'empty_responses': empties,
        'avg_resp_chars': round(sum(chars) / len(chars), 1) if chars else None,
        'subjects': subjects,
        'requests_seen': len(dur),
        'mean_req_seconds': round(sum(dur) / len(dur), 1) if dur else None,
        'max_req_seconds': round(max(dur), 1) if dur else None,
        'sum_req_minutes': round(sum(dur) / 60.0, 1) if dur else None,
    }
    json.dump(out, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
