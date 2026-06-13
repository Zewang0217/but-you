"""But-You IM Bridge — OpenIM ↔ DiOS 桥接服务"""

import base64

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from loguru import logger

from app.auth import sso as sso_auth
from app.config import get_settings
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
        """DiAgent 文件上传：base64 编码的文件 → SeaweedFS S3 → HTTP URL."""
        body = await request.json()
        file_name = body.get("file_name", "untitled")
        file_content_b64 = body.get("file_content", "")
        content_type = body.get("content_type", "application/octet-stream")

        data = base64.b64decode(file_content_b64)
        file_size = len(data)

        import uuid
        key = f"{uuid.uuid4().hex[:8]}/{file_name}"

        upload_bytes(key, data, content_type)

        settings = get_settings()
        url = f"{settings.filer_public_base.rstrip('/')}/files/{key}"
        return {"url": url, "file_name": file_name, "file_size": file_size}

    @app.get("/files/{key:path}")
    async def download_file(key: str):
        """从 S3 读取文件并返回下载（代理 SeaweedFS S3 → HTTP）."""
        s = get_settings()
        client = get_s3_client()
        try:
            resp = client.get_object(Bucket=s.s3_bucket, Key=key)
        except Exception as e:
            logger.warning("S3 get_object failed: key={} err={}", key, e)
            from fastapi.responses import JSONResponse
            return JSONResponse({"detail": "file not found"}, status_code=404)

        content_type = resp.get("ContentType", "application/octet-stream")
        return StreamingResponse(
            resp["Body"].iter_chunks(chunk_size=64 * 1024),
            media_type=content_type,
            headers={"Content-Disposition": f'inline; filename="{key.split("/")[-1]}"'},
        )

    return app


app = create_app()
