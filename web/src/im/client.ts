import {
  CbEvents,
  getSDK,
  LoginStatus,
  type CallbackEvent,
} from "@openim/client-sdk";
import { CONNECT_TIMEOUT_MS } from "../config/timeouts";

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

/** 启动恢复卡死时释放队列，避免阻塞手动登录 */
export function resetImAuthChain(): void {
  authChain = Promise.resolve();
}

function isLoginRepeatError(err: unknown): boolean {
  if (err && typeof err === "object") {
    const o = err as { errCode?: number };
    if (o.errCode === 10102) return true;
  }
  if (err instanceof Error && /10102|repeat|logged in/i.test(err.message)) return true;
  return false;
}

/** 将 SDK 退到 Logout（须在 runImAuth 内调用，或由 ensureLoggedOut 串行） */
export async function drainImSession(): Promise<void> {
  try {
    const res = await im.getLoginStatus();
    if (res.data === LoginStatus.Logout) return;
  } catch {
    return;
  }

  try {
    await im.logout();
  } catch {
    /* ignore */
  }

  for (let i = 0; i < 15; i++) {
    try {
      const res = await im.getLoginStatus();
      if (res.data === LoginStatus.Logout) return;
    } catch {
      return;
    }
    await new Promise((r) => setTimeout(r, 100));
  }

  try {
    await im.logout();
  } catch {
    /* ignore */
  }
}

/** 排队执行 drainImSession（登录页 reset、登出等） */
export function ensureLoggedOut(): Promise<void> {
  return runImAuth(() => drainImSession());
}

let appBootstrapPromise: Promise<void> | null = null;

/** 手动登录时放弃未完成的启动恢复，避免占满 runImAuth 队列 */
export function cancelAppBootstrap(): void {
  appBootstrapPromise = null;
}

/** 应用启动恢复会话（Strict Mode 下只执行一次） */
export function runAppBootstrap(fn: () => Promise<void>): Promise<void> {
  if (!appBootstrapPromise) {
    appBootstrapPromise = runImAuth(fn).finally(() => {
      appBootstrapPromise = null;
    });
  }
  return appBootstrapPromise;
}

export { CONNECT_TIMEOUT_MS, CONNECT_SAFETY_MS, REFRESH_SESSIONS_MS } from "../config/timeouts";

export function withTimeout<T>(promise: Promise<T>, ms: number, message: string): Promise<T> {
  return new Promise<T>((resolve, reject) => {
    const timer = window.setTimeout(() => reject(new Error(message)), ms);
    promise.then(
      (v) => {
        window.clearTimeout(timer);
        resolve(v);
      },
      (e) => {
        window.clearTimeout(timer);
        reject(e);
      },
    );
  });
}

export async function loginWithConnect(auth: {
  userID: string;
  token: string;
  wsAddr: string;
  apiAddr: string;
  onConnecting?: () => void;
  onConnected?: () => void;
  onFailed?: (msg: string) => void;
}): Promise<void> {
  const attempt = () =>
    withTimeout(
      new Promise<void>((resolve, reject) => {
      const onOk = () => {
        im.off(CbEvents.OnConnectSuccess, onOk);
        im.off(CbEvents.OnConnectFailed, onFail);
        auth.onConnected?.();
        resolve();
      };
      const onFail = ({ errMsg }: CallbackEvent<unknown>) => {
        im.off(CbEvents.OnConnectSuccess, onOk);
        im.off(CbEvents.OnConnectFailed, onFail);
        auth.onFailed?.(errMsg || "connect failed");
        reject(errMsg ? new Error(errMsg) : { errCode: 10000, errMsg: "connect failed" });
      };
      im.on(CbEvents.OnConnectSuccess, onOk);
      im.on(CbEvents.OnConnectFailed, onFail);
      auth.onConnecting?.();
      im.login({
        userID: auth.userID,
        token: auth.token,
        platformID: 5,
        wsAddr: auth.wsAddr,
        apiAddr: auth.apiAddr,
      }).catch(reject);
      }),
      CONNECT_TIMEOUT_MS,
      "IM connect timeout",
    );

  try {
    await attempt();
  } catch (e) {
    if (!isLoginRepeatError(e)) throw e;
    await drainImSession();
    await attempt();
  }
}
