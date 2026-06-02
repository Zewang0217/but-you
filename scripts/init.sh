#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "==> But-You 初始化"

# git submodules
if [ -d .git ]; then
  echo "==> 更新 git submodules..."
  git submodule update --init --recursive
fi

# deploy/.env
if [ ! -f deploy/.env ]; then
  cp deploy/.env.example deploy/.env
  echo "==> 已创建 deploy/.env，请编辑 LLM_API_KEY 等配置"
fi

# OpenIM submodule
OPENIM_DIR="deploy/openim/openim-docker"
if [ ! -d "$OPENIM_DIR" ]; then
  echo "==> 克隆 openim-docker..."
  git clone --depth 1 https://github.com/openimsdk/openim-docker.git "$OPENIM_DIR"
fi

# OpenIM .env
if [ ! -f "$OPENIM_DIR/.env" ]; then
  cp "$OPENIM_DIR/.env" "$OPENIM_DIR/.env.bak" 2>/dev/null || true
  if [ -f "$OPENIM_DIR/.env" ]; then
    echo "==> OpenIM .env 已存在"
  else
    echo "==> 请复制 $OPENIM_DIR/.env 并设置 OPENIM_IP"
    [ -f "$OPENIM_DIR/.env.example" ] && cp "$OPENIM_DIR/.env.example" "$OPENIM_DIR/.env" || true
  fi
fi

# Webhook 配置
if [ -f deploy/openim/webhooks.yml ]; then
  mkdir -p "$OPENIM_DIR/config"
  cp deploy/openim/webhooks.yml "$OPENIM_DIR/config/webhooks.yml"
  echo "==> 已同步 OpenIM webhooks.yml"
fi

echo ""
echo "初始化完成。下一步："
echo "  1. 编辑 deploy/.env"
echo "  2. cd deploy && docker compose up -d"
echo "  3. 含 OpenIM: docker compose -f docker-compose.yml -f docker-compose.openim.yml up -d"
