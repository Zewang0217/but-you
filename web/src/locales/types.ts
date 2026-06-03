export type LocalePreference = "zh-CN" | "en-US" | "auto";
export type ResolvedLocale = "zh-CN" | "en-US";

type MessageTree = { readonly [key: string]: string | MessageTree };
export type LocaleMessages = MessageTree;
