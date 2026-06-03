# Agent 验收报告（2026-06-03）

| 项 | 结果 |
|----|------|
| API 冒烟 | **5/5 PASS** |
| M2 Webhook path | **PASS**（修复后） |
| TC-WEB-017 @bot 回复 | **PASS**（群 `1897565145`，seq 11→12） |

## 根因（浏览器 @bot 无响应）

OpenIM 实际回调 URL：

`POST /webhook/openim/callbackAfterSendGroupMsgCommand`

im-bridge 原先只注册 `POST /webhook/openim?callbackCommand=...` → 容器内 **404**，仅手工 curl 能触发。

**修复**：`apps/im-bridge/app/webhook/openim.py` 增加 `@router.post("/openim/{command}")`。

## 环境

- OpenIM：Docker，`webhooks.yml` → `172.17.0.1:8100`
- im-bridge：宿主机 `dev-im-bridge.sh`（8100）
- 账号：`13900009998` / `Test1234!`

## 你可测

1. 硬刷新 Web → 登录（应数秒内进主页）
2. 群 **M2验收**（`1897565145`）或任意已邀 `bot` 的群 → `@bot 你好`
3. 脚本复验：`./tests/scripts/smoke-api.sh && ./tests/scripts/m2-webhook.sh`
