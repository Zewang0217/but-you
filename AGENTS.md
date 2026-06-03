# ButYOU — Agent 指南

本仓库按**产品级、工程规范**交付，详见 `.cursor/rules/product-standards.mdc`（始终生效）。

## 快速索引

| 主题 | 位置 |
|------|------|
| 设计契约（布局/色/token/组件） | `docs/design-system.md` → `web/src/index.css` |
| 架构与边界 | `docs/architecture.md`、`docs/prd.md` |
| Web 前端约定 | `.cursor/rules/web-frontend.mdc` |
| 文档构建 | `.cursor/rules/docs-workflow.mdc` |
| 回归测试 | `tests/cases/`、`tests/scripts/smoke-api.sh`、`.cursor/skills/but-you-qa-regression/` |
| Docker/镜像加速 | 用户全局规则 + `~/.cursor/skills/docker-build-acceleration/` |

## 常用命令

```bash
cd web && npm run dev          # :5173
cd web && npm run build
./tests/scripts/smoke-api.sh
./scripts/dev-im-bridge.sh     # 本地 im-bridge :8100
```

## 与用户协作

1. **先方案后编码**（除非用户只要只读分析）
2. **中文回复**，验收标准写清楚
3. **稳定偏好**：见 `.cursor/rules/user-preferences.mdc`；新偏好先问是否写入规则

## 品牌与 Web

- 产品名：**ButYOU**（无连字符）
- 登录副文案为**广告语**，不写 OpenIM/POC 技术说明
- 登录外观/语言：`LoginAppearanceMenu`（右上角图标菜单）

## Cursor 规则一览

| 规则 | 范围 |
|------|------|
| `product-standards.mdc` | 全局 · 产品级交付 |
| `user-preferences.mdc` | 全局 · 用户稳定偏好 |
| `web-frontend.mdc` | `web/**` |
| `docs-workflow.mdc` | `docs/**`、文档脚本 |
