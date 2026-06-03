import { MessageCircle, Settings, Users } from "lucide-react";
import type { NavTab } from "../types/nav";
import { useTranslation } from "../context/I18nProvider";
import { navAvatarLabel } from "./LoginScreen";

type Props = {
  navTab: NavTab;
  account: string;
  nickname: string;
  onNav: (tab: NavTab) => void;
};

const NAV_ICON_PROPS = {
  size: 22,
  strokeWidth: 1.75,
  "aria-hidden": true as const,
};

export function ShellNav({ navTab, account, nickname, onNav }: Props) {
  const { t } = useTranslation();
  const label = navAvatarLabel(nickname, account);
  return (
    <nav className="nav-rail" aria-label={t("nav.railAria")}>
      <div className="nav-avatar" title={nickname || account}>
        {label}
      </div>
      <button
        type="button"
        className={`nav-btn ${navTab === "chat" ? "active" : ""}`}
        title={t("nav.chat")}
        aria-label={t("nav.chat")}
        onClick={() => onNav("chat")}
      >
        <MessageCircle {...NAV_ICON_PROPS} />
      </button>
      <button
        type="button"
        className={`nav-btn ${navTab === "friends" ? "active" : ""}`}
        title={t("nav.friends")}
        aria-label={t("nav.friends")}
        onClick={() => onNav("friends")}
      >
        <Users {...NAV_ICON_PROPS} />
      </button>
      <div className="nav-spacer" />
      <button
        type="button"
        className={`nav-btn ${navTab === "settings" ? "active" : ""}`}
        title={t("nav.settings")}
        aria-label={t("nav.settings")}
        onClick={() => onNav("settings")}
      >
        <Settings {...NAV_ICON_PROPS} />
      </button>
    </nav>
  );
}
