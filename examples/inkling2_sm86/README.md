# Inkling-2-Mini on 2× RTX 3090

Minimal vLLM v0.35.0 recipe. This is intentionally small: it does not vendor
community kernels, it gives the upstream model a tested 3090 configuration.

## Build

```bash
docker build -t vllm-inkling2-sm86:0.35 .
```

## Run (NVLink pair)

```bash
docker run --rm --gpus '"device=2,3"' --ipc=host \
  -p 8000:8000 \
  -v /nvme/models:/models:ro \
  -e MODEL=/models/Inkling-2-Mini \
  -e MAX_MODEL_LEN=262144 \
  vllm-inkling2-sm86:0.35
```

## Run (PCIe, no NVLink)

```bash
docker run --rm --gpus '"device=2,3"' --ipc=host \
  -p 8000:8000 \
  -v /nvme/models:/models:ro \
  -e MODEL=/models/Inkling-2-Mini \
  -e DISABLE_CUSTOM_ALL_REDUCE=1 \
  -e NCCL_P2P_DISABLE=1 \
  -e VLLM_PCIE_COMM=1 \
  vllm-inkling2-sm86:0.35
```

## Smoke test

```bash
python smoke_test.py --url http://127.0.0.1:8000
python smoke_test.py --url http://127.0.0.1:8000 --image /path/to/image.png
```

## Notes

- First boot is slow because Triton/Humming kernels are JIT-compiled. Reuse the
  container or mount the JIT caches for repeat starts.
- `MAX_MODEL_LEN=262144` is the recipe default, not a hard model limit. Try
  larger values only with a measured KV-pool check.
- The model is text + image capable on the upstream path; the smoke test sends
  an image only when `--image` is passed.
