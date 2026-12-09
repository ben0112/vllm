# Qwen4-35B-A3B on 2× RTX 3090 (SM86)

This branch is based on current `vllm-project/vllm` **main**, not v0.35. The
upstream Qwen4 recipe currently requires **vLLM 0.36/nightly** and the
dedicated Qwen4 image.

## Support status

| Item | Status |
|---|---|
| Upstream base | current `main` (Qwen4 recipe present) |
| Official FP8 checkpoint | **not viable on 2×3090**: loaded 19.3 GiB/card, only 0.29 GiB KV left at 0.90 utilization; 4K needs 0.35 GiB and fails |
| Community SM86-Fast checkpoint | externally measured on 2×3090 by vLLM PR #72035 |
| GPU | 2× RTX 3090, SM86, 24GB, TP2 |
| Context | official profile default **2048**; community SM86-Fast profile can test 262K |
| Vision | model is multimodal; `--language-model-only` disables vision |
| KV cache | FP8 on SM86; native NVFP4 KV is not available on SM86 |

## Two profiles

### 1. Official Qwen4-35B-A3B FP8 (experimental)

Uses the official `Qwen/Qwen4-35B-A3B-FP8` checkpoint and the dedicated Qwen4
image. This fork has **not** produced a 2×3090 benchmark for this profile.
Start conservative:

```bash
docker run --rm --gpus '"device=2,3"' --ipc=host --shm-size=4g \
  -p 8000:8000 \
  -e MODEL=Qwen/Qwen4-35B-A3B-FP8 \
  -e MAX_MODEL_LEN=2048 \
  qwen4-sm86:vllm-main
```

### 2. Community quant-mind SM86-Fast (measured externally)

PR [#72035](https://github.com/vllm-project/vllm/pull/72035) reports 2×3090
measurements with the community `quant-mind/Qwen4-35B-A3B-SM86-Fast`
checkpoint and a community Qwen4 patch, using the Qwen4 image/nightly:

- c=1 warm 145–164 tok/s
- c=6 warm 338.8 tok/s aggregate
- c=8 warm 547.8 tok/s aggregate
- 262K context, FP8 KV
- `--engram-config '{"disk_offload":true}'` for the ~41GB N-gram table
- Docker `--shm-size 4g`

The fork includes the runnable recipe but does **not** vendor the community
patch/checkpoint. Set `PROFILE=sm86-fast` to use those flags. The official
FP8 profile is only a 2K smoke recipe on 2×3090, not a usable long-context
deployment.

## Important

- The official Qwen4 recipe is `min_vllm_version: 0.36.0`; do not run this on
  the v0.35 Inkling branch.
- SM86 has no native NVFP4 KV; the measured community profile uses FP8 KV.
- 3090 official-checkpoint performance is unknown in this fork. The community
  numbers are not a promise for the official checkpoint.

## Smoke test

```bash
python examples/qwen4_sm86/smoke_test.py --url http://127.0.0.1:8000
python examples/qwen4_sm86/smoke_test.py --url http://127.0.0.1:8000 --image /path/image.png
```
