import { translate } from "./i18n";

const CHAT_CODES = {
  20001: "errors.wrongPassword",
  20004: "errors.alreadyRegistered",
} as const;

const SDK_CODES = {
  10000: "errors.imUnavailable",
  10102: "errors.loginStateError",
} as const;

/** 重复邀请 / 已在群（OpenIM 常返回 mongo insert many 等文案） */
export function isDuplicateGroupMemberError(err: unknown): boolean {
  const text = errorText(err).toLowerCase();
  if (!text) return false;
  return (
    text.includes("mongo insert") ||
    text.includes("already") ||
    text.includes("duplicate") ||
    text.includes("已在") ||
    text.includes("重复")
  );
}

function errorText(err: unknown): string {
  if (err && typeof err === "object") {
    const o = err as { errMsg?: string; message?: string };
    return o.errMsg ?? o.message ?? "";
  }
  if (err instanceof Error) return err.message;
  return String(err ?? "");
}

export function formatImError(err: unknown): string {
  if (err && typeof err === "object") {
    const o = err as { errCode?: number; errMsg?: string; message?: string };
    if (typeof o.errCode === "number") {
      const chatKey = CHAT_CODES[o.errCode as keyof typeof CHAT_CODES];
      const sdkKey = SDK_CODES[o.errCode as keyof typeof SDK_CODES];
      if (chatKey) return translate(chatKey);
      if (sdkKey) return translate(sdkKey);
      return o.errMsg ?? o.message ?? translate("errors.operationFailed");
    }
    if (o.errMsg) return o.errMsg;
    if (o.message) return o.message;
  }
  if (err instanceof Error) {
    const msg = err.message;
    if (msg === "AccountAlreadyRegister") return translate("errors.alreadyRegistered");
    if (msg === "PasswordError") return translate("errors.wrongPassword");
    return msg;
  }
  return translate("errors.operationFailed");
}
