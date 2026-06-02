"""OpenIM REST API 客户端"""

import httpx
from loguru import logger

from app.config import get_settings


class OpenIMClient:
    def __init__(self):
        s = get_settings()
        self.base_url = s.openim_api_url.rstrip("/")
        self.secret = s.openim_secret

    def _headers(self, operation_id: str = "butyou") -> dict:
        return {"operationID": operation_id, "token": self.secret}

    async def send_group_text(
        self,
        group_id: str,
        sender_user_id: str,
        text: str,
    ) -> dict:
        """以 Bot 身份向群发送文本消息（占位，M1 实现完整 API）"""
        url = f"{self.base_url}/msg/send_msg"
        payload = {
            "sendID": sender_user_id,
            "groupID": group_id,
            "contentType": 101,
            "content": {"content": text},
            "sessionType": 3,
        }
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(url, json=payload, headers=self._headers())
            resp.raise_for_status()
            data = resp.json()
            logger.info("OpenIM send_group_text: errCode={}", data.get("errCode"))
            return data
