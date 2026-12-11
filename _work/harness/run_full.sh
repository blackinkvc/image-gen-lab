#!/usr/bin/env bash
# 全量：三家 × 8 题，同一模型服务、同一门控（opencode --auto / mcode --permission off / pi print）
# 顺序：快的先出（openwork → cherry），mcode 放最后（长任务，单题可能撞 420s 上限）
set -u
cd "$(dirname "$0")"

B=FULL-2026-12-11
log() { echo "[$(date +%H:%M:%S)] $*"; }

log "1/6 openwork T1-T6,T8"
python run_opencode.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 300 --batch $B --auto 2>&1 | tail -10

log "2/6 openwork T7 (MCP)"
python run_opencode.py --tasks T7 --repeat 1 --timeout 300 --batch $B --config cfg/opencode_mcp.json --auto 2>&1 | tail -4

log "3/6 cherry T1-T6,T8"
python run_pi.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 300 --batch $B 2>&1 | tail -10

log "4/6 cherry T7 (MCP)"
python run_pi.py --tasks T7 --repeat 1 --timeout 300 --batch $B --mcp 2>&1 | tail -4

log "5/6 mcode T1-T6,T8"
python run_mcode.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 420 --batch $B 2>&1 | tail -10

log "6/6 mcode T7 (MCP)"
python run_mcode.py --tasks T7 --repeat 1 --timeout 300 --batch $B --mcp 2>&1 | tail -4

log "全量结束"
