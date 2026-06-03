import {
  createContext,
  useCallback,
  useContext,
  useMemo,
  useState,
  type ReactNode,
} from "react";
import {
  applyLocale,
  createTranslator,
  getLocalePreference,
  setLocalePreference,
  type TranslateFn,
} from "../lib/i18n";
import type { LocalePreference, ResolvedLocale } from "../locales/types";

type I18nContextValue = {
  t: TranslateFn;
  locale: ResolvedLocale;
  localePref: LocalePreference;
  setLocalePref: (pref: LocalePreference) => void;
};

const I18nContext = createContext<I18nContextValue | null>(null);

export function I18nProvider({ children }: { children: ReactNode }) {
  const [localePref, setLocalePrefState] = useState<LocalePreference>(() => getLocalePreference());
  const [locale, setLocale] = useState<ResolvedLocale>(() => applyLocale(getLocalePreference()));

  const setLocalePref = useCallback((pref: LocalePreference) => {
    setLocalePrefState(pref);
    setLocale(setLocalePreference(pref));
  }, []);

  const t = useMemo(() => createTranslator(locale), [locale]);

  const value = useMemo(
    () => ({ t, locale, localePref, setLocalePref }),
    [t, locale, localePref, setLocalePref],
  );

  return <I18nContext.Provider value={value}>{children}</I18nContext.Provider>;
}

export function useTranslation(): I18nContextValue {
  const ctx = useContext(I18nContext);
  if (!ctx) throw new Error("useTranslation must be used within I18nProvider");
  return ctx;
}
