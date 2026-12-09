# Patch queue

This directory is intentionally small. The initial v0.35 recipe needs **no
source patch** for the basic SM86 text path; those changes are already in
upstream vLLM.

Add a patch only when all of the following is true:

1. It applies to a released vLLM tag with `git apply --check`.
2. It is gated by an environment variable or opt-in config where possible.
3. It has a source link, license, and measured smoke-test/benchmark result.
4. It does not depend on a pinned community Docker image.

## Pending ports

- TheInfamousJrod: fused DSpark Markov head, SM86 attention tuning.
- VoltInkling: PCIe/no-NVLink sm86 kernels.
- peaster: Ampere kernel tuning beyond upstream #69165/#70582.
- snailbrainx: sm80 kernels (verify sm86 compatibility first).

Do not paste an entire community kernel tree into this branch. Port one
change at a time and keep the rebase cost visible.
