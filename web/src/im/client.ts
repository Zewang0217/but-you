import {
  CbEvents,
  getSDK,
  LoginStatus,
  type CallbackEvent,
} from "@openim/client-sdk";

export type IMClient = ReturnType<typeof getSDK> & {
  on<E extends CbEvents>(event: E, fn: (data: CallbackEvent<unknown>) => void): void;
  off<E extends CbEvents>(event: E, fn: (data: CallbackEvent<unknown>) => void): void;
};

const im = getSDK() as IMClient;

export function getIM(): IMClient {
  return im;
}

/** 避免重复 login 导致 10102 */
export async function ensureLoggedOut(): Promise<void> {
  try {
    const res = await im.getLoginStatus();
    if (res.data === LoginStatus.Logged) {
      await im.logout();
    }
  } catch {
    /* 未登录 */
  }
}
