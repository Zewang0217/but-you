"""OpenIM Webhook 处理"""

from fastapi import APIRouter, Request
from loguru import logger

from app.services.dios_client import DiOSClient
from app.services.trigger import TriggerMode, extract_at_user_ids, should_trigger

router = APIRouter(prefix="/webhook", tags=["webhook"])

# Bot 绑定表（M2 从 DiOS/DB 加载；skeleton 硬编码示例）
BOT_REGISTRY: dict[str, dict] = {
    "bot_assistant": {
        "agent_id": "chat-assistant",
        "trigger_mode": TriggerMode.MENTION,
    },
    "bot_scribe": {
        "agent_id": "meeting-scribe",
        "trigger_mode": TriggerMode.LISTEN_ALL,
    },
}


@router.post("/openim")
async def openim_callback(request: Request):
    """OpenIM Webhook 入口 — callbackCommand 由 query 传入"""
    command = request.query_params.get("callbackCommand", "")
    body = await request.json()
    logger.info("OpenIM webhook: command={}", command)

    if command != "callbackAfterSendGroupMsgCommand":
        return {"actionCode": 0, "errCode": 0, "errMsg": "ok"}

    group_id = body.get("groupID", "")
    send_id = body.get("sendID", "")
    content = body.get("content", "")
    at_users = body.get("atUserList") or body.get("atUsersInfo")

    for bot_uid, cfg in BOT_REGISTRY.items():
        if send_id == bot_uid:
            continue
        mode = cfg["trigger_mode"]
        at_ids = extract_at_user_ids(content, at_users)
        if not should_trigger(mode, content, [bot_uid], at_ids):
            continue

        logger.info("Trigger bot {} for group {}", bot_uid, group_id)
        dios = DiOSClient()
        await dios.dispatch_im_event({
            "source": "openim",
            "type": "group_message",
            "group_id": group_id,
            "sender_id": send_id,
            "content": content,
            "bot_user_id": bot_uid,
            "agent_id": cfg["agent_id"],
        })

    return {"actionCode": 0, "errCode": 0, "errMsg": "ok"}
