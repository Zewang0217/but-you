#!/usr/bin/env python3
"""Regenerate PRD diagram SVGs with valid UTF-8 XML."""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "diagrams" / "export"


def ent(text: str) -> str:
    """Escape non-ASCII as numeric entities for maximum compatibility."""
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


def scenario() -> None:
    t = ent
    body = f"""
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="920" y2="520" gradientUnits="userSpaceOnUse">
      <stop stop-color="#FAFBFC"/><stop offset="1" stop-color="#F0F4F8"/>
    </linearGradient>
    <filter id="shadow" x="-4%" y="-4%" width="108%" height="112%">
      <feDropShadow dx="0" dy="4" stdDeviation="8" flood-color="#0F172A" flood-opacity="0.08"/>
    </filter>
  </defs>
  <rect width="920" height="520" fill="url(#bg)"/>
  <text x="460" y="44" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="#0F172A">{t("典型场景：产品团队群聊 + AI 成员")}</text>
  <text x="460" y="68" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#64748B">{t("人类与 Bot 在同一群组协作，Bot 是群成员而非外挂")}</text>
  <g filter="url(#shadow)">
    <rect x="80" y="100" width="520" height="360" rx="16" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect x="80" y="100" width="520" height="52" rx="16" fill="#F8FAFC"/>
    <rect x="80" y="136" width="520" height="16" fill="#F8FAFC"/>
    <circle cx="108" cy="126" r="14" fill="#38BDF8"/>
    <text x="132" y="131" font-family="system-ui,sans-serif" font-size="15" font-weight="600" fill="#0F172A">{t("产品讨论群")}</text>
    <text x="132" y="146" font-family="system-ui,sans-serif" font-size="11" fill="#94A3B8">{t("5 人 · 2 个 Bot")}</text>
    <circle cx="108" cy="188" r="16" fill="#CBD5E1"/>
    <text x="108" y="193" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="#475569">{t("李")}</text>
    <rect x="132" y="172" width="280" height="36" rx="10" fill="#F1F5F9"/>
    <text x="148" y="195" font-family="system-ui,sans-serif" font-size="13" fill="#334155">{t("本周需求评审几点开始？")}</text>
    <circle cx="108" cy="248" r="16" fill="#CBD5E1"/>
    <text x="108" y="253" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="#475569">{t("王")}</text>
    <rect x="132" y="228" width="360" height="44" rx="10" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
    <text x="148" y="248" font-family="system-ui,sans-serif" font-size="13" fill="#334155">{t("@助手 帮我整理刚才讨论的待办")}</text>
    <text x="148" y="264" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">{t("触发：被 @ 才回复")}</text>
    <circle cx="108" cy="312" r="16" fill="#8B5CF6"/>
    <text x="108" y="317" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#FFF">AI</text>
    <rect x="132" y="292" width="380" height="56" rx="10" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1"/>
    <text x="148" y="314" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#5B21B6">{t("助手 Bot")}</text>
    <text x="148" y="334" font-family="system-ui,sans-serif" font-size="12" fill="#4C1D95">{t("待办：1. 周五 14:00 评审  2. 完善 PRD 文档")}</text>
    <circle cx="108" cy="388" r="16" fill="#10B981"/>
    <text x="108" y="393" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#FFF">{t("纪")}</text>
    <rect x="132" y="368" width="320" height="44" rx="10" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1" stroke-dasharray="4 3"/>
    <text x="148" y="388" font-family="system-ui,sans-serif" font-size="12" fill="#065F46">{t("纪要 Bot 正在旁听…")}</text>
    <text x="148" y="404" font-family="system-ui,sans-serif" font-size="11" fill="#64748B">{t("触发：listen_all · 会后生成纪要")}</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="640" y="100" width="220" height="110" rx="12" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="660" y="128" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#0F172A">{t("人类成员")}</text>
    <text x="660" y="150" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("正常聊天、@ Bot")}</text>
    <text x="660" y="178" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#7C3AED">{t("助手 Bot")}</text>
    <text x="660" y="198" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("被 @ 时智能回复")}</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="640" y="230" width="220" height="110" rx="12" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="660" y="258" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#059669">{t("纪要 Bot")}</text>
    <text x="660" y="280" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("旁听全群，按需总结")}</text>
    <text x="660" y="302" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("纪要存入文件库")}</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="640" y="360" width="220" height="100" rx="12" fill="#FFFBEB" stroke="#FDE68A"/>
    <text x="660" y="388" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#92400E">{t("产品要点")}</text>
    <text x="660" y="410" font-family="system-ui,sans-serif" font-size="11" fill="#78350F">{t("Bot = 群成员")}</text>
    <text x="660" y="428" font-family="system-ui,sans-serif" font-size="11" fill="#78350F">{t("不同 Bot 不同性格")}</text>
    <text x="660" y="446" font-family="system-ui,sans-serif" font-size="11" fill="#78350F">{t("和触发规则")}</text>
  </g>"""
    wrap("01-scenario.svg", "0 0 920 520", body)


