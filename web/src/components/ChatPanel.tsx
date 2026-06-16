import { useRef, type RefObject } from "react";
import type { GroupItem } from "@openim/client-sdk";
import type { ChatUser } from "../api/openimChat";
import { RECOMMENDED_INVITE_BOTS, botLabel, isBotUserId } from "../config/bots";
import { useTranslation } from "../context/I18nProvider";
import type { ChatMsg, HistoryState } from "../types/chat";
import { FileCard } from "./FileCard";
import { MarkdownMessage } from "./MarkdownMessage";

export type MentionMember = {
  userID: string;
  nickname: string;
  isBot?: boolean;
};

type Props = {
  activeGroup: GroupItem | null;
  isGroupAdmin: boolean;
  messages: ChatMsg[];
  draft: string;
  info: string;
  error: string;
  groupMemberIds: Set<string>;
  historyState: HistoryState;
  botTyping: string | null;
  showInvite: boolean;
  inviteQuery: string;
  inviteResults: ChatUser[];
  linkCopied: boolean;
  busy: boolean;
  mentionOpen: boolean;
  mentionFilter: string;
  mentionMembers: MentionMember[];
  listRef: RefObject<HTMLDivElement>;
  onDraft: (v: string) => void;
  onSend: () => void;
  onRetry: (msgId: string) => void;
  onReloadHistory: () => void;
  onToggleInvite: () => void;
  onInviteQuery: (v: string) => void;
  onSearchMembers: () => void;
  onInviteUser: (u: ChatUser) => void;
  onCopyInviteLink: () => void;
  onPickMention: (m: MentionMember) => void;
  onBackMobile?: () => void;
};

