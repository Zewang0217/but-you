"""Bot 触发策略判断"""

from enum import Enum


class TriggerMode(str, Enum):
    MENTION = "mention"
    LISTEN_ALL = "listen_all"


def should_trigger(
    trigger_mode: TriggerMode,
    content: str,
    bot_user_ids: list[str],
    at_user_ids: list[str] | None = None,
) -> bool:
    """判断消息是否应触发 Bot"""
    if trigger_mode == TriggerMode.LISTEN_ALL:
        return True
    if not at_user_ids:
        return False
    return any(uid in at_user_ids for uid in bot_user_ids)


def extract_at_user_ids(content: str, at_users: list[dict] | None = None) -> list[str]:
    """从 OpenIM 消息体提取 @ 用户 ID 列表"""
    if at_users:
        return [u.get("atUserID", "") for u in at_users if u.get("atUserID")]
    return []