def boundary() -> None:
    t = ent
    body = f"""
  <defs>
    <linearGradient id="bg2" x1="0" y1="0" x2="960" y2="480" gradientUnits="userSpaceOnUse">
      <stop stop-color="#FAFBFC"/><stop offset="1" stop-color="#EEF2FF"/>
    </linearGradient>
    <filter id="sh" x="-4%" y="-4%" width="108%" height="112%">
      <feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#312E81" flood-opacity="0.08"/>
    </filter>
    <marker id="arr" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
      <path d="M0,0 L5,3 L0,6 Z" fill="#94A3B8"/>
    </marker>
    <marker id="arr-blue" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
      <path d="M0,0 L5,3 L0,6 Z" fill="#38BDF8"/>
    </marker>
    <marker id="arr-purple" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
      <path d="M0,0 L5,3 L0,6 Z" fill="#8B5CF6"/>
    </marker>
    <marker id="arr-green" markerWidth="7" markerHeight="7" refX="5" refY="3" orient="auto">
      <path d="M0,0 L5,3 L0,6 Z" fill="#10B981"/>
    </marker>
  </defs>
  <rect width="960" height="480" fill="url(#bg2)"/>
  <text x="480" y="34" text-anchor="middle" font-family="system-ui,sans-serif" font-size="21" font-weight="700" fill="#0F172A">{t("产品边界与系统集成")}</text>
  <text x="480" y="56" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("三列布局：IM 集成 · But-You 自研 · Agent 生态")}</text>

  <!-- connectors (under nodes) -->
  <g fill="none">
    <path d="M366 114 L366 154" stroke="#94A3B8" stroke-width="1.5" marker-end="url(#arr)"/>
    <path d="M840 114 L840 110" stroke="#94A3B8" stroke-width="1.5" marker-end="url(#arr)"/>
    <path d="M272 188 L218 188" stroke="#38BDF8" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <path d="M218 204 L272 204" stroke="#38BDF8" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <path d="M48 256 L48 272 L492 272 L492 238" stroke="#38BDF8" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <path d="M680 238 L680 288 L48 288 L48 256" stroke="#38BDF8" stroke-width="1.5" marker-end="url(#arr-blue)"/>
    <path d="M680 196 L754 196" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#arr-purple)"/>
    <path d="M840 156 L840 166" stroke="#8B5CF6" stroke-width="1.5" marker-end="url(#arr-purple)"/>
    <path d="M840 252 L840 260" stroke="#C4B5FD" stroke-width="1.5" marker-end="url(#arr-purple)"/>
    <path d="M840 326 L840 340" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#arr)"/>
    <path d="M586 240 L586 308 L416 308 L416 326" stroke="#10B981" stroke-width="1.5" marker-end="url(#arr-green)"/>
  </g>
  <g font-family="system-ui,sans-serif" font-size="10" fill="#64748B">
    <text x="332" y="108">{t("聊天")}</text>
    <text x="848" y="106">{t("配置")}</text>
    <text x="228" y="182" fill="#0369A1">SDK</text>
    <text x="228" y="216" fill="#0369A1">WS</text>
    <text x="288" y="266" fill="#0369A1">Webhook</text>
    <text x="288" y="302" fill="#0369A1">REST</text>
    <text x="700" y="188" fill="#6D28D9">Event</text>
    <text x="594" y="278" fill="#047857">{t("业务文件")}</text>
  </g>

  <!-- actors -->
  <g filter="url(#sh)">
    <ellipse cx="366" cy="88" rx="58" ry="24" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="366" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#334155">{t("团队用户")}</text>
  </g>
  <g filter="url(#sh)">
    <ellipse cx="840" cy="88" rx="68" ry="24" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="840" y="92" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#334155">{t("Agent 管理员")}</text>
  </g>

  <!-- left: OpenIM -->
  <g filter="url(#sh)">
    <rect x="48" y="168" width="168" height="88" rx="12" fill="#FFFFFF" stroke="#38BDF8" stroke-width="2"/>
    <text x="132" y="198" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" font-weight="600" fill="#0369A1">OpenIM</text>
    <text x="132" y="218" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">{t("消息 · 群组 · Webhook")}</text>
    <text x="132" y="234" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">REST · {t("IM 媒体 MinIO")}</text>
  </g>

  <!-- center: But-You -->
  <rect x="252" y="128" width="456" height="128" rx="14" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5" stroke-dasharray="6 3"/>
  <text x="268" y="146" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">But-You</text>
  <g filter="url(#sh)">
    <rect x="272" y="154" width="188" height="84" rx="10" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <text x="366" y="180" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#1D4ED8">{t("聊天客户端")}</text>
    <text x="366" y="198" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">OpenIM SDK</text>
    <text x="366" y="214" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#94A3B8">Web / Desktop / Mobile</text>
  </g>
  <g filter="url(#sh)">
    <rect x="492" y="154" width="188" height="84" rx="10" fill="#FFFFFF" stroke="#2563EB" stroke-width="2"/>
    <text x="586" y="180" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#1D4ED8">im-bridge</text>
    <text x="586" y="198" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">{t("Webhook · 事件路由")}</text>
    <text x="586" y="214" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#94A3B8">{t("回群消息 · IM App 层")}</text>
  </g>

  <!-- right: DiOS stack -->
  <g filter="url(#sh)">
    <rect x="756" y="110" width="168" height="44" rx="10" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.5"/>
    <text x="840" y="130" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#6D28D9">DiOS Console</text>
    <text x="840" y="146" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">{t("Agent / Skills / LLM")}</text>
  </g>
  <g filter="url(#sh)">
    <rect x="756" y="168" width="168" height="84" rx="12" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="2"/>
    <text x="840" y="198" text-anchor="middle" font-family="system-ui,sans-serif" font-size="15" font-weight="600" fill="#6D28D9">DiOS</text>
    <text x="840" y="218" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">{t("Agent 治理 · 事件订阅")}</text>
    <text x="840" y="234" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#94A3B8">Runtime Manager</text>
  </g>
  <g filter="url(#sh)">
    <rect x="756" y="262" width="168" height="64" rx="12" fill="#F5F3FF" stroke="#C4B5FD" stroke-width="1.5"/>
    <text x="840" y="290" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#5B21B6">DiAgent</text>
    <text x="840" y="308" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">{t("Bot · Skills · MCP")}</text>
  </g>
  <rect x="756" y="342" width="168" height="44" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="5 3"/>
  <text x="840" y="362" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#475569">LLM API</text>
  <text x="840" y="378" text-anchor="middle" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">{t("OpenAI 兼容")}</text>

  <!-- storage -->
  <g filter="url(#sh)">
    <rect x="318" y="328" width="196" height="58" rx="12" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.5"/>
    <text x="416" y="354" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" font-weight="600" fill="#047857">SeaweedFS</text>
    <text x="416" y="372" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">{t("纪要 · 大文件 · Agent 输出")}</text>
  </g>

  <!-- legend -->
  <rect x="48" y="408" width="864" height="58" rx="8" fill="#FFFFFF" stroke="#E2E8F0"/>
  <rect x="64" y="426" width="12" height="12" rx="2" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5" stroke-dasharray="3 2"/>
  <text x="82" y="436" font-family="system-ui,sans-serif" font-size="10" fill="#334155">{t("But-You 自研")}</text>
  <rect x="168" y="426" width="12" height="12" rx="2" fill="#FFFFFF" stroke="#38BDF8" stroke-width="1.5"/>
  <text x="186" y="436" font-family="system-ui,sans-serif" font-size="10" fill="#334155">{t("IM 集成")}</text>
  <rect x="268" y="426" width="12" height="12" rx="2" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.5"/>
  <text x="286" y="436" font-family="system-ui,sans-serif" font-size="10" fill="#334155">{t("Agent 生态")}</text>
  <rect x="368" y="426" width="12" height="12" rx="2" fill="#ECFDF5" stroke="#6EE7B7"/>
  <text x="386" y="436" font-family="system-ui,sans-serif" font-size="10" fill="#334155">{t("对象存储")}</text>
  <rect x="468" y="426" width="12" height="12" rx="2" fill="#F8FAFC" stroke="#CBD5E1" stroke-dasharray="3 2"/>
  <text x="486" y="436" font-family="system-ui,sans-serif" font-size="10" fill="#334155">{t("外部依赖")}</text>
  <text x="64" y="456" font-family="system-ui,sans-serif" font-size="9" fill="#64748B">{t("范围外见 PRD §9；Bot 经 OpenIM 以群成员身份收发消息")}</text>"""
    wrap("02-boundary.svg", "0 0 960 480", body)


