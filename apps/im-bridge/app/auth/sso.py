"""OAuth2 / OIDC SSO 登录"""

from __future__ import annotations

import re
import secrets
import time
from typing import Any
from urllib.parse import urlencode

import httpx
from fastapi import APIRouter, HTTPException
from fastapi.responses import RedirectResponse
from loguru import logger
from pydantic import BaseModel

from app.config import get_settings
from app.services.openim_client import OpenIMClient

router = APIRouter(prefix="/auth/sso", tags=["auth"])

# POC：内存会话，生产应使用 Redis
_sessions: dict[str, dict[str, Any]] = {}
_oauth_states: dict[str, float] = {}
_STATE_TTL = 600
_SESSION_TTL = 120


class SsoConfigResponse(BaseModel):
    enabled: bool
    providerLabel: str | None = None
    loginUrl: str | None = None


class SsoSessionResponse(BaseModel):
    userID: str
    imToken: str


def _purge_expired() -> None:
    now = time.time()
    for key, ts in list(_oauth_states.items()):
        if now - ts > _STATE_TTL:
            _oauth_states.pop(key, None)
    for key, item in list(_sessions.items()):
        if now - item.get("created_at", 0) > _SESSION_TTL:
            _sessions.pop(key, None)


def _sanitize_user_id(raw: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9_-]", "_", raw.strip())[:48]
    return cleaned or secrets.token_hex(8)


async def _resolve_endpoints() -> dict[str, str]:
    s = get_settings()
    auth = s.oauth2_authorization_endpoint.strip()
    token = s.oauth2_token_endpoint.strip()
    userinfo = s.oauth2_userinfo_endpoint.strip()
    if auth and token:
        return {"authorization_endpoint": auth, "token_endpoint": token, "userinfo_endpoint": userinfo}

    issuer = s.oauth2_issuer.strip().rstrip("/")
    if not issuer:
        raise HTTPException(status_code=503, detail="OAuth2 endpoints not configured")

    url = f"{issuer}/.well-known/openid-configuration"
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        doc = resp.json()
    return {
        "authorization_endpoint": doc["authorization_endpoint"],
        "token_endpoint": doc["token_endpoint"],
        "userinfo_endpoint": doc.get("userinfo_endpoint", ""),
    }


def _claim_value(claims: dict[str, Any], claim: str) -> str:
    if claim in claims and claims[claim]:
        return str(claims[claim])
    if "." in claim:
        cur: Any = claims
        for part in claim.split("."):
            if not isinstance(cur, dict) or part not in cur:
                return ""
            cur = cur[part]
        return str(cur) if cur else ""
    return ""


@router.get("/config", response_model=SsoConfigResponse)
async def sso_config() -> SsoConfigResponse:
    s = get_settings()
    if not s.oauth2_enabled or not s.oauth2_is_ready():
        return SsoConfigResponse(enabled=False)
    return SsoConfigResponse(
        enabled=True,
        providerLabel=s.oauth2_provider_label,
        loginUrl=f"{s.oauth2_public_base_url.rstrip('/')}/auth/sso/login",
    )


@router.get("/login")
async def sso_login() -> RedirectResponse:
    s = get_settings()
    if not s.oauth2_enabled or not s.oauth2_is_ready():
        raise HTTPException(status_code=404, detail="SSO not configured")

    endpoints = await _resolve_endpoints()
    state = secrets.token_urlsafe(24)
    _purge_expired()
    _oauth_states[state] = time.time()

    params = {
        "response_type": "code",
        "client_id": s.oauth2_client_id,
        "redirect_uri": s.oauth2_redirect_uri,
        "scope": s.oauth2_scopes,
        "state": state,
    }
    url = f"{endpoints['authorization_endpoint']}?{urlencode(params)}"
    return RedirectResponse(url=url, status_code=302)


@router.get("/callback")
async def sso_callback(code: str | None = None, state: str | None = None, error: str | None = None):
    s = get_settings()
    web = s.oauth2_web_redirect_uri.rstrip("/")

    if error:
        return RedirectResponse(f"{web}/?sso_error={error}", status_code=302)
    if not code or not state:
        raise HTTPException(status_code=400, detail="Missing code or state")

    _purge_expired()
    if state not in _oauth_states:
        return RedirectResponse(f"{web}/?sso_error=invalid_state", status_code=302)
    _oauth_states.pop(state, None)

    endpoints = await _resolve_endpoints()
    token_payload = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": s.oauth2_redirect_uri,
        "client_id": s.oauth2_client_id,
        "client_secret": s.oauth2_client_secret,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        token_resp = await client.post(
            endpoints["token_endpoint"],
            data=token_payload,
            headers={"Accept": "application/json"},
        )
        if token_resp.status_code >= 400:
            logger.error("OAuth token error: {}", token_resp.text)
            return RedirectResponse(f"{web}/?sso_error=token_exchange_failed", status_code=302)
        token_data = token_resp.json()

        access_token = token_data.get("access_token")
        if not access_token:
            return RedirectResponse(f"{web}/?sso_error=no_access_token", status_code=302)

        claims: dict[str, Any] = token_data.get("id_token_claims") or {}
        userinfo_url = endpoints.get("userinfo_endpoint") or ""
        if userinfo_url:
            ui_resp = await client.get(
                userinfo_url,
                headers={"Authorization": f"Bearer {access_token}"},
            )
            if ui_resp.status_code < 400:
                claims = {**claims, **ui_resp.json()}

    raw_user_id = _claim_value(claims, s.oauth2_user_id_claim) or _claim_value(claims, "sub")
    nickname = (
        _claim_value(claims, s.oauth2_nickname_claim)
        or _claim_value(claims, "preferred_username")
        or _claim_value(claims, "email")
        or raw_user_id
    )
    if not raw_user_id:
        return RedirectResponse(f"{web}/?sso_error=no_user_identity", status_code=302)

    openim_user_id = _sanitize_user_id(raw_user_id)
    if s.oauth2_user_id_prefix:
        openim_user_id = f"{s.oauth2_user_id_prefix}{openim_user_id}"

    try:
        oim = OpenIMClient()
        await oim.ensure_user(openim_user_id, nickname)
        im_token = await oim.get_user_token(openim_user_id)
    except Exception as e:
        logger.exception("SSO OpenIM provisioning failed")
        return RedirectResponse(f"{web}/?sso_error=openim_provision", status_code=302)

    session_id = secrets.token_urlsafe(24)
    _sessions[session_id] = {
        "userID": openim_user_id,
        "imToken": im_token,
        "created_at": time.time(),
    }
    return RedirectResponse(f"{web}/?sso_session={session_id}", status_code=302)


@router.get("/session/{session_id}", response_model=SsoSessionResponse)
async def consume_sso_session(session_id: str) -> SsoSessionResponse:
    _purge_expired()
    item = _sessions.pop(session_id, None)
    if not item:
        raise HTTPException(status_code=404, detail="Session expired or invalid")
    return SsoSessionResponse(userID=item["userID"], imToken=item["imToken"])
