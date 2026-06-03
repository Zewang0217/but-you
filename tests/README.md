# But-You 测试资产

本目录存放**可回归**的测试用例、自动化冒烟脚本与历史报告。

## 目录

| 路径 | 说明 |
|------|------|
| [cases/web-ui.md](cases/web-ui.md) | Web UI 手工/浏览器用例（主回归清单） |
| [cases/api-smoke.md](cases/api-smoke.md) | OpenIM Chat / Bridge API 冒烟 |
| [cases/infra.md](cases/infra.md) | 依赖服务与 Docker 健康检查 |
| [scripts/smoke-api.sh](scripts/smoke-api.sh) | API 冒烟（可 CI 调用） |
| [reports/](reports/) | 按日期存放执行报告 |

## 快速执行

```bash
# 0. 注册 bot 并拉入测试群（可选 GROUP_ID=xxx）
./scripts/provision-bot.sh

# 1. 确认 Web 与 OpenIM 已启动（见 README 根目录）
./tests/scripts/smoke-api.sh

# 2. UI：由 Agent 按 .cursor/skills/but-you-qa-regression/SKILL.md 执行浏览器回归
```

## 测试账号（开发环境）

| 字段 | 值 |
|------|-----|
| 手机号 | `13900009998` |
| 密码 | `Test1234!` |
| 注册验证码 | `666666`（仅 dev） |

勿将生产密钥写入用例；账号可在 OpenIM Chat 重复注册（已存在则走登录）。

## 与 PRD 映射

- 功能验收：`docs/prd.md` §7、§12
- 线框对照：`docs/prd/wireframes/`