def journey() -> None:
    t = ent
    body = f"""
  <rect width="920" height="400" fill="#FAFBFC"/>
  <text x="460" y="36" text-anchor="middle" font-family="system-ui,sans-serif" font-size="20" font-weight="700" fill="#0F172A">{t("协作主循环：沟通为中心，Bot 能力可选")}</text>
  <text x="460" y="58" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#64748B">{t("非单一路径 — 虚线表示可选分支")}</text>

  <!-- center hub -->
  <circle cx="460" cy="200" r="56" fill="#2563EB"/>
  <text x="460" y="196" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" font-weight="700" fill="#FFF">{t("群内")}</text>
  <text x="460" y="214" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" font-weight="700" fill="#FFF">{t("沟通")}</text>

  <!-- join -->
  <rect x="60" y="168" width="120" height="64" rx="10" fill="#FFF" stroke="#CBD5E1"/>
  <text x="120" y="194" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#334155">{t("加入/建群")}</text>
  <text x="120" y="212" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">US-01 / 02</text>
  <path d="M180 200 L402 200" stroke="#64748B" stroke-width="2" marker-end="url(#arr)"/>

  <!-- human chat -->
  <rect x="380" y="72" width="160" height="56" rx="10" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="460" y="96" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#334155">{t("人类互聊·传文件")}</text>
  <text x="460" y="114" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">{t("可不含 Bot")}</text>
  <path d="M460 128 L460 142" stroke="#64748B" stroke-width="1.5"/>

  <!-- @ bot optional -->
  <rect x="660" y="120" width="150" height="56" rx="10" fill="#EFF6FF" stroke="#93C5FD" stroke-dasharray="5 3"/>
  <text x="735" y="144" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#1D4ED8">{t("@ 助手")}</text>
  <text x="735" y="162" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">US-04 {t("可选")}</text>
  <path d="M516 175 L650 148" stroke="#93C5FD" stroke-width="1.5" stroke-dasharray="5 3"/>

  <!-- scribe optional -->
  <rect x="660" y="220" width="150" height="56" rx="10" fill="#ECFDF5" stroke="#6EE7B7" stroke-dasharray="5 3"/>
  <text x="735" y="244" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#047857">{t("纪要·按需")}</text>
  <text x="735" y="262" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">US-08 {t("可选")}</text>
  <path d="M516 210 L650 248" stroke="#6EE7B7" stroke-width="1.5" stroke-dasharray="5 3"/>

  <!-- admin config -->
  <rect x="60" y="280" width="150" height="56" rx="10" fill="#F5F3FF" stroke="#C4B5FD" stroke-dasharray="5 3"/>
  <text x="135" y="304" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#6D28D9">{t("配置 Bot")}</text>
  <text x="135" y="322" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">US-05 / 03</text>
  <path d="M195 308 L400 230" stroke="#C4B5FD" stroke-width="1.5" stroke-dasharray="5 3"/>

  <!-- file output optional -->
  <rect x="380" y="300" width="160" height="56" rx="10" fill="#FFFBEB" stroke="#FDE68A" stroke-dasharray="5 3"/>
  <text x="460" y="324" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#92400E">{t("文件沉淀")}</text>
  <text x="460" y="342" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#64748B">US-09 {t("可选")}</text>
  <path d="M460 256 L460 298" stroke="#FDE68A" stroke-width="1.5" stroke-dasharray="5 3"/>

  <defs>
    <marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#64748B"/>
    </marker>
  </defs>"""
    wrap("03-journey.svg", "0 0 920 400", body)


