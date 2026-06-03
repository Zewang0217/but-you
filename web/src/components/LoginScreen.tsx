import type { ReactNode } from "react";
import { avatarInitial } from "../lib/avatar";
import { LoginAppearanceMenu } from "./LoginAppearanceMenu";
import { BrandLogo } from "./BrandLogo";
import { getAppVersionLabel } from "../config/versions";
import { useTranslation } from "../context/I18nProvider";
import type { SsoConfig } from "../api/auth";
import type { PendingInvite } from "../lib/invite";
import type { LocalePreference } from "../locales/types";
import type { ThemePreference } from "../lib/theme";

type Props = {
  account: string;
  password: string;
  busy: boolean;
  booting: boolean;
  error: string;
  pending: PendingInvite | null;
  ssoConfig: SsoConfig | null;
  themePref: ThemePreference;
  localePref: LocalePreference;
  onAccount: (v: string) => void;
  onPassword: (v: string) => void;
  onTheme: (p: ThemePreference) => void;
  onLocale: (p: LocalePreference) => void;
  onLogin: () => void;
};

function LoginChrome({
  themePref,
  localePref,
  onTheme,
  onLocale,
  children,
}: Pick<Props, "themePref" | "localePref" | "onTheme" | "onLocale"> & {
  children: ReactNode;
}) {
  const { t } = useTranslation();
  return (
    <div className="app">
      <header className="header">
        <div className="header-start">
          <div className="header-brand">
            <BrandLogo size={28} />
            <h1>ButYOU</h1>
          </div>
          <span className="badge">{t("brand.badge")}</span>
        </div>
        <LoginAppearanceMenu
          themePref={themePref}
          localePref={localePref}
          onTheme={onTheme}
          onLocale={onLocale}
        />
      </header>
      {children}
    </div>
  );
}

export function LoginScreen({
  account,
  password,
  busy,
  booting,
  error,
  pending,
  ssoConfig,
  themePref,
  localePref,
  onAccount,
  onPassword,
  onTheme,
  onLocale,
  onLogin,
}: Props) {
  const { t } = useTranslation();

  if (booting) {
    return (
      <LoginChrome
        themePref={themePref}
        localePref={localePref}
        onTheme={onTheme}
        onLocale={onLocale}
      >
        <main className="login-main">
          <p className="hint">{t("login.restoring")}</p>
        </main>
      </LoginChrome>
    );
  }

  return (
    <LoginChrome
      themePref={themePref}
      localePref={localePref}
      onTheme={onTheme}
      onLocale={onLocale}
    >
      <main className="login-main">
        <section
          className="login-card"
          onKeyDown={(e) => {
            if (e.key === "Enter" && !busy && !booting) {
              e.preventDefault();
              onLogin();
            }
          }}
        >
          <h2>{t("login.title")}</h2>
          <p className="hint">{t("login.hint")}</p>
          {pending && (
            <p className="info-banner">
              {t("login.invitePending", {
                name: pending.groupName || t("login.defaultGroup"),
              })}
            </p>
          )}
          <label className="field">
            <span>{t("login.account")}</span>
            <input
              value={account}
              onChange={(e) => onAccount(e.target.value)}
              placeholder={t("login.phonePlaceholder")}
              autoComplete="username"
            />
          </label>
          <label className="field">
            <span>{t("login.password")}</span>
            <input
              type="password"
              value={password}
              onChange={(e) => onPassword(e.target.value)}
              autoComplete="current-password"
            />
          </label>
          <div className="actions">
            <button type="button" className="btn-primary" onClick={onLogin} disabled={busy || booting}>
              {busy ? t("login.loggingIn") : t("login.submit")}
            </button>
          </div>
          {ssoConfig?.loginUrl && (
            <>
              <p className="login-divider">{t("login.or")}</p>
              <button
                type="button"
                className="btn-secondary btn-primary"
                disabled={busy}
                onClick={() => {
                  window.location.href = ssoConfig.loginUrl!;
                }}
              >
                {t("login.ssoLogin", { provider: ssoConfig.providerLabel ?? "SSO" })}
              </button>
            </>
          )}
          {error && <p className="error">{error}</p>}
        </section>
        <p className="login-version" aria-label={t("login.versionAria")}>
          {getAppVersionLabel()}
        </p>
      </main>
    </LoginChrome>
  );
}

export function navAvatarLabel(nickname: string, account: string): string {
  const name = nickname.trim() || account.trim();
  return avatarInitial(name);
}
