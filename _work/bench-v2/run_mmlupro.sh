#!/usr/bin/env bash
# v2 MMLU-Pro run recipe · 2026-12-29
# Usage: ./run_mmlupro.sh <ollama-tag> <short-name> [limit-per-subject=5]
#   e.g. ./run_mmlupro.sh qwen3.5-4b:latest qwen3.5-4b 5
# Prereq: ./venv (python 3.11 + lm-eval 0.4.13), Ollama on 127.0.0.1:11434, HF_HOME=./hf (mmlu_pro cached)
set -u
MODEL="${1:?ollama tag}"; NAME="${2:?short name}"; LIMIT="${3:-5}"
cd "$(dirname "$0")"
mkdir -p out
HF_HOME="$PWD/hf" OPENAI_API_KEY=EMPTY PYTHONUNBUFFERED=1 \
  ./venv/Scripts/python.exe -m lm_eval run \
  --model local-chat-completions \
  --model_args "model=${MODEL},base_url=http://127.0.0.1:11434/v1/chat/completions,tokenizer_backend=None,num_concurrent=1,max_retries=2,timeout=600" \
  --apply_chat_template \
  --tasks mmlu_pro --limit "${LIMIT}" --num_fewshot 5 \
  --gen_kwargs "max_gen_toks=2048,temperature=0,do_sample=false,reasoning_effort=none,seed=42" \
  --output_path "out/v2-mmlupro-${NAME}.json" --log_samples \
  > "out/run-mmlupro-${NAME}.log" 2>&1
echo "EXIT=$?" >> "out/run-mmlupro-${NAME}.log"
