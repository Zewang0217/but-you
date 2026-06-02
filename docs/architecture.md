# But-You 架构

> 多人群聊 AI 工具 POC — 人类与 Bot 同群协作，支持自动纪要等智能体能力。

## 分层架构

```
客户端层    ──  web/ (POC) → Electron / Flutter / iOS / Android / Desktop
               │ (OpenIM Client SDK — 统一协议，多端复用)
               ▼
IM 层       ──  OpenIM Server
               │ (消息/群组/在线/媒体/Webhook/REST)
               ▼
App 层      ──  im-bridge (But-You IM App)
               │ (OpenIM Webhook → DiOS Event → Agent 回复)
               ▼
OS 层       ──  DiOS (NANA-OS) — vendor/DiOS
               │ (Agent 治理、事件路由、LLM/MCP/Skills 管理)
               ▼
Agent 层    ──  DiAgent — vendor/DiAgent
               (service 模式：群聊 Bot；task 模式：定时纪要等)
```

## 各层职责

### IM 层（OpenIM）

- 不自研 IM 中间件，使用 [OpenIM](https://github.com/openimsdk/open-im-server)
- 提供 WebSocket 实时消息、群组、用户管理
- 通过 Webhook 将群消息事件推送到 `im-bridge`
- 通过 REST API 让 Bot 以群成员身份发消息

### App 层（im-bridge）

类比 DiOS 架构中的 Chat App，专责 IM 场景：

- 接收 OpenIM Webhook（`afterSendGroupMsg` 等）
- 按 Agent 配置的触发策略路由消息：
  - **mention**：被 `@` 才触发（默认）
  - **listen_all**：群内所有消息均推送（如纪要 Bot）
- 将 IM 事件转换为 DiOS Event，匹配订阅规则
- 获取 DiAgent 回复后，通过 OpenIM REST API 发回群聊
- 业务文件（纪要 PDF、Agent 输出等）写入 SeaweedFS

### OS 层（DiOS）

- Agent 生命周期管理（创建、配置、启停）
- LLM 端点池、MCP Server、Skills 统一注册
- 事件订阅与路由（Webhook / Cron / 自定义）
- Runtime Manager 按需启动 DiAgent 容器
- **管理界面**：DiOS Console（`:3000`），POC 阶段直接使用，不在 web 重复建设

### Agent 层（DiAgent）

- `mode=service`：常驻 HTTP 服务，供群聊实时交互
- `mode=task`：一次性任务（定时总结、批量处理）
- 每个 Bot = 一个 Agent，具备独立角色提示词 + Skills + MCP Tools

## 对象存储

### 当前（POC 双层）

| 用途 | 存储 | 说明 |
|------|------|------|
| IM 原生媒体（图片/视频/语音/文件消息） | OpenIM 内置 MinIO | OpenIM docker 自带，零配置 |
| 业务文件（纪要、Agent 输出、大文件归档） | SeaweedFS S3 | `im-bridge` 通过 boto3 读写 |

### 长期目标（统一 SeaweedFS）

> **TODO [STORAGE-001]**：将 OpenIM 对象存储从内置 MinIO 迁移至 SeaweedFS S3 网关，实现统一存储层。
>
> 迁移步骤（未来）：
> 1. SeaweedFS filer 开启 S3 兼容网关（已在本项目 compose 中部署）
> 2. 修改 OpenIM `object.minio` 配置指向 SeaweedFS S3 endpoint
> 3. 数据迁移：MinIO bucket → SeaweedFS bucket
> 4. 验证 IM 媒体消息收发正常后，移除独立 MinIO 组件
>
> 收益：单一存储运维面、统一生命周期策略、降低组件数。

## Bot 触发策略

| 策略 | 配置字段 | 适用场景 |
|------|----------|----------|
| `mention` | DiOS 订阅默认 | 通用聊天 Bot，被 `@` 才回复 |
| `listen_all` | Agent metadata `trigger_mode: listen_all` | 纪要 Bot、监控 Bot，监听全群消息 |

## 工程结构

```
but-you/
├── docs/                  # PRD、架构、PPT、手册
├── deploy/                # Docker Compose 编排
├── apps/im-bridge/        # IM App 层（OpenIM ↔ DiOS）
├── web/                   # 聊天前端（OpenIM SDK）
├── vendor/                # git submodule: DiOS, DiAgent
├── workspace/bots/        # Bot 配置示例与 Skills
└── demo/                  # 演示脚本
```

## 端口规划（默认）

| 服务 | 端口 | 说明 |
|------|------|------|
| web | 5173 | But-You 聊天 UI |
| im-bridge | 8100 | IM Webhook + 业务 API |
| DiOS backend | 8000 | Agent OS API |
| DiOS Console | 3000 | Agent 管理界面 |
| OpenIM API | 10002 | IM REST API |
| OpenIM WS | 10001 | IM WebSocket |
| SeaweedFS S3 | 8333 | S3 兼容网关 |
| SeaweedFS Filer UI | 8888 | 文件管理 |

## 操作系统类比（DiOS 体系）

| OS 概念 | But-You 对应 |
|---------|-------------|
| Shell / GUI | web（聊天）+ DiOS Console（管理） |
| 进程 | DiAgent 实例（每个 Bot） |
| 系统调用 | DiOS `/api/os/*` |
| 设备驱动 | im-bridge（IM 驱动） |
| 文件系统 | SeaweedFS S3 |
