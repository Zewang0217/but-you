import { translate } from "./i18n";
import { messageText } from "../utils/messageText";
import type { MessageItem } from "@openim/client-sdk";

export function parseLatestMsgPreview(latestMsg: string | undefined): string {
  if (!latestMsg) return "";
  try {
    const parsed = JSON.parse(latestMsg) as MessageItem;
    const text = messageText(parsed);
    return text.slice(0, 80) || translate("session.messagePreview");
  } catch {
    return latestMsg.slice(0, 80);
  }
}
