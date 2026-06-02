"""Extended PRD diagrams (05–15). Called from generate-diagrams.py."""

from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "diagrams" / "export"


def ent(text: str) -> str:
    return "".join(f"&#{ord(c)};" if ord(c) > 127 else c for c in text)


def wrap(filename: str, viewbox: str, body: str) -> None:
    content = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" fill="none">\n'
        f"{body}\n</svg>\n"
    )
    path = OUT / filename
    path.write_text(content, encoding="utf-8")
    print(f"written {path} ({len(content)} bytes)")


def roles() -> None:
    t = ent
    body = f"""
  <rect width="920" height="420" fill="#FAFBFC"/>
  <text x="460" y="36" text-anchor="middle" font-family="system-ui,sans-serif" font-size="20" font-weight="700" fill="#0F172A">{t("图 3-1 用户角色与使用界面")}</text>
  <defs><marker id="a" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto"><path d="M0,0 L5,3 L0,6 Z" fill="#94A3B8"/></marker></defs>
  <rect x="48" y="70" width="824" height="100" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>
  <text x="68" y="98" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#1D4ED8">But-You {t("聊天客户端")}</text>
  <rect x="68" y="112" width="180" height="48" rx="8" fill="#FFF" stroke="#CBD5E1"/>
  <text x="158" y="132" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#334155">{t("普通成员")}</text>
  <text x="158" y="150" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">US-01 / 04 / 07–09</text>
  <rect x="268" y="112" width="180" height="48" rx="8" fill="#FFF" stroke="#CBD5E1"/>
  <text x="358" y="132" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#334155">{t("群管理员")}</text>
  <text x="358" y="150" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">US-02 / 03</text>
  <rect x="468" y="112" width="180" height="48" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="558" y="132" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#92400E">{t("系统管理员")}</text>
  <text x="558" y="150" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">US-11</text>
  <rect x="48" y="200" width="400" height="100" rx="12" fill="#F5F3FF" stroke="#8B5CF6" stroke-width="1.5"/>
  <text x="68" y="228" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#6D28D9">DiOS Console</text>
  <rect x="68" y="242" width="360" height="48" rx="8" fill="#FFF" stroke="#C4B5FD"/>
  <text x="248" y="262" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#5B21B6">{t("Agent 管理员")}</text>
  <text x="248" y="280" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">US-05 / 06</text>
  <rect x="472" y="200" width="400" height="100" rx="12" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="492" y="228" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#475569">{t("无独立 UI")}</text>
  <rect x="492" y="242" width="360" height="48" rx="8" fill="#FFF" stroke="#CBD5E1"/>
  <text x="672" y="262" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#334155">Bot</text>
  <text x="672" y="280" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">im-bridge {t("代理发消息")}</text>
  <path d="M248 160 L248 198" stroke="#94A3B8" stroke-width="1.5" marker-end="url(#a)"/>
  <path d="M672 160 L672 198" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#a)"/>
  <text x="460" y="380" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">{t("职责分离：聊天与 Agent 治理分属不同界面")}</text>"""
    wrap("05-roles.svg", "0 0 920 420", body)


