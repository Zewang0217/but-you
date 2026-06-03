# But-You 设计规范（Design System）

> **版本**：0.3.0 · **状态**：POC 生效中  
> **实现源**：`web/src/index.css`（CSS 变量 + 组件类名）  
> **主题逻辑**：`web/src/lib/theme.ts`

本文档是 But-You 全端（Web POC → Electron / 移动端）在**配色、布局、组件样式**上的统一设计契约。新增页面或组件时必须遵循；若需偏离，须在本文件修订并同步 `index.css`。

---

## 1. 设计原则

| 原则 | 说明 |
|------|------|
| **布局参考微信，气质参考 ChatGPT** | 三栏架构；**中性灰阶为主**（#171717 / #212121 / #2f2f2f），**蓝色仅作点缀**（链接、选中、主按钮、己方气泡淡蓝、focus 环） |
| **语义化 Token 优先** | 禁止在业务组件中硬编码 `#2563eb` 等色值；一律使用 `--accent`、`--text` 等语义变量 |
| **默认深色** | 产品默认 `data-theme="dark"`；浅色与跟随系统为可选 |
| **密度适中** | 桌面 IM 场景：紧凑但不拥挤；列表行高、顶栏高度统一 |
| **状态可感知** | 连接、错误、选中、禁用须有明确视觉反馈（颜色 + 可选圆点/badge） |

---

## 2. 色彩系统

### 2.1 品牌与强调色

| 角色 | 深色模式 | 浅色模式 | 用途 |
|------|----------|----------|------|
| **Accent（强调）** | `#58a6ff` | `#2563eb` | 导航选中、链接、focus 环、设置项选中字色 |
| **Primary（操作）** | `#2563eb` | `#2563eb` | 主按钮、发送（白字） |
| **Accent subtle** | `rgba(88,166,255,.12)` | `rgba(37,99,235,.08)` | 输入框 focus 外发光 |
| **Danger** | `#dc2626` | `#fa5151` | 错误、退出、破坏性操作 |
| **Success（状态）** | `#22c55e` | `#22c55e` | 已连接圆点、成功 badge（固定色，非 token） |
| **Warning（状态）** | `#f59e0b` | `#f59e0b` | 连接中等中间态 |

### 2.2 表面与背景（深色 · 默认）

| Token | 值 | 用途 |
|-------|-----|------|
| `--nav-bg` | `#171717` | 最左侧导航轨（略深于列表） |
| `--list-bg` | `#212121` | 列表栏、设置侧栏 |
| `--chat-bg` | `#212121` | 聊天/详情主区域 |
| `--panel-head-bg` | `#212121` | 顶栏（52px） |
| `--search-bg` | `#2f2f2f` | 搜索框、图标按钮、输入条底 |
| `--login-card` / `--settings-card-bg` | `#2f2f2f` | 卡片表面 |
| `--bubble-other` | `#2f2f2f` | 他人消息气泡 |
| `--bubble-mine` | `#2d3a4f` | 己方消息气泡（灰蓝，非高饱和整块蓝） |
| `--list-active` | `#2a3340` | 选中行（带蓝灰倾向） |

### 2.3 表面与背景（浅色）

| Token | 值 | 用途 |
|-------|-----|------|
| `--nav-bg` | `#f7f7f8` | 导航轨 |
| `--list-bg` / `--chat-bg` | `#f7f7f8` / `#ffffff` | 列表与聊天区 |
| `--settings-card-bg` | `#ffffff` | 设置卡片 |
| `--bubble-mine` | `#dbeafe` | 己方气泡（淡蓝） |
| `--bubble-other` | `#ffffff` | 他人气泡 |
| `--list-active` | `#e8f0fe` | 选中行（淡蓝底） |

### 2.4 文本

| Token | 深色 | 浅色 |
|-------|------|------|
| `--text` | `#ececec` | `#0d0d0d` |
| `--text-muted` | `#9b9b9b` | `#6e6e6e` |
| `--login-text` | `#e2e8f0` | `#e2e8f0`（登录页保持深色卡片内浅字） |

### 2.5 边框与分割

| Token | 深色 | 浅色 |
|-------|------|------|
| `--list-border` | `#3d3d3d` | `#e3e3e3` |
| `--login-border` / `--settings-card-border` | `#424242` | `#e3e3e3` |
| `--bubble-other-border` | `#424242` | `#e3e3e3` |

