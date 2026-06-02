import { useState } from "react";
import { openimConfig } from "./config/openim";

export default function App() {
  const [status, setStatus] = useState<"idle" | "connecting" | "ready">("idle");

  const handleConnect = () => {
    setStatus("connecting");
    // M1: 集成 @openim/client-sdk login + 群聊 UI
    setTimeout(() => setStatus("ready"), 500);
  };

  return (
    <div className="app">
      <header className="header">
        <h1>But-You</h1>
        <span className="badge">POC</span>
      </header>

      <main className="main">
        <section className="panel">
          <h2>群聊</h2>
          <p className="hint">
            OpenIM SDK 集成占位 — M1 里程碑实现登录与消息收发
          </p>
          <dl className="config">
            <dt>API</dt>
            <dd>{openimConfig.apiAddr}</dd>
            <dt>WebSocket</dt>
            <dd>{openimConfig.wsAddr}</dd>
          </dl>
          <button onClick={handleConnect} disabled={status !== "idle"}>
            {status === "idle" && "连接 IM"}
            {status === "connecting" && "连接中…"}
            {status === "ready" && "已连接（占位）"}
          </button>
        </section>

        <aside className="sidebar">
          <h3>Bot 成员</h3>
          <ul>
            <li>@bot_assistant — 通用助手</li>
            <li>@bot_scribe — 会议纪要</li>
          </ul>
          <p className="hint">
            Agent 配置请访问{" "}
            <a href="http://localhost:3000" target="_blank" rel="noreferrer">
              DiOS Console
            </a>
          </p>
        </aside>
      </main>
    </div>
  );
}
