import { useTranslation } from "../context/I18nProvider";
import type { LocalePreference } from "../locales/types";
import type { ThemePreference } from "../lib/theme";

type Props = {
  themePref: ThemePreference;
  localePref: LocalePreference;
  onTheme: (p: ThemePreference) => void;
  onLocale: (p: LocalePreference) => void;
};

const THEME_OPTIONS = [
  ["dark", "settings.themeDark"],
  ["light", "settings.themeLight"],
  ["auto", "settings.themeAuto"],
] as const;

const LOCALE_OPTIONS = [
  ["zh-CN", "settings.langZh"],
  ["en-US", "settings.langEn"],
  ["auto", "settings.langAuto"],
] as const;

export function AppearanceControls({
  themePref,
  localePref,
  onTheme,
  onLocale,
}: Props) {
  const { t } = useTranslation();

  return (
    <div className="appearance-controls">
      <p className="settings-sub-label">{t("settings.themeAria")}</p>
      <div
        className="theme-segment"
        role="radiogroup"
        aria-label={t("settings.themeAria")}
      >
        {THEME_OPTIONS.map(([value, labelKey]) => (
          <button
            key={value}
            type="button"
            role="radio"
            aria-checked={themePref === value}
            className={`theme-segment-btn ${themePref === value ? "active" : ""}`}
            onClick={() => onTheme(value)}
          >
            {t(labelKey)}
          </button>
        ))}
      </div>
      <p className="settings-sub-label">{t("settings.languageAria")}</p>
      <div
        className="theme-segment locale-segment"
        role="radiogroup"
        aria-label={t("settings.languageAria")}
      >
        {LOCALE_OPTIONS.map(([value, labelKey]) => (
          <button
            key={value}
            type="button"
            role="radio"
            aria-checked={localePref === value}
            className={`theme-segment-btn ${localePref === value ? "active" : ""}`}
            onClick={() => onLocale(value)}
          >
            {t(labelKey)}
          </button>
        ))}
      </div>
    </div>
  );
}