### 2.6 交互态

| Token | 说明 |
|-------|------|
| `--list-hover` | 列表项 / 导航项 hover |
| `--list-active` | 列表项 / 设置项选中背景 |
| `--nav-hover` | 导航图标 hover（半透明白） |
| `--nav-active` | 导航图标选中色（= accent） |
| `--nav-muted` | 导航图标默认色 |

### 2.7 反馈色

| Token | 用途 |
|-------|------|
| `--error` | 表单/操作错误文案 |
| `--info-bg` / `--info-text` | 顶部 info banner |
| `--btn-link` | 文字链接按钮 |

### 2.8 色彩使用禁令

- **禁止**微信绿 `#07c160` 作主色；**禁止**整屏高饱和蓝底  
- **允许**`#2563eb` / `#58a6ff` 用于按钮、链接、选中、focus、己方气泡**淡蓝**  
- **禁止**在组件内写死色值；应使用 semantic token（含 `--accent-subtle`）  
- 新增 token 必须同时定义 `html[data-theme="dark"]` 与 `html[data-theme="light"]` 两套值

---

## 3. 字体与排版

### 3.1 字体栈

```css
font-family: system-ui, -apple-system, sans-serif;
```

等宽（用户 ID、版本号）：

```css
font-family: ui-monospace, monospace;
```

### 3.2 字号阶梯

| 级别 | 大小 | 字重 | 典型场景 |
|------|------|------|----------|
| Display | `1.25rem` | 600 | 聊天空态品牌字（ButYOU） |
| Title | `1.25rem` | 600 | 登录卡片标题 |
| Headline | `1rem` | 600 | 顶栏标题、设置卡片标题 |
| Body | `0.9rem` | 400 | 列表项、表单、消息 |
| Body SM | `0.85rem` | 400 | 搜索框、次要按钮 |
| Caption | `0.75rem` | 400 | 副标题、链接、时间 |
| Micro | `0.7rem` | 400 | 群 ID、badge 文字 |

### 3.3 行高

全局 `line-height: 1.5`；顶栏、单行控件内垂直居中靠 flex + 固定高度。

### 3.4 标题规范

- **页面/卡片标题**：正常大小写，**不用** `text-transform: uppercase`  
- **废弃**：旧版 `.settings-section h2` 式全大写小节标题；新页面勿用

---

## 4. 间距与圆角

### 4.1 间距尺度（4px 基准）

| Token | 值 | 用途 |
|-------|-----|------|
| xs | `4px` | 紧凑 gap |
| sm | `8px` | 导航 gap、列表 head gap |
| md | `12px` | 列表/邀请区内边距 |
| lg | `16px` | 聊天 body、顶栏水平 padding |
| xl | `24px` | 设置详情区 padding |
| 2xl | `32px` | 设置详情区上下 padding |

### 4.2 圆角（CSS 变量）

| Token | 值 |
|-------|-----|
| `--radius-sm` | `6px` |
| `--radius-md` | `10px` |
| `--radius-lg` | `12px` |
| `--radius-xl` | `16px` |
| `--radius-full` | `999px` |

| 元素 | 圆角 |
|------|------|
| 按钮、输入框 | `--radius-sm` |
| 导航按钮、会话项、头像 | `--radius-md` |
| 卡片、消息气泡、底部输入条 | `--radius-lg` |
| 登录卡、设置卡 | `--radius-xl` |
| Badge | `--radius-full` |

---

## 5. 布局架构

### 5.1 桌面主壳（`.shell`）

```
┌──────┬────────────┬─────────────────────────────┐
│ Nav  │ List/Settings│ Detail (Chat / Settings)   │
│ 56px │   280px    │         flex: 1             │
└──────┴────────────┴─────────────────────────────┘
```

| 区域 | 宽度 | 类名 | 说明 |
|------|------|------|------|
| 导航轨 | **56px** 固定 | `.nav-rail` | 仅「聊天」「设置」+ 顶部头像 |
| 列表栏 | **280px** 固定 | `.list-panel` / `.settings-nav` | 会话列表或设置分类 |
| 详情区 | **flex: 1** | `.chat-panel` / `.settings-detail` | 聊天或设置内容 |

