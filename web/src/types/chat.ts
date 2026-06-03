export type ChatMsgStatus = "sending" | "sent" | "failed";

export type ChatMsg = {
  id: string;
  from: string;
  text: string;
  sendID?: string;
  mine?: boolean;
  isBot?: boolean;
  status?: ChatMsgStatus;
  retryText?: string;
  system?: boolean;
};

export type HistoryState = "idle" | "loading" | "done" | "error";

export type SessionRow = {
  groupID: string;
  groupName?: string;
  memberCount?: number;
  ownerUserID?: string;
  preview?: string;
  lastTime?: number;
  unreadCount?: number;
};
