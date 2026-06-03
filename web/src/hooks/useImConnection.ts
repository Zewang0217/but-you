import { useEffect } from "react";
import { CbEvents } from "@openim/client-sdk";
import { getIM } from "../im/client";
import type { ConnState } from "../lib/connLabel";

/** 连接态仅在主壳展示时跟踪；token 失效始终监听 */
export function useImConnection(
  trackConn: boolean,
  setConn: (c: ConnState) => void,
  onTokenExpired?: () => void,
) {
  useEffect(() => {
    const im = getIM();
    const onExpired = () => {
      setConn("failed");
      onTokenExpired?.();
    };

    im.on(CbEvents.OnUserTokenExpired, onExpired);
    im.on(CbEvents.OnUserTokenInvalid, onExpired);

    return () => {
      im.off(CbEvents.OnUserTokenExpired, onExpired);
      im.off(CbEvents.OnUserTokenInvalid, onExpired);
    };
  }, [setConn, onTokenExpired]);

  useEffect(() => {
    if (!trackConn) return;
    const im = getIM();
    const onConnecting = () => setConn("connecting");
    const onSuccess = () => setConn("connected");
    const onFailed = () => setConn("failed");

    im.on(CbEvents.OnConnecting, onConnecting);
    im.on(CbEvents.OnConnectSuccess, onSuccess);
    im.on(CbEvents.OnConnectFailed, onFailed);

    return () => {
      im.off(CbEvents.OnConnecting, onConnecting);
      im.off(CbEvents.OnConnectSuccess, onSuccess);
      im.off(CbEvents.OnConnectFailed, onFailed);
    };
  }, [trackConn, setConn]);
}
