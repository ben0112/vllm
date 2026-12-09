#!/usr/bin/env bash
set -euo pipefail

PROFILE="${PROFILE:-official}"
PORT="${PORT:-8000}"
MAX_MODEL_LEN="${MAX_MODEL_LEN:-131072}"
MAX_NUM_SEQS="${MAX_NUM_SEQS:-4}"
MAX_NUM_BATCHED_TOKENS="${MAX_NUM_BATCHED_TOKENS:-4096}"
GPU_MEMORY_UTILIZATION="${GPU_MEMORY_UTILIZATION:-0.80}"

if [[ "$PROFILE" == "sm86-fast" ]]; then
  MODEL="${MODEL:-quant-mind/Qwen4-35B-A3B-SM86-Fast}"
  MAX_NUM_SEQS="${MAX_NUM_SEQS:-6}"
  EXTRA=(
    --language-model-only
    --disable-extensible-kv-cache
    --engram-config '{"disk_offload":true}'
    --speculative-config '{"method":"mtp","num_speculative_tokens":2,"index_share_for_mtp_iteration":true}'
  )
else
  MODEL="${MODEL:-Qwen/Qwen4-35B-A3B-FP8}"
  EXTRA=(
    --speculative-config '{"method":"mtp","num_speculative_tokens":3,"index_share_for_mtp_iteration":true}'
  )
fi

exec vllm serve "$MODEL" \
  --served-model-name qwen4-35b-a3b \
  --trust-remote-code \
  --enable-prefix-caching \
  --tensor-parallel-size 2 \
  --distributed-executor-backend mp \
  --dtype bfloat16 \
  --max-model-len "$MAX_MODEL_LEN" \
  --max-num-seqs "$MAX_NUM_SEQS" \
  --max-num-batched-tokens "$MAX_NUM_BATCHED_TOKENS" \
  --gpu-memory-utilization "$GPU_MEMORY_UTILIZATION" \
  --kv-cache-dtype fp8 \
  --reasoning-parser qwen4 \
  --tool-call-parser qwen4 \
  --enable-auto-tool-choice \
  "${EXTRA[@]}" \
  --host 0.0.0.0 \
  --port "$PORT"
