#!/usr/bin/env bash
# 收尾补跑：openwork T6/T7 + mcode T2-T8（逐题独立进程）
# mcode 必须一题一次调用：同一进程连跑时上一题的 worker 残留会占住全局 state，
# 下一题直接卡死在 init（stream 0 字节、白等 500 秒）。run_mcode.py 里已加 sweep，
# 这里再按题拆开，双保险。
set -u
cd "$(dirname "$0")"
B=FULL-2026-12-11
log() { echo "[$(date +%H:%M:%S)] $*"; }

log "1/9 openwork T6（重跑，确认上下文溢出是否稳定）"
python run_opencode.py --tasks T6 --repeat 1 --timeout 300 --batch $B --auto 2>&1 | tail -3

log "2/9 openwork T7（干净 data_home）"
OPENCODE_DATA_HOME="$PWD/_ocdata/openwork_fix" \
  python run_opencode.py --tasks T7 --repeat 1 --timeout 300 --batch $B \
  --config cfg/opencode_mcp.json --auto 2>&1 | tail -3

for T in T2 T3 T4 T5 T6 T8; do
  log "mcode $T"
  python run_mcode.py --tasks $T --repeat 1 --timeout 420 --batch $B 2>&1 | tail -2
done

log "mcode T7 (MCP)"
python run_mcode.py --tasks T7 --repeat 1 --timeout 300 --batch $B --mcp 2>&1 | tail -2

log "收尾补跑结束"
