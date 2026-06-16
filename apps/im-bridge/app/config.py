"""im-bridge 配置"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "But-You IM Bridge"
    debug: bool = False

    dios_api_url: str = "http://nanaos-backend:8000"
    llm_base_url: str = "https://api.deepseek.com/v1"
    llm_api_key: str = ""
    llm_model: str = "deepseek-chat"
    openim_api_url: str = "http://openim-server:10002"
    openim_secret: str = "openIM123"

    s3_endpoint: str = "http://seaweedfs-filer:8333"
    s3_access_key: str = "butyou"
    s3_secret_key: str = "butyou-secret"
    s3_bucket: str = "butyou-files"
    s3_region: str = "us-east-1"
    filer_public_base: str = "http://127.0.0.1:8100"  # im-bridge 文件下载地址（/files/{key}）

    chat_timeout: int = 60      # 普通聊天超时（秒）
    file_chat_timeout: int = 300  # 文件生成等长耗时场景超时（秒）

    # OAuth2 SSO（未配置或 oauth2_enabled=false 时 Web 不展示 SSO 入口）
    oauth2_enabled: bool = False
    oauth2_provider_label: str = "企业 SSO"
    oauth2_client_id: str = ""
    oauth2_client_secret: str = ""
    oauth2_issuer: str = ""
    oauth2_authorization_endpoint: str = ""
    oauth2_token_endpoint: str = ""
    oauth2_userinfo_endpoint: str = ""
    oauth2_scopes: str = "openid profile email"
    oauth2_redirect_uri: str = "http://127.0.0.1:8100/auth/sso/callback"
    oauth2_web_redirect_uri: str = "http://127.0.0.1:5173"
    oauth2_public_base_url: str = "http://127.0.0.1:8100"
    oauth2_user_id_claim: str = "sub"
    oauth2_nickname_claim: str = "name"
    oauth2_user_id_prefix: str = "sso_"

    model_config = {"env_file": ".env", "extra": "ignore"}

    def oauth2_is_ready(self) -> bool:
        if not self.oauth2_enabled:
            return False
        if not self.oauth2_client_id or not self.oauth2_client_secret:
            return False
        if self.oauth2_authorization_endpoint and self.oauth2_token_endpoint:
            return True
        return bool(self.oauth2_issuer.strip())


_settings: Settings | None = None


def get_settings() -> Settings:
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings
