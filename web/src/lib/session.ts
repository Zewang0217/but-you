export type StoredSession = {
  userID: string;
  imToken: string;
  chatToken: string;
  account: string;
  nickname?: string;
};

const STORAGE_KEY = "butyou_session";

export function saveSession(session: StoredSession): void {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(session));
}

export function loadSession(): StoredSession | null {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return null;
    const s = JSON.parse(raw) as StoredSession;
    if (s.userID && s.imToken) return s;
  } catch {
    /* ignore */
  }
  return null;
}

export function clearSession(): void {
  localStorage.removeItem(STORAGE_KEY);
}