- 全屏高度：`height: 100vh`，`overflow: hidden`；可滚动区域在内部（`.chat-body`、`.settings-detail`）  
- 顶栏统一高度：**52px**（`.panel-head`、`.chat-head`、`.settings-nav-head`）

### 5.2 设置页（双栏 + 居中卡片）

- 左栏 280px 分类导航（`.settings-nav-item`，选中：左 `3px` accent 边 + `--list-active` 底）  
- 右栏内容 `max-width: 560px` 水平居中（`.settings-detail-inner`）  
- 内容块使用 `.settings-card` 包裹

### 5.3 登录页

- 全屏居中，卡片 `max-width: 420px`（`.login-card`）  
- 登录区背景 `--login-bg`；卡片 `--login-card`

### 5.4 响应式（POC 阶段）

- 当前以 **桌面 ≥1024px** 为主；窄屏适配后续迭代  
- 新增断点时须保持：导航轨 ≤56px、列表栏可折叠为抽屉，**不可**打乱 token 命名

---

## 6. 组件契约

### 6.1 导航轨 `.nav-rail`

- 背景 `--nav-bg`，**右侧** `1px solid var(--list-border)` 与列表栏分界  
- 图标按钮 40×40，圆角 `--radius-md`  
- 默认 `--nav-muted`，选中 `--nav-active` + 背景 `--accent-subtle`，hover `--nav-hover`  
- 头像 36×36，背景 `--accent-avatar`，白字  
- `aria-label` 使用 `nav.railAria`（非设置分类）

### 6.2 列表项（会话）

- 列表顶栏 `.list-head`：**52px** 高，下边框，`--panel-head-bg`  
- 行内 padding 约 12px；hover `--list-hover`，选中 `--list-active`  
- 主文本 `--text`，次要 `--text-muted`  
- 未读角标（待实现）：小号圆角 badge，背景 `--accent` 或 `--btn-danger`

### 6.3 顶栏 `.panel-head` / `.chat-head`

- 高 52px，下边框 `--list-border`，背景 `--panel-head-bg`  
- 标题 1rem / 600；副标题 0.75rem / `--text-muted`

### 6.4 输入框 `.search-input` / `.field input`

- 边框 `--list-border`，圆角 6px  
- 背景 `--search-bg`（列表）或深色表单底（登录）  
- placeholder `--text-muted`

### 6.5 按钮

| 类名 | 样式 |
|------|------|
| 默认 `button` / `.btn-primary` | 实心 `--btn-primary`，白字，圆角 6px |
| `.btn-secondary` | `--btn-secondary` 底 |
| `.btn-ghost` | 透明 + `--list-border` 描边 |
| `.btn-link` | 透明 + `--btn-link` 字色 |
| `.btn-send` |  idle `--btn-send-idle`；可用 `--btn-send` |
| `.btn-danger` | 实心危险色 |
| `.btn-danger-outline` | 透明 + 危险描边；用于设置页退出登录 |
| `button:disabled` | `opacity: 0.6`，不可点击 |

主按钮在登录/表单场景可用 `width: 100%`（`.btn-primary`）。

### 6.6 主题分段 `.theme-segment`

- 横向三等分，容器圆角 8px，边框 `--settings-card-border`  
- 未选中：透明底 + `--text-muted`  
- 选中：背景 `--accent`，白字

### 6.7 消息气泡

| 角色 | 背景 | 边框 |
|------|------|------|
| 他人 | `--bubble-other` | `--bubble-other-border` |
| 己方 | `--bubble-mine` | `--bubble-mine-border` |

- 圆角 `--radius-lg`；己方气泡比他人**略浅灰**，保持 monochrome 层次

### 6.8 状态 Badge

**连接状态** `.conn-badge`：

| 状态 | 类 | 圆点色 |
|------|-----|--------|
| 已连接 | `.ok` | `#22c55e` |
| 连接中 | `.warn` | `#f59e0b` |
| 失败 | `.err` | `--btn-danger` |
| 未连接 | （默认） | `--text-muted` |

**Info banner** `.info-banner`：`--info-bg` + `--info-text`，圆角 6px。

### 6.9 设置列表 `.settings-list`

- 行：flex space-between，下边框 `--list-border`  
- `dt`：`--text-muted`；`dd`：右对齐，`--text`

