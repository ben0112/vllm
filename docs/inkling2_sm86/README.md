# Inkling-2-Mini on 2× RTX 3090 (SM86)

This branch is a **small, upstream-tracking 3090 recipe** on top of
vLLM **v0.35.0**. It is not a fork of the community kernel trees: the goal is
to keep rebasing onto upstream releases cheap.

## Support status

| Item | Status |
|---|---|
| Upstream base | vLLM `v0.35.0` (`4cc0dd4cb9`) |
| GPU | 2× RTX 3090, SM86, 24 GB each |
| Parallelism | TP2 + EP2 |
| Interconnect | NVLink preferred; PCIe needs `--disable-custom-all-reduce` and `NCCL_P2P_DISABLE=1` |
| Text | Yes |
| Vision | Yes, upstream FA2 fallback for SM86 (`vision.py`) |
| Default context | **4,096** (official v0.35 base) |
| Practical context | ~7.5K on this unpatched base (MAX_NUM_SEQS=1); 196K–262K needs the pinned community 3090 patch, not this branch |
| Speculation | DSpark, bundled `mtp.safetensors` |
| TensorRT-LLM / FlashInfer | not required |

Upstream vLLM 0.35 already contains the Ampere bring-up from
[#69165](https://github.com/vllm-project/vllm/pull/69165) and the SM8x
attention/prefill work from
[#70582](https://github.com/vllm-project/vllm/pull/70582). This branch does not
duplicate those changes.

## Known limitations

- vLLM's 3090 path is **not performance-tuned** the way QEngine is. Expect
  lower single-stream decode and higher first-start JIT cost.
- 196K/425K/1M contexts are **not supported by this unpatched v0.35 recipe**.
  The community 3090 build in `COMMUNITY_OPTIMIZATIONS.md` is required for those.
- Vision is supported by the upstream path, but the 3090 vision path is much
  less exercised than Hopper/Blackwell. Run the smoke test before relying on it.
- This branch is a recipe and maintenance skeleton, not a claim that every
  community kernel optimization has been ported.

## Quick start

```bash
cd examples/inkling2_sm86
docker build -t vllm-inkling2-sm86:0.35 .

docker run --rm --gpus '"device=2,3"' --ipc=host \
  -p 8000:8000 \
  -v /nvme/models:/models:ro \
  -e MODEL=/models/Inkling-2-Mini \
  vllm-inkling2-sm86:0.35
```

For PCIe (no NVLink):

```bash
-e DISABLE_CUSTOM_ALL_REDUCE=1
-e NCCL_P2P_DISABLE=1
-e VLLM_PCIE_COMM=1
```

## Validation

```bash
# text only
python examples/inkling2_sm86/smoke_test.py --url http://127.0.0.1:8000

# with an image
python examples/inkling2_sm86/smoke_test.py \
  --url http://127.0.0.1:8000 --image /path/to/image.png
```

## Updating

Fetch the next upstream tag and rebase the recipe branch:

```bash
git remote add upstream https://github.com/vllm-project/vllm.git  # once
scripts/inkling2-sm86/update-upstream.sh v0.36.0
```

The script refuses a dirty worktree, then fetches the tag and rebases. If a
future recipe file conflicts, resolve it against the new upstream and re-run
the static checks and smoke test.

## Community sources

See [COMMUNITY_OPTIMIZATIONS.md](COMMUNITY_OPTIMIZATIONS.md). The initial
patch queue is deliberately empty; performance patches are added only after
they apply cleanly to a released vLLM tag and pass the smoke test.
