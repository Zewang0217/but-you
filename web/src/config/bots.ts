import { translate } from "../lib/i18n";

/** 与 workspace/bots 下 agent.json 的 openim_user_id 对齐 */
export const BOT_USER_IDS = new Set(["bot_assistant", "bot_scribe"]);

const BOT_LABEL_KEYS: Record<string, string> = {
  bot_assistant: "bots.assistant",
  bot_scribe: "bots.scribe",
};

export function isBotUserId(userId: string | undefined): boolean {
  return !!userId && BOT_USER_IDS.has(userId);
}

export function botLabel(userId: string, nickname?: string): string {
  const key = BOT_LABEL_KEYS[userId];
  if (key) return translate(key);
  return nickname || translate("bots.fallback");
}

/** 消息文本是否 @ 了任一 Bot */
export function messageMentionsBot(text: string): boolean {
  const lower = text.toLowerCase();
  for (const id of BOT_USER_IDS) {
    if (lower.includes(`@${id.toLowerCase()}`)) return true;
  }
  return lower.includes("@bot_assistant") || lower.includes("@助手");
}