def permissions_dual() -> None:
    t = ent
    body = f"""
  <rect width="920" height="440" fill="#FAFBFC"/>
  <text x="460" y="34" text-anchor="middle" font-family="system-ui,sans-serif" font-size="20" font-weight="700" fill="#0F172A">{t("图 4-1 IM 权限与 Agent 治理权限（双轨）")}</text>
  <rect x="40" y="60" width="400" height="340" rx="14" fill="#FFF" stroke="#38BDF8" stroke-width="2"/>
  <text x="240" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" font-weight="700" fill="#0369A1">OpenIM {t("群组模型")}</text>
  <text x="60" y="120" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">{t("谁能在群里说话、邀人、传文件")}</text>
  <rect x="60" y="140" width="360" height="40" rx="6" fill="#F0F9FF"/><text x="76" y="165" font-family="system-ui,sans-serif" font-size="11" fill="#334155">{t("发送群消息 · 普通成员 / 管理员 / Bot")}</text>
  <rect x="60" y="190" width="360" height="40" rx="6" fill="#F0F9FF"/><text x="76" y="215" font-family="system-ui,sans-serif" font-size="11" fill="#334155">{t("邀请人类成员 · 仅群管理员")}</text>
  <rect x="60" y="240" width="360" height="40" rx="6" fill="#F0F9FF"/><text x="76" y="265" font-family="system-ui,sans-serif" font-size="11" fill="#334155">{t("邀请 Bot 入群 · 仅群管理员")}</text>
  <rect x="60" y="290" width="360" height="40" rx="6" fill="#F8FAFC"/><text x="76" y="315" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">Bot {t("接收消息 · 由触发策略决定")}</text>
  <rect x="480" y="60" width="400" height="340" rx="14" fill="#FFF" stroke="#8B5CF6" stroke-width="2"/>
  <text x="680" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" font-weight="700" fill="#6D28D9">DiOS {t("Agent 治理")}</text>
  <text x="500" y="120" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">{t("谁能配置 Bot、LLM、Skills、触发规则")}</text>
  <rect x="500" y="140" width="360" height="40" rx="6" fill="#F5F3FF"/><text x="516" y="165" font-family="system-ui,sans-serif" font-size="11" fill="#334155">{t("创建/编辑 Agent · Agent 管理员")}</text>
  <rect x="500" y="190" width="360" height="40" rx="6" fill="#F5F3FF"/><text x="516" y="215" font-family="system-ui,sans-serif" font-size="11" fill="#334155">LLM / MCP / Skills {t("配置")}</text>
  <rect x="500" y="240" width="360" height="40" rx="6" fill="#F5F3FF"/><text x="516" y="265" font-family="system-ui,sans-serif" font-size="11" fill="#334155">mention / listen_all {t("策略")}</text>
  <rect x="500" y="290" width="360" height="40" rx="6" fill="#F8FAFC"/><text x="516" y="315" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">{t("群内触发 Bot · 普通成员 @")}</text>
  <rect x="200" y="360" width="520" height="56" rx="10" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="460" y="384" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#92400E">Bot {t("有效权限")} = IM {t("在群发言")} + {t("可见消息范围")} + Skills/MCP</text>
  <text x="460" y="404" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#78350F">{t("两轨独立配置，在群内汇合")}</text>"""
    wrap("06-permissions-dual.svg", "0 0 920 440", body)


def bot_sequence() -> None:
    t = ent
    body = f"""
  <rect width="960" height="520" fill="#FAFBFC"/>
  <text x="480" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 7-2 @ 触发 Bot 回复时序（US-04 / FR-202）")}</text>
  <defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#64748B"/></marker></defs>
  <text x="80" y="68" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#334155">{t("成员")}</text>
  <text x="200" y="68" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#334155">web</text>
  <text x="340" y="68" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#0369A1">OpenIM</text>
  <text x="500" y="68" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#1D4ED8">im-bridge</text>
  <text x="660" y="68" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#6D28D9">DiOS</text>
  <text x="820" y="68" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#5B21B6">DiAgent</text>
  <line x1="80" y1="80" x2="80" y2="480" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="200" y1="80" x2="200" y2="480" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="340" y1="80" x2="340" y2="480" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="500" y1="80" x2="500" y2="480" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="660" y1="80" x2="660" y2="480" stroke="#E2E8F0" stroke-width="1.5"/>
  <line x1="820" y1="80" x2="820" y2="480" stroke="#E2E8F0" stroke-width="1.5"/>
  <path d="M80 110 L200 110" stroke="#64748B" stroke-width="1.5" marker-end="url(#ar)"/><text x="140" y="104" text-anchor="middle" font-size="10" fill="#64748B">@Bot</text>
  <path d="M200 130 L340 130" stroke="#64748B" stroke-width="1.5" marker-end="url(#ar)"/><text x="270" y="124" text-anchor="middle" font-size="10" fill="#64748B">{t("群消息")}</text>
  <path d="M340 160 L500 160" stroke="#64748B" stroke-width="1.5" marker-end="url(#ar)"/><text x="420" y="154" text-anchor="middle" font-size="10" fill="#64748B">Webhook</text>
  <path d="M500 190 L660 190" stroke="#64748B" stroke-width="1.5" marker-end="url(#ar)"/><text x="580" y="184" text-anchor="middle" font-size="10" fill="#64748B">Event</text>
  <path d="M660 220 L820 220" stroke="#64748B" stroke-width="1.5" marker-end="url(#ar)"/><text x="740" y="214" text-anchor="middle" font-size="10" fill="#64748B">{t("推理")}</text>
  <text x="480" y="250" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#94A3B8">{t("组装上下文 ≤50 条 / 24h")}</text>
  <path d="M820 280 L660 280" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#ar)"/><text x="740" y="274" text-anchor="middle" font-size="10" fill="#6D28D9">{t("流式 chunk")}</text>
  <path d="M660 310 L500 310" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#ar)"/>
  <path d="M500 340 L340 340" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#ar)"/><text x="420" y="334" text-anchor="middle" font-size="10" fill="#64748B">REST</text>
  <path d="M340 370 L200 370" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#ar)"/><text x="270" y="364" text-anchor="middle" font-size="10" fill="#64748B">WS</text>
  <path d="M200 400 L80 400" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#ar)"/><text x="140" y="394" text-anchor="middle" font-size="10" fill="#64748B">{t("展示回复")}</text>
  <rect x="120" y="420" width="720" height="48" rx="8" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="480" y="442" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#991B1B">{t("超时 >30s：终止推理，群内提示「助手暂时无响应」")}</text>
  <text x="480" y="458" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">Webhook {t("异步，不阻塞人类发消息")}</text>"""
    wrap("07-bot-sequence.svg", "0 0 960 520", body)


