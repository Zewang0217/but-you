#!/usr/bin/env bash
# M2：@bot Webhook 验收（OpenIM 真实 path + 群内 Bot 回复）
set -euo pipefail

BRIDGE_URL="${BRIDGE_URL:-http://127.0.0.1:8100}"
IM_API="${IM_API:-http://127.0.0.1:10002}"
CHAT_URL="${CHAT_URL:-http://127.0.0.1:10008}"
PHONE="${TEST_PHONE:-13900009998}"
PASS="${TEST_PASSWORD:-Test1234!}"
GROUP_ID="${GROUP_ID:-}"

fail=0
ok() { echo "[PASS] $*"; }
bad() { echo "[FAIL] $*"; fail=1; }

# OpenIM 容器实际请求 path（此前 404 会导致浏览器 @bot 无响应）
code=$(curl -s -o /dev/null -w '%{http_code}' -X POST \
  "$BRIDGE_URL/webhook/openim/callbackAfterSendGroupMsgCommand" \
  -H 'Content-Type: application/json' \
  -d '{"groupID":"0","sendID":"u1","content":"{\"content\":\"m2-path-probe\"}"}')
[[ "$code" == "200" ]] && ok "TC-M2-001 webhook path URL $code" || bad "TC-M2-001 webhook path $code"

login=$(curl -s -X POST "$CHAT_URL/account/login" \
  -H 'Content-Type: application/json' -H "operationID: m2-$(date +%s)" \
  -d "{\"platform\":5,\"areaCode\":\"+86\",\"phoneNumber\":\"$PHONE\",\"password\":\"$PASS\"}")
uid=$(echo "$login" | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['userID'])" 2>/dev/null) || uid=""
token=$(echo "$login" | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['imToken'])" 2>/dev/null) || token=""
[[ -n "$uid" && -n "$token" ]] && ok "TC-M2-002 login $uid" || { bad "TC-M2-002 login"; exit 1; }

if [[ -z "$GROUP_ID" ]]; then
  GROUP_ID=$(curl -s -X POST "$IM_API/group/get_joined_group_list" \
    -H 'Content-Type: application/json' -H "operationID: m2g" -H "token: $token" \
    -d "{\"fromUserID\":\"$uid\",\"pagination\":{\"pageNumber\":1,\"showNumber\":5}}" \
    | python3 -c "import sys,json; g=json.load(sys.stdin)['data'].get('groups') or []; print(g[0]['groupID'] if g else '')" 2>/dev/null) || true
fi
[[ -n "$GROUP_ID" ]] || { bad "TC-M2-003 no group"; exit 1; }
ok "TC-M2-003 group $GROUP_ID"

admin=$(curl -s -X POST "$IM_API/auth/get_admin_token" \
  -H 'Content-Type: application/json' -H 'operationID: m2a' \
  -d '{"secret":"openIM123","userID":"imAdmin"}' \
  | python3 -c "import sys,json; print(json.load(sys.stdin)['data']['token'])")
curl -sf -X POST "$IM_API/group/invite_user_to_group" \
  -H 'Content-Type: application/json' -H 'operationID: m2i' -H "token: $admin" \
  -d "{\"groupID\":\"$GROUP_ID\",\"invitedUserIDs\":[\"bot\"],\"reason\":\"m2-test\"}" >/dev/null 2>&1 || true

seq_before=$(curl -s -X POST "$IM_API/msg/newest_seq" \
  -H 'Content-Type: application/json' -H 'operationID: m2s' -H "token: $token" \
  -d "{\"userID\":\"$uid\",\"conversationID\":\"sg_${GROUP_ID}\"}" \
  | python3 -c "import sys,json; d=json.load(sys.stdin)['data']; print(d.get('maxSeqs',{}).get('sg_${GROUP_ID}', d) if isinstance(d,dict) else d)" 2>/dev/null) || seq_before=0

curl -s -X POST "$BRIDGE_URL/webhook/openim/callbackAfterSendGroupMsgCommand" \
  -H 'Content-Type: application/json' \
  -d "{\"groupID\":\"$GROUP_ID\",\"sendID\":\"$uid\",\"content\":\"{\\\"content\\\":\\\"@bot m2-accept\\\"}\",\"atUserList\":[\"bot\"]}" >/dev/null

seq_after="$seq_before"
for _ in 1 2 3 4 5 6 7 8 9 10; do
  sleep 2
  seq_after=$(curl -s -X POST "$IM_API/msg/newest_seq" \
    -H 'Content-Type: application/json' -H 'operationID: m2s2' -H "token: $token" \
    -d "{\"userID\":\"$uid\",\"conversationID\":\"sg_${GROUP_ID}\"}" \
    | python3 -c "import sys,json; d=json.load(sys.stdin)['data']; k='sg_${GROUP_ID}'; print(d.get('maxSeqs',{}).get(k,0) if isinstance(d,dict) else 0)" 2>/dev/null) || seq_after=0
  [[ "${seq_after:-0}" -gt "${seq_before:-0}" ]] && break
done

if [[ "${seq_after:-0}" -gt "${seq_before:-0}" ]]; then
  ok "TC-WEB-017 seq $seq_before -> $seq_after (bot message)"
else
  bad "TC-WEB-017 no new seq in group $GROUP_ID"
fi

exit "$fail"
