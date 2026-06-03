import { translate } from "../lib/i18n";

/** 与 workspace/bots/chat-assistant/agent.json 的 openim_user_id 对齐 */
export const BOT_USER_ID = "bot";

export const BOT_USER_IDS = new Set([BOT_USER_ID]);

/** 邀请面板展示的在线 Bot（OpenIM 已注册、可直邀入群） */
export type RecommendedInviteBot = {
  userID: string;
  /** i18n key under bots.* */
  descriptionKey: string;
};

export const RECOMMENDED_INVITE_BOTS: RecommendedInviteBot[] = [
  { userID: BOT_USER_ID, descriptionKey: "inviteAssistantDesc" },
];

export function isBotUserId(userId: string | undefined): boolean {
  return userId === BOT_USER_ID;
}

export function botLabel(_userId: string, nickname?: string): string {
  return nickname || translate("bots.label");
}

/** 消息文本是否 @ 了 Bot */
export function messageMentionsBot(text: string): boolean {
  const lower = text.toLowerCase();
  return lower.includes("@bot") || lower.includes("@助手");
}
