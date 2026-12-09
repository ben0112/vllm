# Qwen4-35B-A3B on 2× Radeon RX 7900 XTX (gfx1100)

> **Experimental / tracking only; tested 2026-12-10 and not runnable.**
> The 2×7900 XTX test with the official FP8 checkpoint and
> `vllm/vllm-openai-rocm:qwen4` failed during distributed initialization:
> `NCCL error: unhandled cuda error` / `hipIpcGetMemHandle failed: invalid argument`.
> The current production choice for this hardware is Carnelian/Strata, not
> this recipe.

## Upstream status

- Qwen4 model code has an AMD path, but the official Qwen4 recipe lists
  MI350X/MI355X/M890/810e, **not RX 7900 / gfx1100**.
- The full RDNA3 inference stack is still an open tracking PR:
  [#57925](https://github.com/vllm-project/vllm/pull/57925) — explicitly
  **DO NOT MERGE**.
- Several Qwen4 gfx1100 pieces are separate open PRs:
  - [#72659](https://github.com/vllm-project/vllm/pull/72659) QSA tile width
  - [#60657](https://github.com/vllm-project/vllm/pull/60657) fused
    HyperConnection
  - [#72128](https://github.com/vllm-project/vllm/pull/72128) RDNA3 MoE decode
    tail
- Therefore this branch provides a **starting recipe**, not a validated
  deployment.

## What this recipe assumes

- 2× RX 7900 XTX, 24GB each, TP2
- vLLM ROCm Qwen4 image `vllm/vllm-openai-rocm:qwen4`
- Official FP8 Qwen4 checkpoint (`Qwen/Qwen4-35B-A3B-FP8`)
- 131072 context to start
- `--dtype float16`, `--language-model-only`, prefix caching
- No MTP by default; enable `MTP=1` only after validating the ROCm draft path

It has now been smoke-tested at 2K context and **fails before serving** at the
NCCL/HIP IPC step. The 2×7900 XTX production remains model 94 (Carnelian
0.1.75, 1M context).

## Run

```bash
docker compose -f examples/qwen4_7900xtx/compose.yaml up --build
```

or:

```bash
docker run --rm --device=/dev/kfd --device=/dev/dri \
  --ipc=host --shm-size=4g \
  -p 8000:8000 \
  -v /nvme/models:/models:ro \
  -e MODEL=/models/Qwen4-35B-A3B-FP8 \
  qwen4-7900xtx:vllm-qwen4
```

## Smoke

```bash
python examples/qwen4_7900xtx/smoke_test.py --url http://127.0.0.1:8000
```

## Honest expectation

- If it starts, expect lower performance than the current Carnelian 1M setup;
  the PCIe/ROCm path is not tuned.
- Qwen4's official FP8 checkpoint may not fit or may hit unsupported ROCm
  kernels on gfx1100.
- Do not replace model 94 based on this branch until a measured A/B passes.