def bot_states() -> None:
    t = ent
    body = f"""
  <rect width="720" height="360" fill="#FAFBFC"/>
  <text x="360" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 7-3 Bot 在群内的产品可见状态（FR-2xx）")}</text>
  <defs><marker id="m" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#64748B"/></marker></defs>
  <rect x="280" y="60" width="160" height="56" rx="28" fill="#DCFCE7" stroke="#22C55E" stroke-width="2"/>
  <text x="360" y="94" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" font-weight="600" fill="#166534">{t("就绪")}</text>
  <path d="M360 116 L360 150" stroke="#64748B" marker-end="url(#m)"/>
  <text x="400" y="140" font-size="10" fill="#64748B">@ {t("触发")}</text>
  <rect x="280" y="150" width="160" height="56" rx="28" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
  <text x="360" y="178" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#1D4ED8">{t("思考中")}</text>
  <text x="360" y="196" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">{t("正在输入…")}</text>
  <path d="M440 178 L520 178" stroke="#64748B" marker-end="url(#m)"/>
  <text x="480" y="170" font-size="10" fill="#64748B">{t("首 token")}</text>
  <rect x="520" y="150" width="160" height="56" rx="28" fill="#F5F3FF" stroke="#8B5CF6" stroke-width="2"/>
  <text x="600" y="184" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#5B21B6">{t("流式回复")}</text>
  <path d="M600 206 L600 240 L360 240 L360 206" stroke="#64748B" marker-end="url(#m)"/>
  <text x="480" y="228" font-size="10" fill="#64748B">{t("完成")}</text>
  <path d="M320 178 L180 178" stroke="#EF4444" marker-end="url(#m)"/>
  <text x="220" y="170" font-size="10" fill="#DC2626">{t("超时/故障")}</text>
  <rect x="80" y="150" width="160" height="56" rx="28" fill="#F1F5F9" stroke="#94A3B8" stroke-width="2"/>
  <text x="160" y="184" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#475569">{t("不可用")}</text>
  <path d="M160 116 L160 90 L360 90 L360 116" stroke="#64748B" stroke-dasharray="4 3" marker-end="url(#m)"/>
  <text x="260" y="82" font-size="10" fill="#64748B">{t("恢复")}</text>
  <path d="M200 206 L120 280" stroke="#94A3B8" marker-end="url(#m)"/>
  <text x="140" y="250" font-size="10" fill="#64748B">{t("管理员移除")}</text>
  <rect x="40" y="280" width="140" height="48" rx="24" fill="#F8FAFC" stroke="#CBD5E1" stroke-dasharray="4 3"/>
  <text x="110" y="310" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" fill="#94A3B8">{t("已离群")}</text>"""
    wrap("08-bot-states.svg", "0 0 720 360", body)


