# API 冒烟用例

| ID | 方法 | URL | 请求要点 | 预期 |
|----|------|-----|----------|------|
| TC-API-001 | POST | `http://127.0.0.1:10008/account/login` | `phoneNumber`+`password`+`platform:5` | `errCode=0`，`data.imToken` 非空 |
| TC-API-002 | POST | `http://127.0.0.1:10008/account/register` | dev `verifyCode:666666` | `errCode=0` 或 `20004` 后改登录 |
| TC-API-003 | GET | `http://127.0.0.1:10002/` | — | HTTP 响应（非连接拒绝） |
| TC-API-004 | GET | `http://127.0.0.1:5173/api/auth/sso/config` | Vite 代理到 bridge | `enabled` 字段 JSON；bridge 未启时可 skip |
| TC-API-005 | GET | `http://127.0.0.1:8100/health` | im-bridge | `200` + 健康 JSON |

自动化：`tests/scripts/smoke-api.sh`
