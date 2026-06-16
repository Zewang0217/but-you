"""DiOS API 客户端 — 配置与 Chat 走完整 DiOS（/api/os + /api/apps/chat）。"""

from __future__ import annotations

import json

import httpx
from loguru import logger

from app.config import get_settings


class DiOSClient:
    def __init__(self):
        s = get_settings()
        self.base_url = s.dios_api_url.rstrip("/")
        self._llm_base = s.llm_base_url.rstrip("/")
        self._llm_key = s.llm_api_key
        self._llm_model = s.llm_model

    async def list_agents(self) -> list[dict]:
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(f"{self.base_url}/api/os/agents")
            resp.raise_for_status()
            return resp.json()

    async def resolve_agent(self, agent_ref: str) -> dict:
        agents = await self.list_agents()
        for a in agents:
            if a.get("id") == agent_ref or a.get("name") == agent_ref:
                return a
        raise ValueError(f"DiOS agent not found: {agent_ref}")

    async def _resolve_model(self, model_name: str) -> dict | None:
        if not model_name:
            return None
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.get(f"{self.base_url}/api/os/models")
            resp.raise_for_status()
            for m in resp.json():
                if m.get("name") == model_name:
                    return m
        return None

    async def dispatch_im_event(self, event: dict) -> None:
        payload = {
            "event_type": event.get("type", "im.group_message"),
            "source": event.get("source", "openim/bridge"),
            "subject": event.get("group_id", ""),
            "data": event,
        }
        async with httpx.AsyncClient(timeout=15) as client:
            resp = await client.post(f"{self.base_url}/api/os/events/manual", json=payload)
            if resp.status_code >= 400:
                logger.warning("DiOS event dispatch failed: {}", resp.text)

    async def _openai_chat_fallback(
        self,
        *,
        system_prompt: str,
        messages: list[dict],
        model_name: str,
    ) -> str:
        model_row = await self._resolve_model(model_name)
        base_url = (model_row or {}).get("base_url") or self._llm_base
        api_key = (model_row or {}).get("api_key") or self._llm_key
        model = (model_row or {}).get("model") or model_name or self._llm_model
        if not api_key or api_key.startswith("sk-your"):
            raise ValueError("LLM API key not configured")
        chat_messages: list[dict] = []
        if system_prompt.strip():
            chat_messages.append({"role": "system", "content": system_prompt.strip()})
        chat_messages.extend(messages)
        async with httpx.AsyncClient(timeout=25) as client:
            resp = await client.post(
                f"{base_url.rstrip('/')}/chat/completions",
                headers={"Authorization": f"Bearer {api_key}"},
                json={"model": model, "messages": chat_messages, "temperature": 0.7},
            )
            resp.raise_for_status()
            data = resp.json()
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        if not isinstance(content, str) or not content.strip():
            raise ValueError("empty LLM content")
        return content.strip()

    async def chat_completion(
        self,
        agent_id: str,
        messages: list[dict],
        session_id: str | None = None,
        group_id: str = "",
        bot_uid: str = "",
    ) -> str:
        """经 DiOS Chat App 调 service Agent（Runtime Manager → DiAgent）。"""
        agent = await self.resolve_agent(agent_id)
        aid = agent["id"]
        payload: dict = {
            "agent_id": aid,
            "messages": messages,
            "stream": False,
        }
        if session_id:
            payload["session_id"] = session_id
        if group_id or bot_uid:
            payload["custom_fields"] = {
                **(payload.get("custom_fields") or {}),
                "group_id": group_id or "",
                "bot_uid": bot_uid or "",
            }

        try:
            content = await self._stream_chat(payload, agent)
            if content and content.strip():
                return content.strip()
            raise ValueError("empty DiOS chat reply")
        except Exception:
            logger.exception("DiOS chat/completions failed, trying LLM fallback")
            return await self._openai_chat_fallback(
                system_prompt=agent.get("system_prompt") or "",
                messages=messages,
                model_name=(agent.get("model") or "").strip() or self._llm_model,
            )

    async def _stream_chat(self, payload: dict, agent: dict) -> str:
        """流式调用 DiOS Chat API，收集 content 后返回完整文本。"""
        payload = {**payload, "stream": True}
        s = get_settings()
        timeout = s.file_chat_timeout if payload.get("custom_fields", {}).get("group_id") else s.chat_timeout
        async with httpx.AsyncClient(timeout=timeout) as client:
            async with client.stream(
                "POST", f"{self.base_url}/api/apps/chat/completions", json=payload
            ) as resp:
                if resp.status_code == 404:
                    raise ValueError("chat API not available")
                resp.raise_for_status()
                collected: list[str] = []
                async for line in resp.aiter_lines():
                    # 兼容 "data: " 和 "data:" 两种格式
                    if not line.startswith("data:"):
                        continue
                    payload_str = line[5:].lstrip()
                    if payload_str == "[DONE]":
                        break
                    try:
                        chunk = json.loads(payload_str)
                        delta = chunk.get("choices", [{}])[0].get("delta", {})
                        if delta and delta.get("content"):
                            collected.append(delta["content"])
                    except Exception:
                        logger.warning("failed to parse SSE chunk: {}", line[:100])
                return "".join(collected)