def minutes_flow() -> None:
    t = ent
    body = f"""
  <rect width="960" height="480" fill="#FAFBFC"/>
  <text x="480" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 7-4 智能纪要泳道（US-08 / 路径 D）")}</text>
  <text x="24" y="70" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#64748B">{t("泳道")}</text>
  <rect x="24" y="80" width="912" height="56" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="40" y="112" font-family="system-ui,sans-serif" font-size="11" font-weight="600">{t("成员")}</text>
  <rect x="180" y="92" width="120" height="32" rx="6" fill="#FFF" stroke="#CBD5E1"/><text x="240" y="112" text-anchor="middle" font-size="10">{t("群内讨论")}</text>
  <rect x="320" y="92" width="140" height="32" rx="6" fill="#D1FAE5" stroke="#34D399"/><text x="390" y="112" text-anchor="middle" font-size="10">{t("@纪要 / 总结")}</text>
  <rect x="24" y="136" width="912" height="56" fill="#F0FDF4" stroke="#E2E8F0"/>
  <text x="40" y="168" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#047857">{t("纪要 Bot")}</text>
  <rect x="180" y="148" width="200" height="32" rx="6" fill="#ECFDF5" stroke="#6EE7B7"/><text x="280" y="168" text-anchor="middle" font-size="10">listen_all {t("旁听记录")}</text>
  <rect x="400" y="148" width="160" height="32" rx="6" fill="#ECFDF5" stroke="#34D399"/><text x="480" y="168" text-anchor="middle" font-size="10">{t("生成纪要")}</text>
  <rect x="24" y="192" width="912" height="56" fill="#EFF6FF" stroke="#E2E8F0"/>
  <text x="40" y="224" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#1D4ED8">im-bridge</text>
  <rect x="400" y="204" width="180" height="32" rx="6" fill="#DBEAFE" stroke="#93C5FD"/><text x="490" y="224" text-anchor="middle" font-size="10">{t("路由事件 · 写存储")}</text>
  <rect x="24" y="248" width="912" height="56" fill="#F5F3FF" stroke="#E2E8F0"/>
  <text x="40" y="280" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#6D28D9">DiAgent</text>
  <rect x="400" y="260" width="160" height="32" rx="6" fill="#EDE9FE" stroke="#C4B5FD"/><text x="480" y="280" text-anchor="middle" font-size="10">task / service</text>
  <rect x="24" y="304" width="912" height="56" fill="#ECFDF5" stroke="#E2E8F0"/>
  <text x="40" y="336" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#047857">SeaweedFS</text>
  <rect x="580" y="316" width="200" height="32" rx="6" fill="#D1FAE5" stroke="#34D399"/><text x="680" y="336" text-anchor="middle" font-size="10">group/.../minutes/</text>
  <rect x="24" y="368" width="912" height="56" fill="#FFFBEB" stroke="#E2E8F0"/>
  <text x="40" y="400" font-family="system-ui,sans-serif" font-size="11" font-weight="600" fill="#92400E">{t("可选")}</text>
  <rect x="580" y="380" width="200" height="32" rx="6" fill="#FEF3C7" stroke="#FCD34D" stroke-dasharray="4 3"/><text x="680" y="400" text-anchor="middle" font-size="10">{t("摘要发回群聊")}</text>
  <defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#94A3B8"/></marker></defs>
  <path d="M300 108 L400 108 L400 164" fill="none" stroke="#94A3B8" marker-end="url(#arr)"/>
  <path d="M560 164 L490 220" fill="none" stroke="#94A3B8" marker-end="url(#arr)"/>
  <path d="M680 348 L680 396" fill="none" stroke="#94A3B8" stroke-dasharray="5 3" marker-end="url(#arr)"/>"""
    wrap("09-minutes-flow.svg", "0 0 960 480", body)


