export type ThemePreference = "dark" | "light" | "auto";

const STORAGE_KEY = "butyou_theme";

export function getThemePreference(): ThemePreference {
  const v = localStorage.getItem(STORAGE_KEY);
  if (v === "dark" || v === "light" || v === "auto") return v;
  return "dark";
}

export function resolveTheme(pref: ThemePreference): "dark" | "light" {
  if (pref === "auto") {
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  return pref;
}

export function applyTheme(pref: ThemePreference): void {
  const resolved = resolveTheme(pref);
  document.documentElement.dataset.theme = resolved;
  document.documentElement.dataset.themePref = pref;
}

export function setThemePreference(pref: ThemePreference): void {
  localStorage.setItem(STORAGE_KEY, pref);
  applyTheme(pref);
}

export function initTheme(): () => void {
  const pref = getThemePreference();
  applyTheme(pref);
  if (pref !== "auto") return () => {};

  const mq = window.matchMedia("(prefers-color-scheme: dark)");
  const onChange = () => applyTheme("auto");
  mq.addEventListener("change", onChange);
  return () => mq.removeEventListener("change", onChange);
}
