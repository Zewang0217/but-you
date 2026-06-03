# Vendor 依赖

DiOS 含嵌套子模块 **DiAgent**（`vendor/DiOS/DiAgent`）。

```bash
./scripts/sync-dios-src.sh
# 或
git submodule update --init --recursive
```

| 组件 | 分支 | 说明 |
|------|------|------|
| `vendor/DiOS` | `feat/event-subscription-governance-20260418` | 完整 OS：Chat App、Runtime Manager、`/api/os/*` |
| `vendor/DiOS/DiAgent` | `chore/llm-factory-adjustments` | service + task 镜像源码（含 LLM 流式修复，领先 master 2 提交） |

**部署**：不再使用 `ghcr.io/hqit/nana-os/*` 预构建镜像，在 `deploy/` 下源码构建：

```bash
cd deploy && docker compose --profile dios-build build && docker compose up -d
```
