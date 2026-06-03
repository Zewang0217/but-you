/** OpenIM 连接配置 — 构建时由 Vite env 注入，Docker 构建时传入 */
export const openimConfig = {
  apiAddr: import.meta.env.VITE_OPENIM_API_URL ?? "http://127.0.0.1:10002",
  wsAddr: import.meta.env.VITE_OPENIM_WS_URL ?? "ws://127.0.0.1:10001",
  chatAddr: import.meta.env.VITE_OPENIM_CHAT_URL ?? "http://127.0.0.1:10008",
};
