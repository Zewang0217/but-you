import type { MessageItem } from "@openim/client-sdk";

export function messageText(m: MessageItem): string {
  if (m.atTextElem?.text) return m.atTextElem.text;
  if (m.textElem?.content) return m.textElem.content;
  if (m.fileElem) {
    return m.fileElem.fileName || "[文件]";
  }
  try {
    const parsed = JSON.parse(m.content) as { content?: string };
    if (typeof parsed.content === "string") return parsed.content;
  } catch {
    /* plain text */
  }
  return m.content || "";
}