def storage_poc_target() -> None:
    t = ent
    body = f"""
  <rect width="920" height="400" fill="#FAFBFC"/>
  <text x="460" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 7-5 对象存储 POC 与目标态（STORAGE-001）")}</text>
  <rect x="40" y="60" width="400" height="300" rx="14" fill="#FFF" stroke="#F59E0B" stroke-width="2"/>
  <text x="240" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" font-weight="700" fill="#B45309">POC (M1–M3)</text>
  <rect x="60" y="110" width="360" height="72" rx="8" fill="#F0F9FF" stroke="#38BDF8"/>
  <text x="240" y="136" text-anchor="middle" font-size="12" font-weight="600" fill="#0369A1">OpenIM MinIO</text>
  <text x="240" y="156" text-anchor="middle" font-size="10" fill="#64748B">IM {t("图片/视频/文件消息")}</text>
  <rect x="60" y="200" width="360" height="72" rx="8" fill="#ECFDF5" stroke="#10B981"/>
  <text x="240" y="226" text-anchor="middle" font-size="12" font-weight="600" fill="#047857">SeaweedFS S3</text>
  <text x="240" y="246" text-anchor="middle" font-size="10" fill="#64748B">{t("纪要 · Agent 输出 · 大文件")}</text>
  <text x="240" y="330" text-anchor="middle" font-size="10" fill="#78350F">{t("M3 验收以此为准")}</text>
  <rect x="480" y="60" width="400" height="300" rx="14" fill="#FFF" stroke="#22C55E" stroke-width="2"/>
  <text x="680" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" font-weight="700" fill="#15803D">{t("目标态")}</text>
  <rect x="500" y="140" width="360" height="120" rx="8" fill="#ECFDF5" stroke="#22C55E"/>
  <text x="680" y="180" text-anchor="middle" font-size="13" font-weight="600" fill="#047857">SeaweedFS S3 {t("统一")}</text>
  <text x="680" y="204" text-anchor="middle" font-size="10" fill="#64748B">IM {t("媒体")} + {t("业务文件")}</text>
  <text x="680" y="224" text-anchor="middle" font-size="10" fill="#64748B">group/.../...</text>
  <path d="M440 210 L480 210" stroke="#64748B" stroke-width="2" marker-end="url(#arr)"/>
  <defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6 Z" fill="#64748B"/></marker></defs>
  <text x="460" y="210" text-anchor="middle" font-size="10" fill="#64748B">{t("迁移")}</text>
  <text x="680" y="330" text-anchor="middle" font-size="10" fill="#64748B">M4+ {t("规划，非 M3 阻塞")}</text>"""
    wrap("10-storage-poc-target.svg", "0 0 920 400", body)


def ai_failure_tree() -> None:
    t = ent
    body = f"""
  <rect width="800" height="480" fill="#FAFBFC"/>
  <text x="400" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 11-1 AI 失败分支与用户可见文案（§11.3）")}</text>
  <rect x="320" y="50" width="160" height="40" rx="8" fill="#2563EB"/>
  <text x="400" y="76" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#FFF">{t("Bot 推理")}</text>
  <rect x="80" y="120" width="200" height="56" rx="8" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="180" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#991B1B">{t("超时 >30s")}</text>
  <text x="180" y="162" text-anchor="middle" font-size="9" fill="#64748B">{t("助手暂时无响应…")}</text>
  <rect x="300" y="120" width="200" height="56" rx="8" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="400" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#991B1B">LLM 5xx</text>
  <text x="400" y="162" text-anchor="middle" font-size="9" fill="#64748B">{t("重试 1 次 → 同上")}</text>
  <rect x="520" y="120" width="200" height="56" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="620" y="144" text-anchor="middle" font-size="11" font-weight="600" fill="#92400E">{t("模型不可用")}</text>
  <text x="620" y="162" text-anchor="middle" font-size="9" fill="#64748B">{t("助手服务维护中")}</text>
  <rect x="180" y="220" width="200" height="56" rx="8" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="280" y="244" text-anchor="middle" font-size="11" font-weight="600" fill="#991B1B">{t("输出审核失败")}</text>
  <text x="280" y="262" text-anchor="middle" font-size="9" fill="#64748B">{t("内容未通过审核…")}</text>
  <rect x="420" y="220" width="200" height="56" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="520" y="244" text-anchor="middle" font-size="11" font-weight="600" fill="#92400E">MCP/Skill {t("失败")}</text>
  <text x="520" y="262" text-anchor="middle" font-size="9" fill="#64748B">{t("回复中说明工具不可用")}</text>
  <rect x="300" y="320" width="200" height="56" rx="8" fill="#F1F5F9" stroke="#94A3B8"/>
  <text x="400" y="344" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">DiAgent {t("崩溃")}</text>
  <text x="400" y="362" text-anchor="middle" font-size="9" fill="#64748B">{t("请重新 @")}</text>
  <rect x="280" y="400" width="240" height="48" rx="8" fill="#DCFCE7" stroke="#86EFAC"/>
  <text x="400" y="430" text-anchor="middle" font-size="11" fill="#166534">{t("成功：流式输出至完成")}</text>
  <line x1="400" y1="90" x2="180" y2="118" stroke="#CBD5E1"/><line x1="400" y1="90" x2="400" y2="118" stroke="#CBD5E1"/><line x1="400" y1="90" x2="620" y2="118" stroke="#CBD5E1"/>
  <line x1="400" y1="90" x2="280" y2="218" stroke="#CBD5E1"/><line x1="400" y1="90" x2="520" y2="218" stroke="#CBD5E1"/><line x1="400" y1="90" x2="400" y2="318" stroke="#CBD5E1"/>"""
    wrap("11-ai-failure-tree.svg", "0 0 800 480", body)


