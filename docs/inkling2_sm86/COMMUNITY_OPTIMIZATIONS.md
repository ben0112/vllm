# Community 3090 optimizations: what we use and what is pending

The upstream vLLM 0.35 release already includes the basic Ampere path. The
community projects below contain useful tuning, but most are pinned to an
older vLLM image/commit. This branch keeps them as a **patch queue**, not as a
hard fork of their kernels.

| Source | Useful idea | Status in this branch |
|---|---|---|
| [vLLM #69165](https://github.com/vllm-project/vllm/pull/69165) | Ampere/SM86 Inkling bring-up | **upstream**, no patch |
| [vLLM #70582](https://github.com/vllm-project/vllm/pull/70582) | SM80/86/89 Triton attention / split-KV prefill | **upstream**, no patch |
| [peaster/inkling-2-mini-vllm-2x3090](https://github.com/peaster/inkling-2-mini-vllm-2x3090) | 2×3090 tuning, vision, DSpark, 425K recipes | runtime flags + vision recipe; kernel diff not applied (pinned to 11/20 build) |
| [idoru/inkling-2-mini-twin-3090-nvlink](https://github.com/idoru/inkling-2-mini-twin-3090-nvlink) | 2×3090 NVLink, 262K, 32 streams | recipe comparison only |
| [TheInfamousJrod/inkling2-sm86-lossless-tuning](https://github.com/TheInfamousJrod/inkling2-sm86-lossless-tuning) | fused DSpark Markov, deterministic Humming autotuner | **pending**; port and A/B on v0.35 |
| [VoltInkling](https://github.com/mdwitr0/VoltInkling) | PCIe/no-NVLink sm86 kernels, BF16/FP8 KV | **pending**; only PCIe flags integrated |
| [lulakien/inkling2-mini-3090-recipe](https://github.com/lulakien/inkling2-mini-3090-recipe) | 262K/512K/1M configuration matrix | recipe reference; 262K default |
| [snailbrainx/inkling-2-mini-sm80](https://github.com/snailbrainx/inkling-2-mini-sm80) | Ampere kernels | **pending**; sm80-oriented |

## Patch policy

1. Every patch must apply to a released vLLM tag with `git apply --check`.
2. It must be behind an environment flag or an opt-in config where possible.
3. It must include a source link, license, and a smoke-test result.
4. A patch that only works on a pinned dev image is not merged into this branch.

## Why not copy the whole community image?

The community 3090 builds are valuable precisely because they pin a specific
vLLM image and patch it. Copying those kernel trees into a moving upstream
branch would make rebases expensive and obscure provenance. This branch keeps
the upstream baseline auditable and ports only the changes that survive an
upstream rebase.
