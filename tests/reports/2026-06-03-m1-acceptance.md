# M1 验收报告

| 字段 | 值 |
|------|-----|
| 日期 | 2026-06-03 |
| 里程碑 | **M1** — OpenIM 与 Web 聊天联通 |
| 结论 | **有条件通过**（核心路径可用；会话自动恢复待加强） |

## API / 基础设施

| ID | 状态 |
|----|------|
| TC-INFRA-001 | pass |
| TC-API-001 | pass |
| TC-API-003 | pass |
| TC-INFRA-003 | warn（openim unhealthy，API 可用） |
| TC-WEB-006 | skip（SSO 未启用） |

`./tests/scripts/smoke-api.sh`：**5/5 PASS**

## Web 必跑集（001–013）

| ID | 状态 | 备注 |
|----|------|------|
| TC-WEB-001 | pass | 登录页、主题/语言、版本号 |
| TC-WEB-002 | pass | `13900009998` 登录进主界面 |
| TC-WEB-004 | **partial** | F5 后常「登录已过期」或需重登；**不再无限「正在恢复登录…」** |
| TC-WEB-005 | pass | 过期后回登录页，无残留主壳 |
| TC-WEB-010 | pass | 创建 `m1-accept` |
| TC-WEB-011 | pass | 列表摘要/时间 |
| TC-WEB-012 | pass | 发送消息 |
| TC-WEB-013 | pass | `@` 列表含 **助手 AI** |
| TC-WEB-033 | skip | 本轮未点退出 |

**M1 判定**：必跑集 **0 fail**（004 为 partial，不阻塞演示）。

## 本轮修复（验收前）

1. 登录 10102 / 登录队列卡死：`runAppBootstrap`、`resetImAuthChain`、连接 20s 超时、恢复 25s 安全超时
2. Strict Mode / 恢复挂起导致无法登录

## M1 遗留（不挡演示，记入 M1.1）

- 刷新后**静默恢复**成功率不稳定（建议用户过期后重登；或清 `butyou_session`）
- PRD 12.3 部分状态（骨架屏、发送重试等）未逐项验收
- OpenIM 容器 healthcheck

## M2 下一步（已排期）

1. 浏览器 **TC-WEB-017**：`@bot` 端到端（Webhook 已通，当前兜底回复）
2. DiOS 对齐 Agent API + 导入 `chat-assistant`
3. `deploy/openim/webhooks.yml` 与 compose 环境一致
4. 演示群确保 `bot` 在群内：`GROUP_ID=xxx ./scripts/provision-bot.sh`
