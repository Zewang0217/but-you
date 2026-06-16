"""OpenIM Webhook 处理"""

import asyncio

from fastapi import APIRouter, Request
from loguru import logger

from app.services.dios_client import DiOSClient
from app.services.openim_client import OpenIMClient
from app.services.trigger import (
    TriggerMode,
    extract_at_user_ids,
    parse_message_text,
    should_trigger,
)

router = APIRouter(prefix="/webhook", tags=["webhook"])

# Bot 绑定表（M2 从 DiOS/DB 加载；skeleton 硬编码示例）
BOT_REGISTRY: dict[str, dict] = {
    "bot": {
        "agent_id": "chat-assistant",
        "trigger_mode": TriggerMode.MENTION,
        "nickname": "助手",
    },
}


async def _reply_in_group(
    *,
    group_id: str,
    bot_uid: str,
    agent_id: str,
    nickname: str,
    user_text: str,
) -> None:
    oim = OpenIMClient()
    try:
        await oim.ensure_user(bot_uid, nickname)
    except Exception:
        logger.exception("ensure_user failed for {}", bot_uid)

    reply = ""
    try:
        dios = DiOSClient()
        reply = await dios.chat_completion(
            agent_id,
            [{"role": "user", "content": user_text}],
            session_id=f"group:{group_id}",
            group_id=group_id,
            bot_uid=bot_uid,
        )
        if not reply or not reply.strip():
            raise ValueError("empty DiOS reply")
    except Exception:
        logger.exception("DiOS chat_completion failed, using fallback")
        reply = f"收到：{user_text[:500]}"

    try:
        await oim.send_group_text(group_id, bot_uid, reply.strip()[:4000])
        logger.info("Bot {} replied in group {}", bot_uid, group_id)
    except Exception:
        logger.exception("send_group_text failed for group {}", group_id)


async def _openim_webhook_body(command: str, body: dict) -> dict:
    """处理 OpenIM 回调（支持 query 与 path 两种 URL）。"""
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

        user_text = parse_message_text(content)
        logger.info("Trigger bot {} for group {} text={!r}", bot_uid, group_id, user_text[:80])
        asyncio.create_task(
            _reply_in_group(
                group_id=group_id,
                bot_uid=bot_uid,
                agent_id=cfg["agent_id"],
                nickname=cfg.get("nickname", "助手"),
                user_text=user_text,
            ),
        )

        async def _dispatch_event() -> None:
            try:
                dios = DiOSClient()
                await dios.dispatch_im_event(
                    {
                        "source": "openim",
                        "type": "group_message",
                        "group_id": group_id,
                        "sender_id": send_id,
                        "content": content,
                        "bot_user_id": bot_uid,
                        "agent_id": cfg["agent_id"],
                    },
                )
            except Exception:
                logger.warning("DiOS event dispatch failed (non-fatal)")

        asyncio.create_task(_dispatch_event())

    return {"actionCode": 0, "errCode": 0, "errMsg": "ok"}


@router.post("/openim")
async def openim_callback_query(request: Request):
    """?callbackCommand= 形式（手工 curl / 部分部署）"""
    command = request.query_params.get("callbackCommand", "")
    body = await request.json()
    return await _openim_webhook_body(command, body)


@router.post("/openim/{command}")
async def openim_callback_path(command: str, request: Request):
    """OpenIM 默认：/webhook/openim/callbackAfterSendGroupMsgCommand"""
    body = await request.json()
    return await _openim_webhook_body(command, body)
