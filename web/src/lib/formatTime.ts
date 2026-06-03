import type { ResolvedLocale } from "../locales/types";

export function formatSessionTime(ts: number, locale: ResolvedLocale = "zh-CN"): string {
  if (!ts) return "";
  const d = new Date(ts);
  const now = new Date();
  const loc = locale === "zh-CN" ? "zh-CN" : "en-US";
  const isToday =
    d.getFullYear() === now.getFullYear() &&
    d.getMonth() === now.getMonth() &&
    d.getDate() === now.getDate();
  if (isToday) {
    return new Intl.DateTimeFormat(loc, { hour: "2-digit", minute: "2-digit" }).format(d);
  }
  if (d.getFullYear() === now.getFullYear()) {
    return new Intl.DateTimeFormat(loc, { month: "numeric", day: "numeric" }).format(d);
  }
  return new Intl.DateTimeFormat(loc, {
    year: "numeric",
    month: "numeric",
    day: "numeric",
  }).format(d);
}
