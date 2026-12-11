#!/usr/bin/env bash
# 补完 ALIGN 批次剩下的段：mcode T3/T4（被模型中断污染，重跑）+ T5/T6/T8 + T7(MCP)，
# 再补 OpenWork 崩溃的 T7，最后跑 Cherry 第 5 轮。串行执行，共用同一张卡。
set -u
cd "$(dirname "$0")"

log() { echo "[$(date +%H:%M:%S)] $*"; }

log "1/4 mcode T3,T4,T5,T6,T8"
python run_mcode.py --tasks T3,T4,T5,T6,T8 --repeat 1 --timeout 300 --batch ALIGN-2026-12-11 2>&1 | tail -8

log "2/4 mcode T7 (MCP)"
python run_mcode.py --tasks T7 --repeat 1 --timeout 300 --batch ALIGN-2026-12-11 --mcp 2>&1 | tail -4

log "3/4 openwork T7 (MCP, 重试)"
python run_opencode.py --tasks T7 --repeat 1 --timeout 300 --batch ALIGN-2026-12-11 \
  --config cfg/opencode_mcp.json --auto 2>&1 | tail -4

log "4/4 cherry 第 5 轮"
python run_pi.py --tasks T1,T2,T3,T4,T5,T6,T8 --repeat 1 --timeout 300 \
  --batch CHERRY-2026-12-11-R5 2>&1 | tail -8
python run_pi.py --tasks T7 --repeat 1 --timeout 300 --batch CHERRY-2026-12-11-R5 --mcp 2>&1 | tail -3

log "全部补跑结束"
