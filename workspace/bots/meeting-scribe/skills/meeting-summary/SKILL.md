---
name: meeting-summary
description: 根据群聊消息生成结构化会议纪要
---

# 会议纪要 Skill

## 输出格式

1. **会议主题**（若能推断）
2. **参与者**
3. **讨论要点**（ bullet 列表）
4. **结论与决策**
5. **待办事项**（负责人 + 事项）

## 原则

- 客观记录，不添加未讨论的内容
- 待办需有明确负责人（若群聊中已指定）
- 纪要文件保存至 SeaweedFS `minutes/{group_id}/{date}.md`
