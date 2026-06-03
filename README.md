# But-You

多人群聊 AI 协作工具 POC — 人类与 Bot 同群对话，Agent 能力由 DiOS/DiAgent 治理。

**协作 Agent 请先读**：[AGENTS.md](AGENTS.md)（产品级规范、规则索引）。

## 架构概览

```
Web (React + OpenIM SDK)
    ↓
OpenIM Server          ← IM 层（成熟框架，不自研）
    ↓ Webhook
im-bridge              ← But-You App 层
    ↓
DiOS → DiAgent         ← Agent OS + 运行时
    ↓
SeaweedFS S3           ← 业务文件存储
```

- **聊天 UI**：`web/`（:5173）
- **Agent 管理**：DiOS Console（:3000）
- **IM Bridge API**：`apps/im-bridge/`（:8100）

详细架构见 [docs/architecture.md](docs/architecture.md)。

## 回归测试

- 用例：`tests/cases/`
- 冒烟：`./tests/scripts/smoke-api.sh`
- Agent 契约：`.cursor/skills/but-you-qa-regression/SKILL.md`
- M1 验收：`tests/reports/2026-06-03-m1-acceptance.md`
- 最近全量：`tests/reports/2026-06-03-retest-r3.md`
- Bot 入群：`./scripts/provision-bot.sh`（`GROUP_ID=群ID` 可选）
- M2 DiOS：`./scripts/sync-dios-src.sh` → `cd deploy && docker compose --profile dios-build build`；`./scripts/seed-dios-m2.sh`；Console **http://127.0.0.1:3000**

## 快速开始

```bash
./scripts/init.sh
# 编辑 deploy/.env（LLM_API_KEY、HOST_IP 等）

cd deploy
docker compose up -d

# 含 OpenIM（需 init 拉取 openim-docker）
docker compose -f docker-compose.yml -f docker-compose.openim.yml up -d
```

## 目录结构

```
but-you/
├── docs/           PRD、架构、介绍 PPT、用户手册
├── deploy/         Docker Compose 编排
├── apps/im-bridge/ OpenIM ↔ DiOS 桥接
├── web/            聊天前端
├── vendor/         DiOS、DiAgent（git submodule）
├── workspace/bots/ Bot 配置示例
└── demo/           演示脚本
```

## 预置 Bot

| Bot | OpenIM ID | 触发 | 说明 |
|-----|-----------|------|------|
| 助手 | `bot` | @mention | 被 `@bot` 时回复 |

配置模板见 `workspace/bots/chat-assistant/`。

## 存储

| 层 | 组件 | 用途 |
|----|------|------|
| POC | OpenIM MinIO | IM 媒体消息 |
| POC | SeaweedFS S3 | 纪要、Agent 输出等业务文件 |
| **长期** | SeaweedFS 统一 | 见 architecture.md STORAGE-001 |

## 里程碑

- [x] M0 Skeleton
- [x] M1 IM 联通（OpenIM + Web 聊天）— 见 [tests/reports/2026-06-03-m1-acceptance.md](tests/reports/2026-06-03-m1-acceptance.md)
- [ ] M2 Bot 对话（@ 触发 + DiAgent 回复）
- [ ] M3 纪要 Bot + SeaweedFS 持久化
- [ ] M4 Demo / 手册 / PPT 完善

## 依赖项目

- [OpenIM](https://github.com/openimsdk/open-im-server) — IM 框架
- [DiOS](https://github.com/HQIT/DiOS) — Agent 治理 OS
- [DiAgent](https://github.com/HQIT/DiAgent) — Agent 运行时
- [SeaweedFS](https://github.com/seaweedfs/seaweedfs) — S3 兼容对象存储

## License

MIT
