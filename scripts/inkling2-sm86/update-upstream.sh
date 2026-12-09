#!/usr/bin/env bash
# Rebase this recipe branch onto a vLLM release tag.
# Usage: scripts/inkling2-sm86/update-upstream.sh v0.35.0
set -euo pipefail

TAG="${1:?usage: $0 <vllm-tag>}"
if [[ -n "$(git status --porcelain)" ]]; then
  echo "worktree is dirty; commit or stash before rebasing" >&2
  exit 1
fi

git fetch upstream "refs/tags/${TAG}:refs/tags/${TAG}" --force
git rebase "$TAG"
echo "rebased $(git branch --show-current) onto ${TAG}"
