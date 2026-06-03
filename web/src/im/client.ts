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

/** 串行化 login/logout，避免 10102 LoginRepeatError */
let authChain: Promise<void> = Promise.resolve();

export function getIM(): IMClient {
  return im;
}

export function runImAuth<T>(fn: () => Promise<T>): Promise<T> {
  const run = authChain.then(() => fn());
  authChain = run.then(
    () => undefined,
    () => undefined,
  );
  return run;
}

/** 退出至 Logout 态；Logging / Logged 均先 logout */
export async function ensureLoggedOut(): Promise<void> {
  try {
    const res = await im.getLoginStatus();
    if (res.data === LoginStatus.Logout) return;
  } catch {
    /* 继续尝试 logout */
  }

  try {
    await im.logout();
  } catch {
    /* ignore */
  }

  for (let i = 0; i < 30; i++) {
    try {
      const res = await im.getLoginStatus();
      if (res.data === LoginStatus.Logout) return;
    } catch {
      return;
    }
    await new Promise((r) => setTimeout(r, 100));
  }
}
