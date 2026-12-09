#!/usr/bin/env bash
set -euo pipefail

MODEL="${MODEL:-/models/Inkling-2-Mini}"
PORT="${PORT:-8000}"
MAX_MODEL_LEN="${MAX_MODEL_LEN:-262144}"
MAX_NUM_SEQS="${MAX_NUM_SEQS:-8}"
MAX_NUM_BATCHED_TOKENS="${MAX_NUM_BATCHED_TOKENS:-8192}"
GPU_MEMORY_UTILIZATION="${GPU_MEMORY_UTILIZATION:-0.92}"
TP="${TP:-2}"

ARGS=(serve "$MODEL"
  --served-model-name inkling-2-mini
  --tensor-parallel-size "$TP"
  --max-model-len "$MAX_MODEL_LEN"
  --max-num-seqs "$MAX_NUM_SEQS"
  --max-num-batched-tokens "$MAX_NUM_BATCHED_TOKENS"
  --gpu-memory-utilization "$GPU_MEMORY_UTILIZATION"
  --prefix-cache-retention-interval 512
  --reasoning-parser inkling
  --tool-call-parser inkling
  --enable-auto-tool-choice
  --host 0.0.0.0
  --port "$PORT")

if [[ "${DISABLE_CUSTOM_ALL_REDUCE:-0}" == "1" ]]; then
  ARGS+=(--disable-custom-all-reduce)
fi

if [[ "${DSPARK:-1}" == "1" ]]; then
  if [[ -n "${SPECULATIVE_CONFIG:-}" ]]; then
    SPEC="$SPECULATIVE_CONFIG"
  else
    SPEC='{"method":"dspark","num_speculative_tokens":7,"draft_sample_method":"probabilistic","num_speculative_tokens_per_batch_size":[[1,1,7],[2,16,3]]}'
  fi
  ARGS+=(--speculative-config "$SPEC")
fi

if [[ "${ENFORCE_EAGER:-0}" == "1" ]]; then
  ARGS+=(--enforce-eager)
fi

exec vllm "${ARGS[@]}"
