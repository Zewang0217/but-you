# PRD 配图说明

PRD 正文见 [prd.md](../prd.md)（**唯一源文件**）；浏览器预览 `./scripts/preview-docs.sh` 打开 [prd/index.html](../prd/index.html)（build 自动生成）。

线框索引：[prd/wireframes/index.html](../prd/wireframes/index.html)

## 配图清单

| 编号 | 文件 | 说明 |
|------|------|------|
| 图 1-1 | `export/01-scenario.svg` | 典型使用场景 |
| 图 3-1 | `export/05-roles.svg` | 用户角色与使用界面 |
| 图 4-1 | `export/06-permissions-dual.svg` | IM / Agent 双轨权限 |
| 图 5-1 | `export/02-boundary.svg` | 产品边界 |
| 图 6-1 | `export/03-journey.svg` | 协作主循环与可选能力 |
| 图 7-1 | `export/04-bot-trigger.svg` | Bot 触发策略 |
| 图 7-2 | `export/07-bot-sequence.svg` | @ 触发 Bot 时序 |
| 图 7-3 | `export/08-bot-states.svg` | Bot 在群运行态 |
| 图 7-4 | `export/09-minutes-flow.svg` | 智能纪要泳道 |
| 图 7-5 | `export/10-storage-poc-target.svg` | 存储 POC 与目标态 |
| 图 8-1 | `export/14-deploy-topology.svg` | 私有化部署拓扑 |
| 图 11-1 | `export/11-ai-failure-tree.svg` | AI 失败分支 |
| 图 11-2 | `export/12-multi-bot.svg` | 多 Bot 仲裁 |
| 图 12-1 | `export/13-ui-states.svg` | 客户端 UI 状态汇总 |
| 图 12-2 | `export/15-clients-matrix.svg` | 客户端平台矩阵 |

## 线框清单

| 页面 | 文件 |
|------|------|
| 索引 | `../prd/wireframes/index.html` |
| 登录与会话 | `login-sessions.html` |
| 建群邀请 | `create-invite-group.html` |
| 群聊成功态 | `chat-with-bots.html` |
| 群聊状态变体 | `chat-states.html` |
| 拉 Bot 入群 | `invite-bot.html` |
| 本群文件 | `group-files.html` |

## 维护

```bash
./scripts/build-docs.sh
```

- 基础配图（01–04）：`scripts/generate-diagrams.py`
- 扩展配图（05–15）：`scripts/prd_diagrams_extended.py`（由 generate-diagrams 调用）