def multi_bot() -> None:
    t = ent
    body = f"""
  <rect width="920" height="400" fill="#FAFBFC"/>
  <text x="460" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 11-2 同群多 Bot 仲裁（US-12 / §11.6）")}</text>
  <rect x="60" y="70" width="800" height="48" rx="10" fill="#EFF6FF" stroke="#93C5FD"/>
  <text x="80" y="100" font-family="system-ui,sans-serif" font-size="13" fill="#1E40AF">{t("王五：@助手 @翻译 请把上句译成英文")}</text>
  <path d="M460 118 L200 160" stroke="#8B5CF6" stroke-width="1.5"/><path d="M460 118 L460 160" stroke="#8B5CF6" stroke-width="1.5"/><path d="M460 118 L720 160" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 3"/>
  <rect x="80" y="160" width="240" height="100" rx="12" fill="#F5F3FF" stroke="#8B5CF6" stroke-width="2"/>
  <text x="200" y="192" text-anchor="middle" font-size="13" font-weight="600" fill="#5B21B6">{t("助手 Bot")}</text>
  <text x="200" y="214" text-anchor="middle" font-size="10" fill="#64748B">{t("独立推理")}</text>
  <text x="200" y="240" text-anchor="middle" font-size="11" fill="#4C1D95">{t("待办列表回复…")}</text>
  <rect x="340" y="160" width="240" height="100" rx="12" fill="#F5F3FF" stroke="#8B5CF6" stroke-width="2"/>
  <text x="460" y="192" text-anchor="middle" font-size="13" font-weight="600" fill="#5B21B6">{t("翻译 Bot")}</text>
  <text x="460" y="240" text-anchor="middle" font-size="11" fill="#4C1D95">Friday review at 2pm…</text>
  <rect x="600" y="160" width="240" height="100" rx="12" fill="#ECFDF5" stroke="#6EE7B7" stroke-dasharray="5 3"/>
  <text x="720" y="192" text-anchor="middle" font-size="13" font-weight="600" fill="#047857">{t("纪要 Bot")}</text>
  <text x="720" y="220" text-anchor="middle" font-size="10" fill="#64748B">listen_all</text>
  <text x="720" y="242" text-anchor="middle" font-size="10" fill="#059669">{t("仅旁听，不自动回复")}</text>
  <rect x="120" y="300" width="680" height="72" rx="10" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="460" y="328" text-anchor="middle" font-size="11" font-weight="600" fill="#92400E">{t("规则")}</text>
  <text x="460" y="348" text-anchor="middle" font-size="10" fill="#78350F">{t("被 @ 的 Bot 才回复；最多 3 路并发；mention Bot 对未 @ 消息沉默")}</text>"""
    wrap("12-multi-bot.svg", "0 0 920 400", body)


