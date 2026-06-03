import type { MentionMember } from "../components/ChatPanel";
import { BOT_USER_ID, messageMentionsBot } from "../config/bots";

/** 从待发文本解析 @ 的 userID（含 @bot、@成员 ID） */
export function parseAtUserIds(text: string, members: MentionMember[]): string[] {
  const ids = new Set<string>();
  if (messageMentionsBot(text)) ids.add(BOT_USER_ID);
  for (const m of members) {
    if (text.includes(`@${m.userID}`)) ids.add(m.userID);
  }
  return [...ids];
}
