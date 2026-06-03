import { translate } from "../lib/i18n";

const AUTH_BASE = import.meta.env.VITE_AUTH_API_URL ?? "/api";

export type SsoConfig = {
  enabled: boolean;
  providerLabel?: string;
  loginUrl?: string;
};

export type SsoSession = {
  userID: string;
  imToken: string;
};

export async function fetchSsoConfig(): Promise<SsoConfig | null> {
  try {
    const res = await fetch(`${AUTH_BASE}/auth/sso/config`);
    if (!res.ok) return null;
    const data = (await res.json()) as SsoConfig;
    return data.enabled && data.loginUrl ? data : null;
  } catch {
    return null;
  }
}

export async function consumeSsoSession(sessionId: string): Promise<SsoSession> {
  const res = await fetch(`${AUTH_BASE}/auth/sso/session/${encodeURIComponent(sessionId)}`);
  if (!res.ok) {
    throw new Error(translate("errors.ssoSessionExpired"));
  }
  return res.json() as Promise<SsoSession>;
}

export function mapSsoError(code: string | null): string {
  switch (code) {
    case "invalid_state":
      return translate("errors.ssoInvalidState");
    case "token_exchange_failed":
      return translate("errors.ssoTokenExchange");
    case "no_access_token":
      return translate("errors.ssoNoToken");
    case "no_user_identity":
      return translate("errors.ssoUserinfoFailed");
    case "openim_provision":
      return translate("errors.operationFailed");
    default:
      return translate("errors.ssoUnknown");
  }
}
