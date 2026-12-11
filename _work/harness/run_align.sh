#!/usr/bin/env bash
# ALIGN-2026-12-11：门控统一后三家各跑一轮 8 题。
# 统一口径 = 客户端不介入确认：opencode --auto / mcode --permission off / pi print 模式。
# 顺序执行（单卡只跑一个模型服务，并发会互相拖慢且污染耗时数据）。
set -u
cd "$(dirname "$0")"
B=ALIGN-2026-12-11
OUT=runs/$B/progress.log
mkdir -p runs/$B
log() { echo "[$(date +%H:%M:%S)] $*" >> "$OUT"; }

log "start openwork"
python run_opencode.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 420 --batch $B --auto >> "$OUT" 2>&1
log "start openwork T7 (mcp)"
python run_opencode.py --tasks T7 --repeat 1 --timeout 420 --batch $B --auto --config cfg/opencode_mcp.json >> "$OUT" 2>&1

log "start cherry"
python run_pi.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 300 --batch $B >> "$OUT" 2>&1
log "start cherry T7 (mcp)"
python run_pi.py --tasks T7 --repeat 1 --timeout 300 --batch $B --mcp >> "$OUT" 2>&1

log "start mcode"
python run_mcode.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 300 --batch $B >> "$OUT" 2>&1
log "start mcode T7 (mcp)"
python run_mcode.py --tasks T7 --repeat 1 --timeout 300 --batch $B --mcp >> "$OUT" 2>&1

log "done"
