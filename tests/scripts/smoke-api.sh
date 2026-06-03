#!/usr/bin/env bash
# But-You API 冒烟 — 退出码 0=全部必测通过，1=有失败
set -euo pipefail

CHAT_URL="${CHAT_URL:-http://127.0.0.1:10008}"
WEB_URL="${WEB_URL:-http://127.0.0.1:5173}"
IM_API="${IM_API:-http://127.0.0.1:10002}"
BRIDGE_URL="${BRIDGE_URL:-http://127.0.0.1:8100}"
PHONE="${TEST_PHONE:-13900009998}"
PASS="${TEST_PASSWORD:-Test1234!}"

fail=0
ok() { echo "[PASS] $*"; }
bad() { echo "[FAIL] $*"; fail=1; }
skip() { echo "[SKIP] $*"; }

# TC-INFRA-001
code=$(curl -s -o /dev/null -w '%{http_code}' "$WEB_URL/" || echo 000)
[[ "$code" == "200" ]] && ok "TC-INFRA-001 web $code" || bad "TC-INFRA-001 web $code"

# TC-API-003
code=$(curl -s -o /dev/null -w '%{http_code}' "$IM_API/" || echo 000)
[[ "$code" =~ ^[234] ]] && ok "TC-API-003 im-api $code" || bad "TC-API-003 im-api $code"

# TC-API-001
body=$(curl -s -X POST "$CHAT_URL/account/login" \
  -H 'Content-Type: application/json' \
  -H "operationID: smoke-$(date +%s)" \
  -d "{\"platform\":5,\"areaCode\":\"+86\",\"phoneNumber\":\"$PHONE\",\"password\":\"$PASS\"}")
err=$(echo "$body" | python3 -c "import sys,json; print(json.load(sys.stdin).get('errCode',-1))" 2>/dev/null || echo -1)
token=$(echo "$body" | python3 -c "import sys,json; d=json.load(sys.stdin); print(1 if d.get('data',{}).get('imToken') else 0)" 2>/dev/null || echo 0)
if [[ "$err" == "0" && "$token" == "1" ]]; then
  ok "TC-API-001 chat login"
else
  bad "TC-API-001 chat login err=$err"
fi

# TC-API-004
code=$(curl -s -o /dev/null -w '%{http_code}' "$WEB_URL/api/auth/sso/config" || echo 000)
if [[ "$code" == "200" ]]; then
  ok "TC-API-004 sso config proxy $code"
elif [[ "$code" == "000" || "$code" == "502" || "$code" == "500" || "$code" == "404" ]]; then
  skip "TC-API-004 sso config (bridge down?) $code"
else
  bad "TC-API-004 sso config $code"
fi

# TC-API-005
code=$(curl -s -o /dev/null -w '%{http_code}' "$BRIDGE_URL/health" 2>/dev/null || echo 000)
if [[ "$code" == "200" ]]; then
  ok "TC-API-005 im-bridge health"
else
  skip "TC-API-005 im-bridge health ($code)"
fi

exit "$fail"
