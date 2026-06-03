import { translate } from "../lib/i18n";

export type ConnState = "idle" | "connecting" | "connected" | "failed";

export function connBannerText(conn: ConnState): string | null {
  switch (conn) {
    case "connecting":
      return translate("conn.connectingBanner");
    case "failed":
      return translate("conn.reconnectBanner");
    default:
      return null;
  }
}

export function connStatusLabel(conn: ConnState): string {
  switch (conn) {
    case "connected":
      return translate("conn.connected");
    case "connecting":
      return translate("conn.connecting");
    case "failed":
      return translate("conn.failed");
    default:
      return translate("conn.idle");
  }
}
