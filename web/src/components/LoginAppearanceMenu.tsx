import { useEffect, useId, useRef, useState } from "react";
import type { ReactNode } from "react";
import { useTranslation } from "../context/I18nProvider";
import type { LocalePreference } from "../locales/types";
import type { ThemePreference } from "../lib/theme";

type Props = {
  themePref: ThemePreference;
  localePref: LocalePreference;
  onTheme: (p: ThemePreference) => void;
  onLocale: (p: LocalePreference) => void;
};

const ICON = {
  viewBox: "0 0 24 24",
  width: 18,
  height: 18,
  fill: "none" as const,
  stroke: "currentColor",
  strokeWidth: 1.75,
  strokeLinecap: "round" as const,
  strokeLinejoin: "round" as const,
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

function ThemeIcon({ pref }: { pref: ThemePreference }) {
  if (pref === "light") {
    return (
      <svg {...ICON} aria-hidden>
        <circle cx="12" cy="12" r="4" />
        <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41" />
      </svg>
    );
  }
  if (pref === "auto") {
    return (
      <svg {...ICON} aria-hidden>
        <rect x="3" y="4" width="18" height="12" rx="2" />
        <path d="M8 20h8" />
      </svg>
    );
  }
  return (
    <svg {...ICON} aria-hidden>
      <path d="M21 14.5A8.5 8.5 0 0 1 10 4.5 8.5 8.5 0 1 0 21 14.5z" />
    </svg>
  );
}

function GlobeIcon() {
  return (
    <svg {...ICON} aria-hidden>
      <circle cx="12" cy="12" r="9" />
      <path d="M3 12h18M12 3c2.5 2.8 2.5 14.2 0 18M12 3c-2.5 2.8-2.5 14.2 0 18" />
    </svg>
  );
}

type MenuProps<T extends string> = {
  id: string;
  label: string;
  open: boolean;
  onToggle: () => void;
  onClose: () => void;
  trigger: ReactNode;
  options: readonly (readonly [T, string])[];
  value: T;
  onPick: (v: T) => void;
};

function PrefMenu<T extends string>({
  id,
  label,
  open,
  onToggle,
  onClose,
  trigger,
  options,
  value,
  onPick,
}: MenuProps<T>) {
  const { t } = useTranslation();
  const rootRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    const onDoc = (e: MouseEvent) => {
      if (!rootRef.current?.contains(e.target as Node)) onClose();
    };
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("mousedown", onDoc);
    document.addEventListener("keydown", onKey);
    return () => {
      document.removeEventListener("mousedown", onDoc);
      document.removeEventListener("keydown", onKey);
    };
  }, [open, onClose]);

  return (
    <div className="login-tool" ref={rootRef}>
      <button
        type="button"
        id={`${id}-trigger`}
        className="login-tool-btn"
        aria-label={label}
        aria-haspopup="menu"
        aria-expanded={open}
        aria-controls={`${id}-menu`}
        onClick={onToggle}
      >
        {trigger}
      </button>
      {open && (
        <ul className="login-menu" id={`${id}-menu`} role="menu" aria-labelledby={`${id}-trigger`}>
          {options.map(([opt, labelKey]) => (
            <li key={opt} role="none">
              <button
                type="button"
                role="menuitemradio"
                aria-checked={value === opt}
                className={`login-menu-item ${value === opt ? "active" : ""}`}
                onClick={() => {
                  onPick(opt);
                  onClose();
                }}
              >
                <span>{t(labelKey)}</span>
                {value === opt && (
                  <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden>
                    <path
                      d="M5 12l4 4L19 6"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="2"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                    />
                  </svg>
                )}
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

export function LoginAppearanceMenu({ themePref, localePref, onTheme, onLocale }: Props) {
  const { t } = useTranslation();
  const uid = useId().replace(/:/g, "");
  const [openMenu, setOpenMenu] = useState<"theme" | "locale" | null>(null);

  return (
    <div className="login-toolbar" role="group" aria-label={t("settings.appearance")}>
      <PrefMenu
        id={`theme-${uid}`}
        label={t("settings.themeAria")}
        open={openMenu === "theme"}
        onToggle={() => setOpenMenu((m) => (m === "theme" ? null : "theme"))}
        onClose={() => setOpenMenu(null)}
        trigger={<ThemeIcon pref={themePref} />}
        options={THEME_OPTIONS}
        value={themePref}
        onPick={onTheme}
      />
      <PrefMenu
        id={`locale-${uid}`}
        label={t("settings.languageAria")}
        open={openMenu === "locale"}
        onToggle={() => setOpenMenu((m) => (m === "locale" ? null : "locale"))}
        onClose={() => setOpenMenu(null)}
        trigger={<GlobeIcon />}
        options={LOCALE_OPTIONS}
        value={localePref}
        onPick={onLocale}
      />
    </div>
  );
}
