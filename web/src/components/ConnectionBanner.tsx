import { connBannerText, type ConnState } from "../lib/connLabel";
import { useTranslation } from "../context/I18nProvider";

type Props = {
  conn: ConnState;
};

export function ConnectionBanner({ conn }: Props) {
  useTranslation();
  const text = connBannerText(conn);
  if (!text) return null;
  return (
    <div className="conn-banner" role="status">
      {text}
    </div>
  );
}
