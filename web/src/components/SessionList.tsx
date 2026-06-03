import { formatSessionTime } from "../lib/formatTime";
import { useTranslation } from "../context/I18nProvider";
import type { SessionRow } from "../types/chat";

type Props = {
  sessions: SessionRow[];
  activeGroupId: string | null;
  sessionSearch: string;
  info: string;
  error: string;
  showCreateGroup: boolean;
  newGroupName: string;
  busy: boolean;
  onSearch: (v: string) => void;
  onOpen: (row: SessionRow) => void;
  onShowCreate: (show: boolean) => void;
  onNewGroupName: (v: string) => void;
  onCreateGroup: () => void;
};

export function SessionList({
  sessions,
  activeGroupId,
  sessionSearch,
  info,
  error,
  showCreateGroup,
  newGroupName,
  busy,
  onSearch,
  onOpen,
  onShowCreate,
  onNewGroupName,
  onCreateGroup,
}: Props) {
  const { t, locale } = useTranslation();
  const q = sessionSearch.trim().toLowerCase();
  const filtered = sessions.filter((s) =>
    !q ? true : (s.groupName || "").toLowerCase().includes(q),
  );

  return (
    <aside className="list-panel">
      <header className="list-head">
        <input
          className="search-input"
          value={sessionSearch}
          onChange={(e) => onSearch(e.target.value)}
          placeholder={t("session.search")}
        />
        <button
          type="button"
          className="icon-btn"
          title={t("session.createGroup")}
          aria-label={t("session.createGroup")}
          onClick={() => onShowCreate(true)}
        >
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden>
            <path
              d="M12 5v14M5 12h14"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
            />
          </svg>
        </button>
      </header>
      {info && <p className="info-banner row">{info}</p>}
      {showCreateGroup && (
        <div className="create-group-bar">
          <input
            value={newGroupName}
            onChange={(e) => onNewGroupName(e.target.value)}
            placeholder={t("session.groupNamePlaceholder")}
            onKeyDown={(e) => e.key === "Enter" && onCreateGroup()}
          />
          <button type="button" onClick={onCreateGroup} disabled={busy}>
            {t("session.create")}
          </button>
          <button type="button" className="btn-ghost" onClick={() => onShowCreate(false)}>
            {t("session.cancel")}
          </button>
        </div>
      )}
      <ul className="session-list">
        {filtered.length === 0 && (
          <li className="session-empty">
            {sessions.length === 0 ? t("session.emptyNoGroups") : t("session.emptyNoMatch")}
          </li>
        )}
        {filtered.map((g) => (
          <li key={g.groupID}>
            <button
              type="button"
              className={`session-item ${activeGroupId === g.groupID ? "active" : ""}`}
              onClick={() => onOpen(g)}
            >
              <span className="session-avatar">
                {(g.groupName || t("session.groupFallback")).slice(0, 1)}
              </span>
              <span className="session-text">
                <span className="session-row-top">
                  <strong>{g.groupName || t("session.unnamedGroup")}</strong>
                  {g.lastTime ? (
                    <time className="session-time" dateTime={new Date(g.lastTime).toISOString()}>
                      {formatSessionTime(g.lastTime, locale)}
                    </time>
                  ) : null}
                </span>
                <span className="session-row-bottom">
                  <span className="session-preview">
                    {g.preview || t("session.memberCount", { count: g.memberCount ?? 0 })}
                  </span>
                  {(g.unreadCount ?? 0) > 0 && (
                    <span
                      className="session-unread"
                      aria-label={t("session.unread", { count: g.unreadCount! })}
                    >
                      {g.unreadCount! > 99 ? "99+" : g.unreadCount}
                    </span>
                  )}
                </span>
              </span>
            </button>
          </li>
        ))}
      </ul>
      {error && !activeGroupId && <p className="error list-error">{error}</p>}
    </aside>
  );
}