def bot_trigger() -> None:
    t = ent
    body = f"""
  <rect width="920" height="400" fill="#FAFBFC"/>
  <text x="460" y="36" text-anchor="middle" font-family="system-ui,sans-serif" font-size="20" font-weight="700" fill="#0F172A">{t("Bot 触发策略：两种 Bot，两种行为")}</text>
  <text x="460" y="58" text-anchor="middle" font-family="system-ui,sans-serif" font-size="13" fill="#64748B">{t("产品规则说明")}</text>
  <rect x="40" y="80" width="400" height="280" rx="16" fill="#FFFFFF" stroke="#BFDBFE" stroke-width="2"/>
  <rect x="40" y="80" width="400" height="48" rx="16" fill="#EFF6FF"/>
  <rect x="40" y="112" width="400" height="16" fill="#EFF6FF"/>
  <text x="240" y="110" text-anchor="middle" font-family="system-ui,sans-serif" font-size="16" font-weight="700" fill="#1D4ED8">{t("助手 Bot · @ 触发")}</text>
  <text x="240" y="148" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("被点名才回应")}</text>
  <rect x="70" y="170" width="340" height="36" rx="8" fill="#F8FAFC"/>
  <text x="90" y="193" font-family="system-ui,sans-serif" font-size="12" fill="#94A3B8">{t("张三：今天天气不错")}</text>
  <rect x="70" y="216" width="340" height="36" rx="8" fill="#F8FAFC"/>
  <text x="90" y="239" font-family="system-ui,sans-serif" font-size="12" fill="#94A3B8">{t("李四：哈哈哈")}</text>
  <text x="240" y="268" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="#CBD5E1">{t("Bot 沉默，不插话")}</text>
  <rect x="70" y="284" width="340" height="40" rx="8" fill="#EFF6FF" stroke="#93C5FD"/>
  <text x="90" y="309" font-family="system-ui,sans-serif" font-size="12" fill="#1E40AF">{t("王五：@助手 帮我翻译")}</text>
  <text x="240" y="340" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#2563EB">{t("Bot 回复")}</text>
  <rect x="480" y="80" width="400" height="280" rx="16" fill="#FFFFFF" stroke="#A7F3D0" stroke-width="2"/>
  <rect x="480" y="80" width="400" height="48" rx="16" fill="#ECFDF5"/>
  <rect x="480" y="112" width="400" height="16" fill="#ECFDF5"/>
  <text x="680" y="110" text-anchor="middle" font-family="system-ui,sans-serif" font-size="16" font-weight="700" fill="#047857">{t("纪要 Bot · 全群旁听")}</text>
  <text x="680" y="148" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" fill="#64748B">{t("一直在听，按需总结")}</text>
  <rect x="510" y="170" width="340" height="36" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
  <text x="530" y="193" font-family="system-ui,sans-serif" font-size="12" fill="#334155">{t("讨论 A 方案的可行性…")}</text>
  <text x="680" y="218" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#059669">{t("已记录")}</text>
  <rect x="510" y="230" width="340" height="36" rx="8" fill="#F0FDF4" stroke="#BBF7D0" stroke-width="1"/>
  <text x="530" y="253" font-family="system-ui,sans-serif" font-size="12" fill="#334155">{t("决定周五评审…")}</text>
  <text x="680" y="278" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10" fill="#059669">{t("已记录")}</text>
  <rect x="510" y="286" width="340" height="40" rx="8" fill="#D1FAE5" stroke="#34D399"/>
  <text x="530" y="311" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#065F46">{t("用户：总结一下今天讨论")}</text>
  <text x="680" y="340" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="600" fill="#059669">{t("输出纪要文件")}</text>
  <text x="460" y="382" text-anchor="middle" font-family="system-ui,sans-serif" font-size="11" fill="#94A3B8">{t("配置：DiOS Console 设置 trigger_mode")}</text>"""
    wrap("04-bot-trigger.svg", "0 0 920 400", body)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    scenario()
    boundary()
    journey()
    bot_trigger()
    from prd_diagrams_extended import generate_all as generate_extended

    generate_extended()
