"""OpenIM REST API 客户端"""

import httpx
from loguru import logger

from app.config import get_settings


class OpenIMClient:
    def __init__(self):
        s = get_settings()
        self.base_url = s.openim_api_url.rstrip("/")
        self.secret = s.openim_secret
        self._admin_token: str | None = None

    def _headers(self, token: str | None = None, operation_id: str = "butyou") -> dict:
        return {
            "operationID": operation_id,
            "token": token or self.secret,
            "Content-Type": "application/json",
        }

    async def _post(self, path: str, payload: dict, token: str | None = None) -> dict:
        url = f"{self.base_url}{path}"
        async with httpx.AsyncClient(timeout=30) as client:
            resp = await client.post(url, json=payload, headers=self._headers(token))
            resp.raise_for_status()
            data = resp.json()
            if data.get("errCode", 0) != 0:
                raise RuntimeError(data.get("errMsg") or data.get("errDlt") or "OpenIM API error")
            return data.get("data") or {}

    async def get_admin_token(self) -> str:
        if self._admin_token:
            return self._admin_token
        data = await self._post(
            "/auth/get_admin_token",
            {"secret": self.secret, "userID": "imAdmin"},
        )
        self._admin_token = data["token"]
        return self._admin_token

    async def is_user_registered(self, user_id: str) -> bool:
        admin = await self.get_admin_token()
        data = await self._post(
            "/user/account_check",
            {"checkUserIDs": [user_id]},
            token=admin,
        )
        for item in data.get("results") or []:
            if item.get("userID") == user_id:
                return item.get("accountStatus") == 1
        return False

    async def register_user(self, user_id: str, nickname: str) -> None:
        admin = await self.get_admin_token()
        await self._post(
            "/user/user_register",
            {"users": [{"userID": user_id, "nickname": nickname or user_id}]},
            token=admin,
        )

    async def ensure_user(self, user_id: str, nickname: str) -> None:
        if not await self.is_user_registered(user_id):
            await self.register_user(user_id, nickname)
            logger.info("OpenIM user provisioned: {}", user_id)

    async def get_user_token(self, user_id: str, platform_id: int = 5) -> str:
        admin = await self.get_admin_token()
        data = await self._post(
            "/auth/get_user_token",
            {"userID": user_id, "platformID": platform_id},
            token=admin,
        )
        return data["token"]

    async def send_group_text(
        self,
        group_id: str,
        sender_user_id: str,
        text: str,
    ) -> dict:
        """以 Bot 身份向群发送文本（Admin API；需已入群）"""
        admin = await self.get_admin_token()
        payload = {
            "sendID": sender_user_id,
            "groupID": group_id,
            "senderPlatformID": 5,
            "contentType": 101,
            "content": {"content": text},
            "sessionType": 3,
        }
        try:
            return await self._post("/msg/send_msg", payload, token=admin)
        except RuntimeError as e:
            logger.error("send_group_text failed group={} bot={}: {}", group_id, sender_user_id, e)
            raise

    async def send_group_file(
        self,
        group_id: str,
        sender_user_id: str,
        file_url: str,
        file_name: str,
        file_size: int,
    ) -> dict:
        """以 Bot 身份向群发送文件消息（contentType: 105）。"""
        admin = await self.get_admin_token()
        ext = file_name.rsplit(".", 1)[-1].lower() if "." in file_name else ""
        payload = {
            "sendID": sender_user_id,
            "groupID": group_id,
            "senderPlatformID": 5,
            "contentType": 105,
            "content": {
                "sourceUrl": file_url,
                "fileName": file_name,
                "fileSize": file_size,
                "fileType": ext,
            },
            "sessionType": 3,
        }
        try:
            return await self._post("/msg/send_msg", payload, token=admin)
        except RuntimeError as e:
            logger.error(
                "send_group_file failed group={} bot={}: {}", group_id, sender_user_id, e
            )
            raise
