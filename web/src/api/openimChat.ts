import { formatImError } from "../lib/imErrors";
import { translate } from "../lib/i18n";

import { CHAT_FETCH_MS } from "../config/timeouts";

const CHAT_API =
  import.meta.env.VITE_OPENIM_CHAT_URL ?? "http://127.0.0.1:10008";

type ChatResp<T> = {
  errCode: number;
  errMsg: string;
  errDlt?: string;
  data: T;
};

export type ChatAuth = {
  userID: string;
  imToken: string;
  chatToken: string;
};

export type ChatUser = {
  userID: string;
  nickname: string;
  phoneNumber?: string;
  faceURL?: string;
};

async function post<T>(
  path: string,
  body: unknown,
  chatToken?: string,
): Promise<T> {
  let json: ChatResp<T>;
  try {
    const headers: Record<string, string> = {
      "Content-Type": "application/json",
      operationID: `butyou-${Date.now()}`,
    };
    if (chatToken) headers.token = chatToken;

    const ctrl = new AbortController();
    const timer = window.setTimeout(() => ctrl.abort(), CHAT_FETCH_MS);
    try {
      const res = await fetch(`${CHAT_API}${path}`, {
        method: "POST",
        headers,
        body: JSON.stringify(body),
        signal: ctrl.signal,
      });
      json = (await res.json()) as ChatResp<T>;
    } finally {
      window.clearTimeout(timer);
    }
  } catch (e) {
    if (e instanceof Error && e.name === "AbortError") {
      throw new Error(translate("errors.chatTimeout"));
    }
    throw new Error(translate("errors.chatUnavailable"));
  }
  if (json.errCode !== 0) {
    throw { errCode: json.errCode, errMsg: json.errMsg, errDlt: json.errDlt };
  }
  return json.data;
}

export async function searchUsers(
  keyword: string,
  chatToken: string,
): Promise<ChatUser[]> {
  const data = await post<{ total: number; users: ChatUser[] }>(
    "/user/search/full",
    {
      keyword: keyword.trim(),
      pagination: { pageNumber: 1, showNumber: 20 },
    },
    chatToken,
  );
  return data.users ?? [];
}

export async function loginAccount(opts: {
  account: string;
  password: string;
}): Promise<ChatAuth> {
  const phone = opts.account.trim();
  try {
    return await post("/account/login", {
      platform: 5,
      areaCode: "+86",
      phoneNumber: phone,
      password: opts.password,
    });
  } catch (e) {
    throw new Error(formatImError(e));
  }
}

/** POC：开发环境首次开户（非 PRD 主流程） */
export async function registerAccount(opts: {
  account: string;
  password: string;
  nickname: string;
}): Promise<ChatAuth> {
  const phone = opts.account.trim();
  try {
    return await post("/account/register", {
      verifyCode: import.meta.env.VITE_DEV_VERIFY_CODE ?? "666666",
      platform: 5,
      autoLogin: true,
      user: {
        nickname: opts.nickname,
        areaCode: "+86",
        phoneNumber: phone,
        password: opts.password,
      },
    });
  } catch (e) {
    const err = e as { errCode?: number };
    if (err.errCode === 20004) {
      return loginAccount({ account: phone, password: opts.password });
    }
    throw new Error(formatImError(e));
  }
}
