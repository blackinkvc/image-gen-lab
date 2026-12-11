#!/usr/bin/env bash
# 模型服务崩溃后的续跑（服务已于 16:2x 重启，1234 就绪、1235 代理在跑）
# 顺序：先快的（openwork T7 / cherry 第 5 轮），再慢的 mcode 三题。
set -u
cd "$(dirname "$0")"

log() { echo "[$(date +%H:%M:%S)] $*"; }

log "1/4 openwork T7 (MCP)"
python run_opencode.py --tasks T7 --repeat 1 --timeout 300 --batch ALIGN-2026-12-11 \
  --config cfg/opencode_mcp.json --auto 2>&1 | tail -4

log "2/4 cherry 第 5 轮 T1-T6,T8"
python run_pi.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 300 \
  --batch CHERRY-2026-12-11-R5 2>&1 | tail -10

log "3/4 cherry 第 5 轮 T7 (MCP)"
python run_pi.py --tasks T7 --repeat 1 --timeout 300 --batch CHERRY-2026-12-11-R5 --mcp 2>&1 | tail -3

log "4/4 mcode T6,T8"
python run_mcode.py --tasks T6,T8 --repeat 1 --timeout 420 --batch ALIGN-2026-12-11 2>&1 | tail -6

log "5/5 mcode T7 (MCP)"
python run_mcode.py --tasks T7 --repeat 1 --timeout 300 --batch ALIGN-2026-12-11 --mcp 2>&1 | tail -4

log "全部续跑结束"
