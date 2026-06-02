"""im-bridge 配置"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "But-You IM Bridge"
    debug: bool = False

    dios_api_url: str = "http://nanaos-backend:8000"
    openim_api_url: str = "http://openim-server:10002"
    openim_secret: str = "openIM123"

    s3_endpoint: str = "http://seaweedfs-filer:8333"
    s3_access_key: str = "butyou"
    s3_secret_key: str = "butyou-secret"
    s3_bucket: str = "butyou-files"
    s3_region: str = "us-east-1"

    model_config = {"env_file": ".env", "extra": "ignore"}


_settings: Settings | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