### 6.10 错误与提示

- `.error`：`--error`，0.85rem，表单下方  
- `.hint` / `.empty-hint`：`--text-muted`，0.875rem

---

## 7. 主题机制

### 7.1 DOM 约定

```html
<html data-theme="dark|light" data-theme-pref="dark|light|auto">
```

- `data-theme`：当前**生效**主题（解析 `auto` 后）  
- `data-theme-pref`：用户**选择**（含 auto）

### 7.2 存储

- `localStorage` 键：`butyou_theme`  
- 取值：`dark` | `light` | `auto`  
- 默认：`dark`

### 7.3 初始化

应用入口调用 `initTheme()`（见 `main.tsx`）；切换时调用 `setThemePreference()`。

### 7.4 新组件接入 checklist

1. 所有颜色使用 CSS 变量  
2. 在 dark / light 两套块中补充缺失 token  
3. 用 `[data-theme="light"]` 或变量覆盖验证浅色效果  
4. 设置页可预览三种偏好

---

## 8. 图标与动效

### 8.1 图标

- 导航 SVG：**22×22**，`viewBox="0 0 24 24"`，**统一线型**（`stroke="currentColor"`，`stroke-width: 1.75`，`fill="none"`），随 `--nav-muted` / `--nav-active` 变色  
- 列表顶栏操作（如创建群）：**18×18** 线型 SVG，容器 `.icon-btn` 36×36，`inline-flex` 居中  
- 不使用 emoji 作为功能性图标

### 8.2 动效

- 默认**少动画**；允许 `transition: background 0.15s, color 0.15s` 于按钮/分段控件  
- 避免大面积位移、弹跳；IM 场景以稳定为先

---

## 9. 无障碍（最低要求）

- 图标按钮须 `title` 或 `aria-label`  
- 主题分段使用 `role="radiogroup"` + `role="radio"` + `aria-checked`  
- 正文与背景对比度：深色模式下 `--text` on `--list-bg` 须 ≥ WCAG AA（4.5:1）  
- 不可仅依赖颜色传达状态；连接态需文字 + 圆点

---

## 10. 跨端扩展约定

| 端 | 布局 | Token |
|----|------|-------|
| **Web POC** | 本节全套 | `index.css` 为源 |
| **Electron** | 复用 Web 壳；窗口最小宽建议 960px | 同 Web |
| **移动端** | 单栏 + 底部 Tab；列表与详情分屏切换 | **同名** semantic token，单位可改 rem |
| **PRD 线框** | `docs/prd/wireframes/wireframe.css` 仅作结构示意；**以色值为准时以本文 + index.css** |

新增平台时：复制 token 表为 JSON / Theme 对象，**禁止**另起一套命名（如 `primaryColor` 应对应 `--btn-primary`）。

---

## 11. 变更流程

1. 设计需求 → 先更新 **本文档** 对应章节  
2. 同步 `web/src/index.css` 变量与组件类  
3. 在设置 → 关于页核对版本展示（可选）  
4. PR 说明中标注「Design System 变更」并附前后截图

---

## 12. 快速参考：CSS 变量清单

<details>
<summary>深色模式完整变量（点击展开）</summary>

```
--nav-bg --nav-active --nav-muted --nav-hover
--list-bg --list-border --list-active --list-hover
--chat-bg --text --text-muted
--bubble-other --bubble-other-border --bubble-mine --bubble-mine-border
--input-bg --search-bg --panel-head-bg
--accent --accent-avatar
--btn-primary --btn-secondary --btn-send-idle --btn-send --btn-danger --btn-link
--error --info-bg --info-text
--login-bg --login-text --login-card --login-border
--invite-bg --create-bar-bg --msg-avatar-bg
--settings-card-bg --settings-card-border
--btn-primary-fg --btn-secondary-fg --btn-send-fg
--accent-subtle
--radius-sm --radius-md --radius-lg --radius-xl --radius-full
```

</details>

**实现文件**：

- 样式：`web/src/index.css`  
- 主题：`web/src/lib/theme.ts`  
- 布局入口：`web/src/App.tsx`

---

*But-You Design System v0.3.0 — ChatGPT 式灰阶 + 蓝点缀，与 POC 代码同步维护*
