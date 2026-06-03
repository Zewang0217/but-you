#!/usr/bin/env bash
# 在 OpenIM 注册 bot 用户，并可选拉入指定群
set -euo pipefail

OPENIM_API="${OPENIM_API:-http://127.0.0.1:10002}"
SECRET="${OPENIM_SECRET:-openIM123}"
BOT_ID="${BOT_ID:-bot}"
BOT_NAME="${BOT_NAME:-助手}"
GROUP_ID="${GROUP_ID:-}"

op_id() { echo "provision-$(date +%s)-$RANDOM"; }

admin_token=$(curl -sf -X POST "$OPENIM_API/auth/get_admin_token" \
  -H "Content-Type: application/json" \
  -H "operationID: $(op_id)" \
  -d "{\"secret\":\"$SECRET\",\"userID\":\"imAdmin\"}" \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['token'])")

check=$(curl -sf -X POST "$OPENIM_API/user/account_check" \
  -H "Content-Type: application/json" \
  -H "operationID: $(op_id)" \
  -H "token: $admin_token" \
  -d "{\"checkUserIDs\":[\"$BOT_ID\"]}" \
  | python3 -c "import sys,json; d=json.load(sys.stdin)['data']['results'][0]; print(d.get('accountStatus',0))")

if [[ "$check" != "1" ]]; then
  curl -sf -X POST "$OPENIM_API/user/user_register" \
    -H "Content-Type: application/json" \
    -H "operationID: $(op_id)" \
    -H "token: $admin_token" \
    -d "{\"users\":[{\"userID\":\"$BOT_ID\",\"nickname\":\"$BOT_NAME\"}]}" >/dev/null
  echo "[OK] registered OpenIM user: $BOT_ID"
else
  echo "[OK] user already exists: $BOT_ID"
fi

if [[ -n "$GROUP_ID" ]]; then
  curl -sf -X POST "$OPENIM_API/group/invite_user_to_group" \
    -H "Content-Type: application/json" \
    -H "operationID: $(op_id)" \
    -H "token: $admin_token" \
    -d "{\"groupID\":\"$GROUP_ID\",\"invitedUserIDs\":[\"$BOT_ID\"],\"reason\":\"provision-bot\"}" >/dev/null \
    && echo "[OK] invited $BOT_ID to group $GROUP_ID" \
    || echo "[WARN] invite failed (maybe already in group or not owner)"
fi

echo "Done. In Web: invite member 'bot' or set GROUP_ID=... ./scripts/provision-bot.sh"
