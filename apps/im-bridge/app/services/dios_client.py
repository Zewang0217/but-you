"""DiOS API 客户端"""

import httpx
from loguru import logger

from app.config import get_settings


class DiOSClient:
    def __init__(self):
        self.base_url = get_settings().dios_api_url.rstrip("/")

    async def list_agents(self) -> list[dict]:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(f"{self.base_url}/api/os/agents")
            resp.raise_for_status()
            return resp.json()

    async def dispatch_im_event(self, event: dict) -> None:
        """将 IM 消息事件推送到 DiOS 事件系统（M2 实现完整路由）"""
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.post(f"{self.base_url}/api/os/events", json=event)
            if resp.status_code >= 400:
                logger.warning("DiOS event dispatch failed: {}", resp.text)

    async def chat_completion(
        self,
        agent_id: str,
        messages: list[dict],
        session_id: str | None = None,
    ) -> str:
        """调用 DiOS Chat App 获取 Agent 回复"""
        payload = {"agent_id": agent_id, "messages": messages}
        if session_id:
            payload["session_id"] = session_id
        async with httpx.AsyncClient(timeout=120) as client:
            resp = await client.post(
                f"{self.base_url}/api/apps/chat/completions",
                json=payload,
            )
            resp.raise_for_status()
            # SSE 流式响应的 skeleton 占位：M2 实现流式解析
            return resp.text
