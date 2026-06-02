#!/usr/bin/env bash
# 启动 PRD 本地预览（先构建再开服务）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
PORT="${1:-8765}"

"$ROOT/scripts/build-docs.sh"

echo "==> PRD: http://127.0.0.1:${PORT}/prd/index.html"
cd "$ROOT/docs" && exec python3 -m http.server "$PORT"
