#!/usr/bin/env bash
# 本地开发：在宿主机启动 im-bridge（OpenIM 在 docker、Web 用 vite 5173 时）
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/apps/im-bridge"

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
  .venv/bin/pip install -i "${PIP_INDEX_URL:-https://pypi.tuna.tsinghua.edu.cn/simple}" -r requirements.txt
fi

export OPENIM_API_URL="${OPENIM_API_URL:-http://127.0.0.1:10002}"
export OPENIM_SECRET="${OPENIM_SECRET:-openIM123}"
export DIOS_API_URL="${DIOS_API_URL:-http://127.0.0.1:8000}"
export S3_ENDPOINT="${S3_ENDPOINT:-http://127.0.0.1:8333}"

echo "im-bridge → OPENIM_API_URL=$OPENIM_API_URL"
echo "health: http://127.0.0.1:8100/health"
echo "Webhook 需将 deploy/openim/webhooks.dev.yml 复制为 openim-docker/config/webhooks.yml 并重启 openim-server"

exec .venv/bin/uvicorn app.main:app --host 0.0.0.0 --port "${IM_BRIDGE_PORT:-8100}" --reload
