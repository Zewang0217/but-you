"""But-You IM Bridge — OpenIM ↔ DiOS 桥接服务"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from app.auth import sso as sso_auth
from app.config import get_settings
from app.services.storage import ensure_bucket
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

    return app


app = create_app()
