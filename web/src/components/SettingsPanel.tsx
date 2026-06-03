import { componentVersions } from "../config/versions";
import { AppearanceControls } from "./AppearanceControls";
import { useTranslation } from "../context/I18nProvider";
import { connStatusLabel, type ConnState } from "../lib/connLabel";
import type { LocalePreference } from "../locales/types";
import type { ThemePreference } from "../lib/theme";

type SettingsSection = "appearance" | "about" | "account";

type Props = {
  settingsSection: SettingsSection;
  themePref: ThemePreference;
  localePref: LocalePreference;
  account: string;
  userID: string;
  conn: ConnState;
  onSection: (s: SettingsSection) => void;
  onTheme: (p: ThemePreference) => void;
  onLocale: (p: LocalePreference) => void;
  onLogout: () => void;
};

export function SettingsPanel({
  settingsSection,
  themePref,
  localePref,
  account,
  userID,
  conn,
  onSection,
  onTheme,
  onLocale,
  onLogout,
}: Props) {
  const { t } = useTranslation();
  const connLabel = connStatusLabel(conn);
  const connClass =
    conn === "connected" ? "ok" : conn === "connecting" ? "warn" : conn === "failed" ? "err" : "";

  const navItems = [
    ["appearance", "settings.appearance"],
    ["about", "settings.about"],
    ["account", "settings.account"],
  ] as const;

  return (
    <div className="settings-layout">
      <aside className="settings-nav">
        <header className="settings-nav-head">
          <h1>{t("settings.title")}</h1>
        </header>
        <nav className="settings-nav-list" aria-label={t("settings.navAria")}>
          {navItems.map(([id, labelKey]) => (
            <button
              key={id}
              type="button"
              className={`settings-nav-item ${settingsSection === id ? "active" : ""}`}
              onClick={() => onSection(id)}
            >
              {t(labelKey)}
            </button>
          ))}
        </nav>
      </aside>
      <section className="settings-detail">
        <div className="settings-detail-inner">
          {settingsSection === "appearance" && (
            <article className="settings-card">
              <h2>{t("settings.appearanceTitle")}</h2>
              <p className="settings-card-desc">{t("settings.appearanceDesc")}</p>
              <AppearanceControls
                themePref={themePref}
                localePref={localePref}
                onTheme={onTheme}
                onLocale={onLocale}
              />
            </article>
          )}

          {settingsSection === "about" && (
            <article className="settings-card">
              <h2>{t("settings.about")}</h2>
              <dl className="settings-list">
                {componentVersions.map((c) => (
                  <div key={c.key} className="settings-row">
                    <dt>{t(c.key)}</dt>
                    <dd className="mono">{c.version}</dd>
                  </div>
                ))}
              </dl>
            </article>
          )}

          {settingsSection === "account" && (
            <article className="settings-card">
              <h2>{t("settings.account")}</h2>
              <dl className="settings-list">
                <div className="settings-row">
                  <dt>{t("settings.loginAccount")}</dt>
                  <dd>{account || t("settings.dash")}</dd>
                </div>
                <div className="settings-row">
                  <dt>{t("settings.userId")}</dt>
                  <dd className="mono">{userID || t("settings.dash")}</dd>
                </div>
                <div className="settings-row">
                  <dt>{t("settings.connection")}</dt>
                  <dd>
                    <span className={`conn-badge ${connClass}`}>
                      <span className="conn-dot" aria-hidden />
                      {connLabel}
                    </span>
                  </dd>
                </div>
              </dl>
              <div className="settings-card-actions">
                <button type="button" className="btn-danger-outline" onClick={onLogout}>
                  {t("settings.logout")}
                </button>
              </div>
            </article>
          )}
        </div>
      </section>
    </div>
  );
}