def ui_states() -> None:
    t = ent
    body = f"""
  <rect width="960" height="420" fill="#FAFBFC"/>
  <text x="480" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 12-1 客户端 UI 状态汇总（§12.3）")}</text>
  <g font-family="system-ui,sans-serif">
    <rect x="24" y="56" width="210" height="140" rx="10" fill="#FFF" stroke="#E2E8F0"/>
    <text x="129" y="80" text-anchor="middle" font-size="11" font-weight="600">{t("加载历史")}</text>
    <rect x="44" y="92" width="170" height="8" rx="4" fill="#E2E8F0"/><rect x="44" y="108" width="120" height="8" rx="4" fill="#E2E8F0"/>
    <text x="129" y="175" text-anchor="middle" font-size="9" fill="#64748B">{t("骨架屏 / Spinner")}</text>
    <rect x="254" y="56" width="210" height="140" rx="10" fill="#FFF" stroke="#E2E8F0"/>
    <text x="359" y="80" text-anchor="middle" font-size="11" font-weight="600">{t("发送中")}</text>
    <rect x="274" y="100" width="100" height="28" rx="8" fill="#F1F5F9" opacity="0.7"/>
    <text x="359" y="175" text-anchor="middle" font-size="9" fill="#64748B">{t("乐观展示")}</text>
    <rect x="484" y="56" width="210" height="140" rx="10" fill="#FFF" stroke="#E2E8F0"/>
    <text x="589" y="80" text-anchor="middle" font-size="11" font-weight="600">Bot {t("思考中")}</text>
    <text x="589" y="120" text-anchor="middle" font-size="10" fill="#8B5CF6">{t("助手正在输入…")}</text>
    <rect x="714" y="56" width="210" height="140" rx="10" fill="#FFF" stroke="#C4B5FD"/>
    <text x="819" y="80" text-anchor="middle" font-size="11" font-weight="600">{t("流式回复")}</text>
    <rect x="734" y="100" width="170" height="40" rx="8" fill="#F5F3FF"/>
    <text x="744" y="122" font-size="10" fill="#5B21B6">1. … 2. …</text>
    <rect x="24" y="216" width="210" height="140" rx="10" fill="#FFF" stroke="#E2E8F0"/>
    <text x="129" y="240" text-anchor="middle" font-size="11" font-weight="600">{t("空群")}</text>
    <text x="129" y="290" text-anchor="middle" font-size="10" fill="#94A3B8">{t("发送消息开始协作")}</text>
    <rect x="254" y="216" width="210" height="140" rx="10" fill="#FFF" stroke="#FDE68A"/>
    <text x="359" y="240" text-anchor="middle" font-size="11" font-weight="600">{t("无 Bot")}</text>
    <rect x="274" y="260" width="170" height="28" rx="14" fill="#EFF6FF" stroke="#93C5FD"/>
    <text x="359" y="278" text-anchor="middle" font-size="10" fill="#1D4ED8">{t("添加 Bot")}</text>
    <rect x="484" y="216" width="210" height="140" rx="10" fill="#FFF" stroke="#FECACA"/>
    <text x="589" y="240" text-anchor="middle" font-size="11" font-weight="600">{t("断网")}</text>
    <rect x="504" y="252" width="170" height="24" rx="4" fill="#FEF2F2"/>
    <text x="589" y="268" text-anchor="middle" font-size="9" fill="#991B1B">{t("连接已断开，正在重连…")}</text>
    <rect x="714" y="216" width="210" height="140" rx="10" fill="#FFF" stroke="#FECACA"/>
    <text x="819" y="240" text-anchor="middle" font-size="11" font-weight="600">Bot {t("超时")}</text>
    <rect x="734" y="260" width="170" height="36" rx="8" fill="#F1F5F9"/>
    <text x="744" y="282" font-size="9" fill="#64748B">{t("助手暂时无响应…")}</text>
  </g>
  <text x="480" y="390" text-anchor="middle" font-size="10" fill="#64748B">{t("详见线框")} chat-states.html</text>"""
    wrap("13-ui-states.svg", "0 0 960 420", body)


