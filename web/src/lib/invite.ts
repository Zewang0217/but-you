const INVITE_STORAGE_KEY = "butyou_pending_invite";

export type PendingInvite = {
  groupID: string;
  groupName?: string;
};

export function captureInviteFromUrl(): PendingInvite | null {
  const params = new URLSearchParams(window.location.search);
  const groupID = params.get("invite");
  if (!groupID) return null;

  const invite: PendingInvite = {
    groupID,
    groupName: params.get("gn") ?? undefined,
  };
  sessionStorage.setItem(INVITE_STORAGE_KEY, JSON.stringify(invite));
  window.history.replaceState({}, "", window.location.pathname);
  return invite;
}

export function getPendingInvite(): PendingInvite | null {
  const raw = sessionStorage.getItem(INVITE_STORAGE_KEY);
  if (!raw) return null;
  try {
    return JSON.parse(raw) as PendingInvite;
  } catch {
    return null;
  }
}

export function clearPendingInvite(): void {
  sessionStorage.removeItem(INVITE_STORAGE_KEY);
}

export function buildInviteLink(groupID: string, groupName?: string): string {
  const url = new URL(window.location.origin + window.location.pathname);
  url.searchParams.set("invite", groupID);
  if (groupName) url.searchParams.set("gn", groupName);
  return url.toString();
}
