# 基础设施检查用例

| ID | 检查 | 命令/方式 | 预期 |
|----|------|-----------|------|
| TC-INFRA-001 | Web dev | `curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:5173/` | `200` |
| TC-INFRA-002 | OpenIM 端口 | `ss -lntp \| grep -E '10001\|10002\|10008'` | 三端口 LISTEN |
| TC-INFRA-003 | openim-server 健康 | `docker inspect openim-server --format '{{.State.Health.Status}}'` | `healthy`（POC 可记录 unhealthy 但 API 可用） |
| TC-INFRA-004 | im-bridge 容器 | `docker ps --filter name=im-bridge` | Up；否则 TC-WEB-006/017 blocked |
| TC-INFRA-005 | Webhook 配置 | 读 `deploy/openim/webhooks.yml` | `url` 指向 `im-bridge:8100` |
| TC-INFRA-006 | DiOS/DiAgent | compose 中相关服务 Up | M2 Bot 链路前置 |