def deploy_topology() -> None:
    t = ent
    body = f"""
  <rect width="960" height="520" fill="#FAFBFC"/>
  <text x="480" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 8-1 私有化部署拓扑（US-11 / Docker Compose）")}</text>
  <rect x="40" y="60" width="200" height="60" rx="10" fill="#FFF" stroke="#CBD5E1"/>
  <text x="140" y="88" text-anchor="middle" font-size="12" font-weight="600">{t("用户浏览器")}</text>
  <text x="140" y="106" text-anchor="middle" font-size="10" fill="#64748B">:5173 web</text>
  <rect x="280" y="50" width="600" height="400" rx="16" fill="#F8FAFC" stroke="#94A3B8" stroke-dasharray="6 4"/>
  <text x="300" y="78" font-size="11" font-weight="700" fill="#475569">{t("单集群（可水平扩展 im-bridge）")}</text>
  <rect x="300" y="100" width="140" height="56" rx="8" fill="#EFF6FF" stroke="#2563EB"/><text x="370" y="132" text-anchor="middle" font-size="11" font-weight="600">web</text>
  <rect x="460" y="100" width="140" height="56" rx="8" fill="#EFF6FF" stroke="#2563EB"/><text x="530" y="128" text-anchor="middle" font-size="11" font-weight="600">im-bridge</text><text x="530" y="144" text-anchor="middle" font-size="9" fill="#64748B">:8100</text>
  <rect x="620" y="100" width="140" height="56" rx="8" fill="#F0F9FF" stroke="#38BDF8"/><text x="690" y="132" text-anchor="middle" font-size="11" font-weight="600">OpenIM</text><text x="690" y="148" text-anchor="middle" font-size="9" fill="#64748B">:10001/10002</text>
  <rect x="300" y="180" width="140" height="56" rx="8" fill="#F5F3FF" stroke="#8B5CF6"/><text x="370" y="208" text-anchor="middle" font-size="11" font-weight="600">DiOS</text><text x="370" y="224" text-anchor="middle" font-size="9" fill="#64748B">:8000</text>
  <rect x="460" y="180" width="140" height="56" rx="8" fill="#F5F3FF" stroke="#8B5CF6"/><text x="530" y="208" text-anchor="middle" font-size="11" font-weight="600">Console</text><text x="530" y="224" text-anchor="middle" font-size="9" fill="#64748B">:3000</text>
  <rect x="620" y="180" width="140" height="56" rx="8" fill="#EDE9FE" stroke="#C4B5FD"/><text x="690" y="212" text-anchor="middle" font-size="11" font-weight="600">DiAgent</text>
  <rect x="300" y="260" width="200" height="56" rx="8" fill="#ECFDF5" stroke="#10B981"/><text x="400" y="292" text-anchor="middle" font-size="11" font-weight="600">SeaweedFS</text><text x="400" y="308" text-anchor="middle" font-size="9" fill="#64748B">:8333 S3</text>
  <rect x="520" y="260" width="200" height="56" rx="8" fill="#F0F9FF" stroke="#38BDF8"/><text x="620" y="292" text-anchor="middle" font-size="11" font-weight="600">MinIO</text><text x="620" y="308" text-anchor="middle" font-size="9" fill="#64748B">POC IM {t("媒体")}</text>
  <rect x="300" y="340" width="420" height="48" rx="8" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="510" y="370" text-anchor="middle" font-size="11" fill="#92400E">LLM API ({t("外网或内网 vLLM")})</text>
  <text x="480" y="480" text-anchor="middle" font-size="10" fill="#64748B">{t("系统管理员：Compose 编排 · Webhook secret · 密钥注入")}</text>"""
    wrap("14-deploy-topology.svg", "0 0 960 520", body)


def clients_matrix() -> None:
    t = ent
    body = f"""
  <rect width="720" height="320" fill="#FAFBFC"/>
  <text x="360" y="32" text-anchor="middle" font-family="system-ui,sans-serif" font-size="18" font-weight="700" fill="#0F172A">{t("图 12-2 客户端平台矩阵（US-10）")}</text>
  <rect x="80" y="70" width="120" height="180" rx="12" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <text x="140" y="110" text-anchor="middle" font-size="14" font-weight="700" fill="#1D4ED8">Web</text>
  <text x="140" y="140" text-anchor="middle" font-size="11" fill="#334155">MVP P0</text>
  <text x="140" y="200" text-anchor="middle" font-size="10" fill="#64748B">OpenIM SDK</text>
  <rect x="220" y="70" width="120" height="180" rx="12" fill="#FFF" stroke="#CBD5E1" stroke-dasharray="6 4"/>
  <text x="280" y="110" text-anchor="middle" font-size="13" fill="#94A3B8">Desktop</text>
  <text x="280" y="140" text-anchor="middle" font-size="10" fill="#94A3B8">P2 {t("预留")}</text>
  <rect x="360" y="70" width="120" height="180" rx="12" fill="#FFF" stroke="#CBD5E1" stroke-dasharray="6 4"/>
  <text x="420" y="110" text-anchor="middle" font-size="13" fill="#94A3B8">iOS</text>
  <rect x="500" y="70" width="120" height="180" rx="12" fill="#FFF" stroke="#CBD5E1" stroke-dasharray="6 4"/>
  <text x="560" y="110" text-anchor="middle" font-size="13" fill="#94A3B8">Android</text>
  <text x="360" y="280" text-anchor="middle" font-size="11" fill="#64748B">{t("实线 = M1–M4 交付；虚线 = 同协议扩展，M4 可演示占位")}</text>"""
    wrap("15-clients-matrix.svg", "0 0 720 320", body)


def generate_all() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    roles()
    permissions_dual()
    bot_sequence()
    bot_states()
    minutes_flow()
    storage_poc_target()
    ai_failure_tree()
    multi_bot()
    ui_states()
    deploy_topology()
    clients_matrix()


if __name__ == "__main__":
    generate_all()
