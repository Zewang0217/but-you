export type ChatMsgStatus = "sending" | "sent" | "failed";

export type FileAttachment = {
  url: string;
  name: string;
  size?: number;
  ext?: string;
};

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
  attachment?: FileAttachment;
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
