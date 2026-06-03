---
name: but-you-qa-regression
description: >-
  Runs But-You POC regression tests (API smoke + browser UI) using tests/cases
  and writes reports to tests/reports/. Use when the user asks to test, retest,
  QA, regression, 复测, 验收, or browser functional/visual checks for web/im-bridge.
---

# But-You 回归测试契约

本 Skill 定义**可重复**的测试流程；用例真源在 `tests/cases/`，报告输出到 `tests/reports/`。

## 何时执行

- 用户要求：测试 / 复测 / 回归 / 验收 / 提修改意见
- `web/`、`apps/im-bridge/`、`deploy/` 有改动且需验证 M1/M2
- 发布或演示前冒烟

## 前置检查（5 分钟）

1. 读 [tests/README.md](../../tests/README.md) 测试账号与目录说明
2. 运行 API 冒烟：

```bash
./tests/scripts/smoke-api.sh
```

3. 记录基础设施（见 [tests/cases/infra.md](../../tests/cases/infra.md)）：
   - `5173` Web、`10008` Chat、`10001/10002` OpenIM
   - `8100` im-bridge（M2 必测；未启则标记 `blocked`）

4. Web 开发服务：`curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:5173/`

## 浏览器 UI 回归

使用 `cursor-ide-browser`（**不要**用 CDP Input 点按，用 snapshot + click/fill）。

### 固定账号（dev）

| 字段 | 值 |
|------|-----|
| 手机 | `13900009998` |
| 密码 | `Test1234!` |

### 必跑用例（最小集）

按 [tests/cases/web-ui.md](../../tests/cases/web-ui.md) 顺序至少执行：

`TC-WEB-001` → `002` → `010` → `012` → `013` → `011` → `004`（刷新）→ `033`（可选）

M2 额外：`017`（需 im-bridge + DiAgent）、`006`（SSO）

### 记录规则

- 每个用例标记：`pass` | `fail` | `skip` | `blocked`
- `fail` 必须写：实际现象、截图或 snapshot 摘要、可能根因
- 与 PRD 差距引用 `docs/prd.md` §12 编号

## 报告输出（每次必做）

1. 复制模板：[report-template.md](report-template.md)
2. 写入 `tests/reports/YYYY-MM-DD-retest.md`（日期为执行日）
3. 在用户回复中给出**摘要表**（通过/失败/阻塞数）+ 链接路径，不粘贴全文

## 判定标准（契约）

| 里程碑 | 通过条件 |
|--------|----------|
| M1 | TC-WEB-001~013 无 fail；API-001/003 pass |
| M2 | 上 + TC-WEB-017 pass；TC-API-005 pass；Webhook 可达 |

## 已知阻塞（随报告更新）

- **im-bridge 未启** → TC-WEB-017、API-004/005 标 `blocked`（r2 已解除）
- **SSO 未配置**（`enabled:false`）→ TC-WEB-006 标 `skip`
- **OpenIM unhealthy** 但 API 可用 → INFRA-003 记 `warn`
- **Bot 无回复**（Webhook/DiAgent/群内无 `bot` 用户）→ TC-WEB-017 标 `fail`；@ 使用 `@bot`

## 禁止

- 不要把 `.env` 密钥写入报告或用例
- 不要修改 `tests/cases/` 用例 ID 格式（`TC-WEB-###`）
- 未执行浏览器时不要伪造 UI pass

## 相关文件

- 用例：[tests/cases/web-ui.md](../../tests/cases/web-ui.md)
- API：[tests/cases/api-smoke.md](../../tests/cases/api-smoke.md)
- M1 验收：[tests/reports/2026-06-03-m1-acceptance.md](../../tests/reports/2026-06-03-m1-acceptance.md)
- 最近全量：[tests/reports/2026-06-03-retest-r3.md](../../tests/reports/2026-06-03-retest-r3.md)
