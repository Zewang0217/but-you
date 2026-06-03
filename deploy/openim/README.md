# OpenIM 部署

But-You 使用 [openim-docker](https://github.com/openimsdk/openim-docker) 作为 IM 层，不自研 IM 中间件。

## 初始化

```bash
# 在 but-you 根目录
git submodule update --init deploy/openim/openim-docker
cp deploy/openim/webhooks.yml deploy/openim/openim-docker/config/webhooks.yml
```

## Webhook 配置

`webhooks.yml` 已预配置将群消息事件推送到 im-bridge：

- `afterSendGroupMsg` → `http://im-bridge:8100/webhook/openim`

**本地开发**（OpenIM 在 Docker、im-bridge 在宿主机 `8100`）：

```bash
cp deploy/openim/webhooks.dev.yml deploy/openim/openim-docker/config/webhooks.yml
docker compose -f docker-compose.yaml restart openim-server   # 在 openim-docker 目录
./scripts/dev-im-bridge.sh   # but-you 根目录
```

挂载方式见 `deploy/docker-compose.yml` 中 openim-server 的 volumes。

## 启动

OpenIM 服务通过顶层 compose 的 `openim` profile 启动：

```bash
cd deploy
docker compose --profile openim up -d
```

首次启动需拉取较多镜像（mongo/redis/kafka/etcd/minio 等），请耐心等待 1–3 分钟。

## 端口

| 端口 | 服务 |
|------|------|
| 10001 | WebSocket 消息网关 |
| 10002 | REST API |
| 10008 | Chat API |
| 10005 | MinIO（IM 媒体，POC 阶段） |

## 长期目标

IM 媒体存储将从 OpenIM 内置 MinIO 迁移至 SeaweedFS S3，见 `docs/architecture.md` STORAGE-001。