export function ChatPanel({
  activeGroup,
  isGroupAdmin,
  messages,
  draft,
  info,
  error,
  groupMemberIds,
  historyState,
  botTyping,
  showInvite,
  inviteQuery,
  inviteResults,
  linkCopied,
  busy,
  mentionOpen,
  mentionMembers,
  listRef,
  onDraft,
  onSend,
  onRetry,
  onReloadHistory,
  onToggleInvite,
  onInviteQuery,
  onSearchMembers,
  onInviteUser,
  onCopyInviteLink,
  onPickMention,
  onBackMobile,
}: Props) {
  const { t } = useTranslation();
  const inputRef = useRef<HTMLInputElement>(null);
  const canSend = draft.trim().length > 0;

  if (!activeGroup) {
    return (
      <main className="chat-panel">
        <div className="chat-empty">
          <p className="chat-empty-brand">ButYOU</p>
          <p className="empty-hint">{t("chat.pickGroup")}</p>
        </div>
      </main>
    );
  }

  return (
    <main className="chat-panel">
      <header className="chat-head">
        {onBackMobile && (
          <button
            type="button"
            className="btn-back mobile-only"
            onClick={onBackMobile}
            aria-label={t("chat.back")}
          >
            ‹
          </button>
        )}
        <div className="chat-head-title">
          <h1>{activeGroup.groupName ?? t("chat.groupFallback")}</h1>
          <p className="sub">
            {t("chat.memberCount", { count: activeGroup.memberCount ?? 0 })}
          </p>
        </div>
        <div className="chat-head-actions">
          {isGroupAdmin && (
            <button type="button" className="btn-ghost" onClick={onToggleInvite}>
              {t("chat.invite")}
            </button>
          )}
        </div>
      </header>

      {showInvite && isGroupAdmin && (
        <section className="invite-panel">
          {info && <p className="info-banner invite-feedback">{info}</p>}
          <div className="invite-section invite-section-bots">
            <h3 className="invite-section-title">{t("chat.inviteBotsTitle")}</h3>
            <p className="invite-section-hint">{t("chat.inviteBotsHint")}</p>
            <ul className="invite-list invite-bots-list">
              {RECOMMENDED_INVITE_BOTS.map((b) => {
                const name = botLabel(b.userID);
                const inGroup = groupMemberIds.has(b.userID);
                return (
                  <li key={b.userID} className="invite-bot-card">
                    <span className="invite-bot-card-main">
                      <span className="mention-avatar bot" aria-hidden>
                        {t("chat.ai")}
                      </span>
                      <span className="invite-bot-meta">
                        <strong>{name}</strong>
                        <span className="invite-bot-desc">
                          {t(`bots.${b.descriptionKey}`)}
                        </span>
                      </span>
                    </span>
                    {inGroup ? (
                      <span className="invite-status in-group">{t("chat.inGroup")}</span>
                    ) : (
                      <button
                        type="button"
                        className="btn-ghost invite-action"
                        onClick={() =>
                          onInviteUser({ userID: b.userID, nickname: name })
                        }
                        disabled={busy}
                      >
                        {busy ? t("chat.inviting") : t("chat.invite")}
                      </button>
                    )}
                  </li>
                );
              })}
            </ul>
          </div>
          <div className="invite-section invite-section-search">
            <h3 className="invite-section-title">{t("chat.inviteSearchTitle")}</h3>
            <div className="create-group-bar">
              <input
                value={inviteQuery}
                onChange={(e) => onInviteQuery(e.target.value)}
                placeholder={t("chat.inviteSearchPlaceholder")}
                onKeyDown={(e) => e.key === "Enter" && onSearchMembers()}
              />
              <button type="button" onClick={onSearchMembers} disabled={busy}>
                {t("chat.search")}
              </button>
            </div>
            <ul className="invite-list invite-search-list">
              {inviteResults.map((u) => {
                const name = u.nickname || u.userID;
                const inGroup = groupMemberIds.has(u.userID);
                return (
                  <li key={u.userID} className="invite-search-row">
                    <span>{name}</span>
                    {inGroup ? (
                      <span className="invite-status in-group">{t("chat.inGroup")}</span>
                    ) : (
                      <button
                        type="button"
                        className="btn-ghost invite-action"
                        onClick={() => onInviteUser(u)}
                        disabled={busy}
                      >
                        {busy ? t("chat.inviting") : t("chat.invite")}
                      </button>
                    )}
                  </li>
                );
              })}
            </ul>
          </div>
          <button type="button" className="btn-link block" onClick={onCopyInviteLink}>
            {linkCopied ? t("chat.inviteLinkCopied") : t("chat.copyInviteLink")}
          </button>
        </section>
      )}

      <div className="chat-body" ref={listRef} role="log" aria-live="polite" aria-relevant="additions">
        {historyState === "loading" && (
          <div className="history-skeleton" aria-busy="true" aria-label={t("chat.loadingHistory")}>
            {[1, 2, 3, 4].map((i) => (
              <div key={i} className={`skeleton-row ${i % 2 ? "mine" : ""}`}>
                <div className="skeleton-bubble" />
              </div>
            ))}
          </div>
        )}
        {historyState === "error" && (
          <p className="hint empty-hint">
            {t("chat.historyLoadFailed")}{" "}
            <button type="button" className="btn-link" onClick={onReloadHistory}>
              {t("chat.retry")}
            </button>
          </p>
        )}
        {historyState === "done" && messages.length === 0 && (
          <p className="hint empty-hint">{t("chat.emptyHint")}</p>
        )}
        {messages.map((m) => {
          if (m.system) {
            return (
              <p key={m.id} className="chat-system-msg">
                {m.text}
              </p>
            );
          }
          const label = m.isBot ? t("chat.assistantBadge") : m.from;
          return (
            <div
              key={m.id}
              className={`bubble-row ${m.mine ? "mine" : ""} ${m.isBot ? "bot" : ""}`}
            >
              {!m.mine && (
                <span className={`msg-avatar ${m.isBot ? "bot" : ""}`} aria-hidden>
                  {m.isBot ? t("chat.ai") : m.from.slice(0, 1)}
                </span>
              )}
              <div className="bubble-wrap">
                <div
                  className={`bubble ${m.status === "failed" ? "failed" : ""}`}
                  aria-label={`${m.mine ? t("chat.me") : label}：${m.text}`}
                >
                  {!m.mine && (
                    <span className="bubble-from">
                      {m.isBot ? (
                        <span className="badge-ai">{t("chat.assistantBadge")}</span>
                      ) : (
                        m.from
                      )}
                    </span>
                  )}
                  {m.text && <MarkdownMessage text={m.text} />}
                  {m.attachment && <FileCard attachment={m.attachment} />}
                  {m.status === "sending" && (
                    <span className="msg-status">{t("chat.sending")}</span>
                  )}
                  {m.status === "failed" && (
                    <button type="button" className="btn-link msg-retry" onClick={() => onRetry(m.id)}>
                      {t("chat.sendFailedRetry")}
                    </button>
                  )}
                </div>
              </div>
            </div>
          );
        })}
        {botTyping && (
          <p className="bot-typing" role="status">
            {t("chat.botTyping", { name: botTyping })}
          </p>
        )}
      </div>

      {error && <p className="error chat-error">{error}</p>}

      <footer className="chat-footer">
        <div className="composer-wrap">
          {mentionOpen && mentionMembers.length > 0 && (
            <ul className="mention-picker" role="listbox" aria-label={t("chat.mentionPicker")}>
              {mentionMembers.map((m) => (
                <li key={m.userID}>
                  <button
                    type="button"
                    role="option"
                    className="mention-item"
                    onClick={() => {
                      onPickMention(m);
                      inputRef.current?.focus();
                    }}
                  >
                    <span className={`mention-avatar ${m.isBot ? "bot" : ""}`}>
                      {m.isBot ? t("chat.ai") : m.nickname.slice(0, 1)}
                    </span>
                    <span>{m.nickname}</span>
                    {m.isBot && <span className="badge-ai">{t("chat.ai")}</span>}
                  </button>
                </li>
              ))}
            </ul>
          )}
          <input
            ref={inputRef}
            value={draft}
            onChange={(e) => onDraft(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && !e.shiftKey && canSend && onSend()}
            placeholder={t("chat.composerPlaceholder")}
            title={t("chat.composerHint")}
            aria-label={t("chat.composerAria")}
          />
        </div>
        <button
          type="button"
          className="btn-send"
          onClick={onSend}
          disabled={!canSend}
          aria-disabled={!canSend}
        >
          {t("chat.send")}
        </button>
      </footer>
    </main>
  );
}

export function mapMemberToMention(m: {
  userID: string;
  nickname?: string;
  nickName?: string;
}): MentionMember {
  const raw = m.nickname || m.nickName || m.userID;
  const isBot = isBotUserId(m.userID);
  return {
    userID: m.userID,
    nickname: isBot ? botLabel(m.userID, raw) : raw,
    isBot,
  };
}
