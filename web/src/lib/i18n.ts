import zhCN from "../locales/zh-CN";
import enUS from "../locales/en-US";
import type { LocaleMessages, LocalePreference, ResolvedLocale } from "../locales/types";

const STORAGE_KEY = "butyou_locale";

const catalogs: Record<ResolvedLocale, LocaleMessages> = {
  "zh-CN": zhCN,
  "en-US": enUS,
};

let resolvedLocale: ResolvedLocale = "zh-CN";

export function getLocalePreference(): LocalePreference {
  const v = localStorage.getItem(STORAGE_KEY);
  if (v === "zh-CN" || v === "en-US" || v === "auto") return v;
  return "zh-CN";
}

export function resolveLocale(pref: LocalePreference): ResolvedLocale {
  if (pref === "auto") {
    const lang = navigator.language.toLowerCase();
    return lang.startsWith("zh") ? "zh-CN" : "en-US";
  }
  return pref;
}

function getNested(obj: Record<string, unknown>, path: string): string | undefined {
  const val = path.split(".").reduce<unknown>((acc, key) => {
    if (acc && typeof acc === "object" && key in (acc as object)) {
      return (acc as Record<string, unknown>)[key];
    }
    return undefined;
  }, obj);
  return typeof val === "string" ? val : undefined;
}

export function translate(
  key: string,
  params?: Record<string, string | number>,
  locale: ResolvedLocale = resolvedLocale,
): string {
  let str =
    getNested(catalogs[locale] as unknown as Record<string, unknown>, key) ??
    getNested(catalogs["zh-CN"] as unknown as Record<string, unknown>, key) ??
    key;
  if (params) {
    for (const [k, v] of Object.entries(params)) {
      str = str.split(`{${k}}`).join(String(v));
    }
  }
  return str;
}

export function applyLocale(pref: LocalePreference): ResolvedLocale {
  const resolved = resolveLocale(pref);
  resolvedLocale = resolved;
  document.documentElement.lang = resolved === "zh-CN" ? "zh-CN" : "en-US";
  document.documentElement.dataset.locale = resolved;
  document.documentElement.dataset.localePref = pref;
  return resolved;
}

export function setLocalePreference(pref: LocalePreference): ResolvedLocale {
  localStorage.setItem(STORAGE_KEY, pref);
  return applyLocale(pref);
}

export function getResolvedLocale(): ResolvedLocale {
  return resolvedLocale;
}

export function initLocale(): () => void {
  const pref = getLocalePreference();
  applyLocale(pref);
  if (pref !== "auto") return () => {};

  const onChange = () => applyLocale("auto");
  window.addEventListener("languagechange", onChange);
  return () => window.removeEventListener("languagechange", onChange);
}

export type TranslateParams = Record<string, string | number>;

export type TranslateFn = (key: string, params?: TranslateParams) => string;

export function createTranslator(locale?: ResolvedLocale): TranslateFn {
  return (key, params) => translate(key, params, locale ?? resolvedLocale);
}
