#!/usr/bin/env bash
# 标准全栈：Compose 编排（含 OpenIM + im-bridge 容器）
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
[[ -f deploy/.env ]] || cp deploy/.env.example deploy/.env
./scripts/init.sh
cd "$ROOT/deploy"
exec docker compose -f docker-compose.yml -f docker-compose.openim.yml up -d "$@"
