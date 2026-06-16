"""But-You IM Bridge — OpenIM ↔ DiOS 桥接服务"""

import base64
import os
import posixpath
import urllib.parse

from contextlib import asynccontextmanager

import anyio
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from loguru import logger

from app.auth import sso as sso_auth
from app.config import get_settings
from app.services.openim_client import OpenIMClient
from app.services.storage import ensure_bucket, get_s3_client, upload_bytes
from app.webhook import openim as openim_webhook


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    logger.info("Starting {} ...", settings.app_name)
    try:
        ensure_bucket()
        logger.info("SeaweedFS bucket ready")
    except Exception as e:
        logger.warning("SeaweedFS bucket init skipped: {}", e)
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        description="OpenIM Webhook 接收、Bot 触发路由、DiOS 事件分发",
        version="0.1.0",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(openim_webhook.router)
    app.include_router(sso_auth.router)

    @app.get("/health")
    async def health():
        return {"status": "ok", "service": "im-bridge"}

    @app.post("/upload")
    async def upload_file(request: Request):
        """文件上传：base64 → S3，可选发送文件消息到群聊。

        当 DiAgent upload_file tool 传入 group_id + sender_user_id 时，
        上传完成后自动通过 OpenIM 发送文件消息（contentType 105），
        群聊中会渲染为文件卡片。
        """
        body = await request.json()
        # basename 清洗：防止 file_name 含 ../ 或路径分隔符导致 key 异常
        file_name = os.path.basename(str(body.get("file_name", "untitled"))) or "untitled"
        file_content_b64 = body.get("file_content", "")
        content_type = body.get("content_type", "application/octet-stream")
        group_id = body.get("group_id", "")
        sender_user_id = body.get("sender_user_id", "")

        # base64 校验：无效输入返回 400 而非 500
        try:
            data = base64.b64decode(file_content_b64, validate=True)
        except Exception:
            from fastapi.responses import JSONResponse
            return JSONResponse({"detail": "invalid base64 content"}, status_code=400)
        file_size = len(data)

        import uuid
        key = f"{uuid.uuid4().hex[:8]}/{file_name}"

        # boto3 同步调用放线程池，避免阻塞事件循环
        await anyio.to_thread.run_sync(lambda: upload_bytes(key, data, content_type))

        settings = get_settings()
        encoded_key = urllib.parse.quote(key, safe="/")
        url = f"{settings.filer_public_base.rstrip('/')}/files/{encoded_key}"
        result = {"status": "ok", "url": url, "file_name": file_name, "file_size": file_size}

        # 如果传了群聊上下文，直接发送文件消息到群聊
        if group_id and sender_user_id:
            try:
                oim = OpenIMClient()
                await oim.send_group_file(
                    group_id=group_id,
                    sender_user_id=sender_user_id,
                    file_url=url,
                    file_name=file_name,
                    file_size=file_size,
                )
                result["status"] = "sent"
                logger.info("File sent to group {}: {}", group_id, file_name)
            except Exception:
                logger.exception("send_group_file failed for {}", file_name)
                result["status"] = "uploaded"

        return result

    @app.get("/files/{key:path}")
    async def download_file(key: str):
        """从 S3 读取文件并返回下载（代理 SeaweedFS S3 → HTTP）."""
        key = posixpath.normpath(key)
        if key.startswith("..") or key.startswith("/"):
            from fastapi.responses import JSONResponse
            return JSONResponse({"detail": "invalid key"}, status_code=400)

        s = get_settings()
        client = get_s3_client()
        try:
            # boto3 同步调用放线程池
            resp = await anyio.to_thread.run_sync(
                lambda: client.get_object(Bucket=s.s3_bucket, Key=key)
            )
        except Exception as e:
            logger.warning("S3 get_object failed: key={} err={}", key, e)
            from fastapi.responses import JSONResponse
            return JSONResponse({"detail": "file not found"}, status_code=404)

        content_type = resp.get("ContentType", "application/octet-stream")
        raw_name = key.split("/")[-1]
        encoded = urllib.parse.quote(raw_name, safe="")
        # RFC 5987 编码，支持中文等非 ASCII 字符；attachment 强制下载
        disp = f'attachment; filename*=UTF-8\'\'{encoded}'
        headers = {"Content-Disposition": disp}
        content_length = resp.get("ContentLength")
        if content_length is not None:
            headers["Content-Length"] = str(content_length)
        return StreamingResponse(
            resp["Body"].iter_chunks(chunk_size=64 * 1024),
            media_type=content_type,
            headers=headers,
        )

    return app


app = create_app()
