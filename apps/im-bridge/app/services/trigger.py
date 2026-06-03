"""Bot 触发策略判断"""

import json
from enum import Enum
from typing import Any


class TriggerMode(str, Enum):
    MENTION = "mention"
    LISTEN_ALL = "listen_all"


def parse_message_text(content: Any) -> str:
    """从 OpenIM webhook / 消息体解析纯文本"""
    if content is None:
        return ""
    if isinstance(content, dict):
        inner = content.get("content")
        if isinstance(inner, str):
            return inner
        return str(content)
    if isinstance(content, str):
        try:
            parsed = json.loads(content)
            if isinstance(parsed, dict) and isinstance(parsed.get("content"), str):
                return parsed["content"]
        except json.JSONDecodeError:
            pass
        return content
    return str(content)


def should_trigger(
    trigger_mode: TriggerMode,
    content: Any,
    bot_user_ids: list[str],
    at_user_ids: list[str] | None = None,
) -> bool:
    """判断消息是否应触发 Bot"""
    if trigger_mode == TriggerMode.LISTEN_ALL:
        return True
    ids = at_user_ids or []
    if any(uid in ids for uid in bot_user_ids):
        return True
    text = parse_message_text(content).lower()
    for uid in bot_user_ids:
        if f"@{uid.lower()}" in text:
            return True
    return False


def extract_at_user_ids(content: Any, at_users: list[Any] | None = None) -> list[str]:
    """从 OpenIM 消息体提取 @ 用户 ID 列表（支持 atUserList 字符串或 atUsersInfo 对象）"""
    if not at_users:
        return []
    ids: list[str] = []
    for u in at_users:
        if isinstance(u, str) and u:
            ids.append(u)
        elif isinstance(u, dict):
            uid = u.get("atUserID") or u.get("userID")
            if uid:
                ids.append(str(uid))
    return ids
