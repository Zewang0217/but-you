/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_OPENIM_API_URL: string;
  readonly VITE_OPENIM_WS_URL: string;
  readonly VITE_OPENIM_CHAT_URL: string;
  readonly VITE_AUTH_API_URL: string;
  readonly VITE_APP_VERSION: string;
  readonly VITE_APP_BUILD: string;
  readonly VITE_OPENIM_SDK_VERSION: string;
  readonly VITE_OPENIM_SERVER_VERSION: string;
  readonly VITE_OPENIM_CHAT_VERSION: string;
  readonly VITE_IM_BRIDGE_VERSION: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
