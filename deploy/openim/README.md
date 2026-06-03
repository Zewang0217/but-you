# OpenIM 部署

But-You 使用 [openim-docker](https://github.com/openimsdk/openim-docker) 作为 IM 层。

## 标准启动（Compose 编排）

在 **but-you 根目录**：

```bash
./scripts/init.sh
# 编辑 deploy/.env（LLM_API_KEY 等）

cd deploy
docker compose -f docker-compose.yml -f docker-compose.openim.yml up -d
```

- **im-bridge**：`deploy/docker-compose.yml` 中的 `im-bridge` 容器（非宿主机脚本）
- **Webhook**：`config/webhooks.yml` → `http://im-bridge:8100/webhook/openim`（`init.sh` 会从 `deploy/openim/webhooks.yml` 同步）
- 修改 webhook 后：`docker compose -f docker-compose.yml -f docker-compose.openim.yml restart openim-server`

## 初始化

```bash
./scripts/init.sh   # submodule + 同步 webhooks.yml
```

## 端口

| 端口 | 服务 |
|------|------|
| 10001 | WebSocket |
| 10002 | REST API |
| 10008 | Chat API |
| 8100 | im-bridge（映射宿主机） |

## 宿主机调试（可选，非默认）

仅改 bridge 代码、不想重建镜像时：

```bash
docker compose -f docker-compose.yml -f docker-compose.openim.yml stop im-bridge
cp deploy/openim/webhooks.dev.yml deploy/openim/openim-docker/config/webhooks.yml
docker compose -f docker-compose.yml -f docker-compose.openim.yml restart openim-server
./scripts/dev-im-bridge.sh
```

恢复编排：`cp deploy/openim/webhooks.yml deploy/openim/openim-docker/config/webhooks.yml` 后 restart `openim-server`，再 `docker compose ... up -d im-bridge`。
