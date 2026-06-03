/** HTTP / IM 超时（与 WASM SDK 解耦，避免 openimChat 拉取 im/client） */
export const CHAT_FETCH_MS = 10_000;
export const CONNECT_TIMEOUT_MS = 8_000;
export const CONNECT_SAFETY_MS = CONNECT_TIMEOUT_MS + 4_000;
export const REFRESH_SESSIONS_MS = 10_000;
