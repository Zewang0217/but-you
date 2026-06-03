#!/usr/bin/env bash
# DiOS M2：注册 LLM 模型、chat-assistant（service）Agent、OpenIM 事件订阅（幂等）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
DIOS_API="${DIOS_API:-http://127.0.0.1:8000}"
AGENT_JSON="$ROOT/workspace/bots/chat-assistant/agent.json"

if [[ -f "$ROOT/deploy/.env" ]]; then
  # shellcheck disable=SC1091
  source "$ROOT/deploy/.env"
fi

LLM_BASE_URL="${LLM_BASE_URL:-https://api.deepseek.com/v1}"
LLM_API_KEY="${LLM_API_KEY:-}"
LLM_MODEL="${LLM_MODEL:-deepseek-chat}"
MODEL_NAME="${MODEL_NAME:-default}"

py() { python3 -c "$1"; }

agents=$(curl -sf "$DIOS_API/api/os/agents")
agent_id=$(echo "$agents" | py "
import sys,json
name='chat-assistant'
for a in json.load(sys.stdin):
  if a.get('name')==name:
    print(a['id']); break
")

if [[ -z "${agent_id:-}" ]]; then
  agent_id=$(curl -sf -X POST "$DIOS_API/api/os/agents" -H 'Content-Type: application/json' -d "$(py "
import json
j=json.load(open('$AGENT_JSON'))
print(json.dumps({
  'name':'chat-assistant',
  'mode':'service',
  'description': j.get('description',''),
  'model': j.get('model','default'),
  'system_prompt': j.get('system_prompt',''),
}))
")" | py "import sys,json; print(json.load(sys.stdin)['id'])")
  echo "[OK] created service agent chat-assistant -> $agent_id"
else
  echo "[OK] agent exists: $agent_id"
fi

models=$(curl -sf "$DIOS_API/api/os/models")
has_model=$(echo "$models" | py "
import sys,json
print('yes' if any(m.get('name')=='$MODEL_NAME' for m in json.load(sys.stdin)) else 'no')
")

if [[ "$has_model" == "no" && -n "$LLM_API_KEY" && "$LLM_API_KEY" != sk-your-key-here ]]; then
  curl -sf -X POST "$DIOS_API/api/os/models" -H 'Content-Type: application/json' -d "$(py "
import json
print(json.dumps({
  'name':'$MODEL_NAME',
  'provider':'openai',
  'model':'$LLM_MODEL',
  'base_url':'$LLM_BASE_URL',
  'api_key':'$LLM_API_KEY',
  'display_name':'$LLM_MODEL',
}))
")" >/dev/null
  echo "[OK] registered LLM model: $MODEL_NAME"
elif [[ "$has_model" == "yes" ]]; then
  echo "[OK] model exists: $MODEL_NAME"
else
  echo "[WARN] skip model seed (set LLM_API_KEY in deploy/.env)"
fi

subs=$(curl -sf "$DIOS_API/api/os/agents/$agent_id/subscriptions")
has_sub=$(echo "$subs" | py "
import sys,json
subs=json.load(sys.stdin)
print('yes' if any('im.group_message' in (s.get('event_types') or []) for s in subs) else 'no')
")

if [[ "$has_sub" == "no" ]]; then
  curl -sf -X POST "$DIOS_API/api/os/agents/$agent_id/subscriptions" -H 'Content-Type: application/json' -d '{
    "source_pattern": "openim/*",
    "event_types": ["im.group_message"],
    "enabled": true
  }' >/dev/null
  echo "[OK] subscription im.group_message on openim/*"
else
  echo "[OK] subscription already exists"
fi

echo "im-bridge BOT_REGISTRY agent_id: chat-assistant (name) or $agent_id"
echo "Console: http://127.0.0.1:${NANAOS_CONSOLE_PORT:-3000}  API: $DIOS_API/docs"
