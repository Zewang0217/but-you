#!/usr/bin/env bash
# 【非默认】仅宿主机调试 im-bridge 代码时使用。
# 标准方式: cd deploy && docker compose -f docker-compose.yml -f docker-compose.openim.yml up -d im-bridge
# 并确保 webhooks 为 webhooks.dev.yml（172.17.0.1），见 deploy/openim/README.md
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [[ -f "$ROOT/deploy/.env" ]]; then
  set -a
  # shellcheck disable=SC1091
  source "$ROOT/deploy/.env"
  set +a
fi
cd "$ROOT/apps/im-bridge"

if [[ ! -d .venv ]]; then
  python3 -m venv .venv
  .venv/bin/pip install -i "${PIP_INDEX_URL:-https://pypi.tuna.tsinghua.edu.cn/simple}" -r requirements.txt
fi

# 宿主机 dev：不用 compose 内网主机名（nanaos-backend / openim-server）
export OPENIM_API_URL="http://127.0.0.1:10002"
export OPENIM_SECRET="${OPENIM_SECRET:-openIM123}"
export DIOS_API_URL="http://127.0.0.1:8000"
export LLM_BASE_URL="${LLM_BASE_URL:-https://api.deepseek.com/v1}"
export LLM_API_KEY="${LLM_API_KEY:-}"
export LLM_MODEL="${LLM_MODEL:-deepseek-chat}"
export S3_ENDPOINT="${S3_ENDPOINT:-http://127.0.0.1:8333}"

echo "im-bridge → OPENIM_API_URL=$OPENIM_API_URL DIOS_API_URL=$DIOS_API_URL"
echo "health: http://127.0.0.1:8100/health"
echo "Webhook: cp deploy/openim/webhooks.dev.yml → openim-docker/config/webhooks.yml && restart openim-server"
echo "Bot 用户: ./scripts/provision-bot.sh  (GROUP_ID=xxx 邀请入群)"

exec .venv/bin/uvicorn app.main:app --host 0.0.0.0 --port "${IM_BRIDGE_PORT:-8100}" --reload
