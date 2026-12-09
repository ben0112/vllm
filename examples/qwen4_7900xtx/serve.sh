#!/usr/bin/env bash
set -euo pipefail

MODEL="${MODEL:-Qwen/Qwen4-35B-A3B-FP8}"
PORT="${PORT:-8000}"
MAX_MODEL_LEN="${MAX_MODEL_LEN:-131072}"
MAX_NUM_SEQS="${MAX_NUM_SEQS:-4}"
MAX_NUM_BATCHED_TOKENS="${MAX_NUM_BATCHED_TOKENS:-4096}"
GPU_MEMORY_UTILIZATION="${GPU_MEMORY_UTILIZATION:-0.90}"

ARGS=(serve "$MODEL"
  --served-model-name qwen4-35b-a3b
  --trust-remote-code
  --tensor-parallel-size 2
  --distributed-executor-backend mp
  --dtype float16
  --max-model-len "$MAX_MODEL_LEN"
  --max-num-seqs "$MAX_NUM_SEQS"
  --max-num-batched-tokens "$MAX_NUM_BATCHED_TOKENS"
  --gpu-memory-utilization "$GPU_MEMORY_UTILIZATION"
  --language-model-only
  --enable-prefix-caching
  --host 0.0.0.0
  --port "$PORT")

if [[ "${MTP:-0}" == "1" ]]; then
  ARGS+=(--speculative-config '{"method":"mtp","num_speculative_tokens":2}')
fi

exec vllm "${ARGS[@]}"
