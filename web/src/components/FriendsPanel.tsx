import { UserPlus } from "lucide-react";
import { useTranslation } from "../context/I18nProvider";
import { navAvatarLabel } from "./LoginScreen";
import type { ChatUser } from "../api/openimChat";
import type { FriendRow } from "../types/friend";

type Props = {
  friends: FriendRow[];
  friendSearch: string;
  showAddFriend: boolean;
  addFriendQuery: string;
  addFriendResults: ChatUser[];
  busy: boolean;
  info: string;
  error: string;
  onSearch: (v: string) => void;
  onShowAdd: (show: boolean) => void;
  onAddQuery: (v: string) => void;
  onSearchUsers: () => void;
  onSendRequest: (user: ChatUser) => void;
};

export function FriendsPanel({
  friends,
  friendSearch,
  showAddFriend,
  addFriendQuery,
  addFriendResults,
  busy,
  info,
  error,
  onSearch,
  onShowAdd,
  onAddQuery,
  onSearchUsers,
  onSendRequest,
}: Props) {
  const { t } = useTranslation();
  const q = friendSearch.trim().toLowerCase();
  const filtered = friends.filter((f) => {
    if (!q) return true;
    const name = f.remark || f.nickname || f.userID;
    return name.toLowerCase().includes(q) || f.userID.toLowerCase().includes(q);
  });

  return (
    <>
      <aside className="list-panel">
        <header className="list-head">
          <input
            className="search-input"
            value={friendSearch}
            onChange={(e) => onSearch(e.target.value)}
            placeholder={t("friends.search")}
          />
          <button
            type="button"
            className="icon-btn"
            title={t("friends.add")}
            aria-label={t("friends.add")}
            onClick={() => onShowAdd(true)}
          >
            <UserPlus size={18} strokeWidth={2} aria-hidden />
          </button>
        </header>
        {info && <p className="info-banner row list-panel-banner">{info}</p>}
        {showAddFriend && (
          <div className="create-group-bar">
            <input
              value={addFriendQuery}
              onChange={(e) => onAddQuery(e.target.value)}
              placeholder={t("friends.addPlaceholder")}
              onKeyDown={(e) => e.key === "Enter" && onSearchUsers()}
            />
            <button type="button" onClick={onSearchUsers} disabled={busy}>
              {t("friends.searchAction")}
            </button>
            <button type="button" className="btn-ghost" onClick={() => onShowAdd(false)}>
              {t("friends.cancel")}
            </button>
          </div>
        )}
        {showAddFriend && addFriendResults.length > 0 && (
          <ul className="add-friend-results">
            {addFriendResults.map((u) => (
              <li key={u.userID}>
                <span className="add-friend-name">{u.nickname || u.userID}</span>
                <button
                  type="button"
                  className="btn-ghost"
                  onClick={() => onSendRequest(u)}
                  disabled={busy}
                >
                  {t("friends.sendRequest")}
                </button>
              </li>
            ))}
          </ul>
        )}
        <ul className="session-list">
          {filtered.length === 0 && (
            <li className="session-empty">
              {friends.length === 0 ? t("friends.empty") : t("friends.emptyNoMatch")}
            </li>
          )}
          {filtered.map((f) => {
            const display = f.remark || f.nickname || f.userID;
            return (
              <li key={f.userID}>
                <button type="button" className="session-item">
                  <span className="session-avatar">{navAvatarLabel(display, f.userID)}</span>
                  <span className="session-text">
                    <span className="session-row-top">
                      <strong>{display}</strong>
                    </span>
                    <span className="session-row-bottom">
                      <span className="session-preview">{f.userID}</span>
                    </span>
                  </span>
                </button>
              </li>
            );
          })}
        </ul>
        {error && <p className="error list-error">{error}</p>}
      </aside>
      <main className="chat-panel">
        <div className="chat-empty">
          <p className="chat-empty-brand">ButYOU</p>
          <p className="empty-hint">{t("friends.pickFriend")}</p>
        </div>
      </main>
    </>
  );
}
