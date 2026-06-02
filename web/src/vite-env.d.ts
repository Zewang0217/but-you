/// <reference types="vite/client" />

interface ImportMetaEnv {
  readonly VITE_OPENIM_API_URL: string;
  readonly VITE_OPENIM_WS_URL: string;
}

interface ImportMeta {
  readonly env: ImportMetaEnv;
}
