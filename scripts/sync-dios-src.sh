#!/usr/bin/env bash
# 同步 DiOS / DiAgent 到 but-you 可用的最新分支（源码构建用）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIOS_DIR="$ROOT/vendor/DiOS"
DIOS_BRANCH="${DIOS_BRANCH:-feat/event-subscription-governance-20260418}"
DIAGENT_BRANCH="${DIAGENT_BRANCH:-chore/llm-factory-adjustments}"

cd "$ROOT"

if [[ ! -d "$DIOS_DIR/.git" ]]; then
  echo "==> clone DiOS ($DIOS_BRANCH)..."
  git clone -b "$DIOS_BRANCH" --recurse-submodules https://github.com/HQIT/DiOS.git "$DIOS_DIR"
else
  echo "==> update DiOS..."
  git -C "$DIOS_DIR" fetch origin
  git -C "$DIOS_DIR" checkout "$DIOS_BRANCH"
  git -C "$DIOS_DIR" pull --ff-only origin "$DIOS_BRANCH" || true
fi

echo "==> DiAgent -> $DIAGENT_BRANCH"
git -C "$DIOS_DIR/DiAgent" fetch origin
git -C "$DIOS_DIR/DiAgent" checkout "$DIAGENT_BRANCH"
git -C "$DIOS_DIR/DiAgent" pull --ff-only origin "$DIAGENT_BRANCH" || true

# Runtime Manager 需要 workspace 下共享 cli（@ 工具等）
mkdir -p "$ROOT/workspace/cli"
if [[ -f "$DIOS_DIR/cli/dios" ]]; then
  cp -f "$DIOS_DIR/cli/dios" "$ROOT/workspace/cli/dios"
  chmod +x "$ROOT/workspace/cli/dios"
fi

echo "DiOS:  $(git -C "$DIOS_DIR" rev-parse --short HEAD) ($DIOS_BRANCH)"
echo "DiAgent: $(git -C "$DIOS_DIR/DiAgent" rev-parse --short HEAD) ($DIAGENT_BRANCH)"
echo "OK. 构建: cd deploy && docker compose --profile dios-build build"
