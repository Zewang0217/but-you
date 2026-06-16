import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  CbEvents,
  GroupJoinSource,
  GroupVerificationType,
  SessionType,
  ViewType,
  type CallbackEvent,
  type GroupItem,
  type GroupMemberItem,
  type MessageItem,
} from "@openim/client-sdk";
import {
  consumeSsoSession,
  fetchSsoConfig,
  mapSsoError,
  type SsoConfig,
} from "./api/auth";
import {
  loginAccount,
  searchUsers,
  type ChatUser,
} from "./api/openimChat";
import { ChatPanel, mapMemberToMention, type MentionMember } from "./components/ChatPanel";
import { ConnectionBanner } from "./components/ConnectionBanner";
import { FriendsPanel } from "./components/FriendsPanel";
import { LoginScreen } from "./components/LoginScreen";
import { SessionList } from "./components/SessionList";
import { SettingsPanel } from "./components/SettingsPanel";
import { ShellNav } from "./components/ShellNav";
import { openimConfig } from "./config/openim";
import { botLabel, BOT_USER_IDS, isBotUserId, messageMentionsBot } from "./config/bots";
import { useTranslation } from "./context/I18nProvider";
import { useImConnection } from "./hooks/useImConnection";
import {
  cancelAppBootstrap,
  drainImSession,
  ensureLoggedOut,
  getIM,
  loginWithConnect,
  CONNECT_SAFETY_MS,
  REFRESH_SESSIONS_MS,
  resetImAuthChain,
  runAppBootstrap,
  runImAuth,
  withTimeout,
} from "./im/client";
import { parseLatestMsgPreview } from "./lib/conversationPreview";
import { formatImError, isDuplicateGroupMemberError } from "./lib/imErrors";
import { translate } from "./lib/i18n";
import {
  buildInviteLink,
  captureInviteFromUrl,
  clearPendingInvite,
  getPendingInvite,
  type PendingInvite,
} from "./lib/invite";
import { clearSession, loadSession, saveSession } from "./lib/session";
import {
  getThemePreference,
  setThemePreference,
  type ThemePreference,
} from "./lib/theme";
import type { ChatMsg, FileAttachment, HistoryState, SessionRow } from "./types/chat";
import type { FriendRow } from "./types/friend";
import type { NavTab } from "./types/nav";
import { parseAtUserIds } from "./utils/atMention";
import { messageText } from "./utils/messageText";

type Screen = "login" | "main";
type SettingsSection = "appearance" | "about" | "account";

export default function App() {
  const { t, localePref, setLocalePref } = useTranslation();
  const [screen, setScreen] = useState<Screen>("login");
  const [account, setAccount] = useState("");
  const [password, setPassword] = useState("");
  const [nickname, setNickname] = useState("");
  const [userID, setUserID] = useState("");
  const [chatToken, setChatToken] = useState("");
  const [conn, setConn] = useState<import("./lib/connLabel").ConnState>("idle");
  const [error, setError] = useState("");
  const [info, setInfo] = useState("");
  const [busy, setBusy] = useState(false);
  const [sessions, setSessions] = useState<SessionRow[]>([]);
  const [activeGroup, setActiveGroup] = useState<GroupItem | null>(null);
  const [newGroupName, setNewGroupName] = useState("");
  const [showCreateGroup, setShowCreateGroup] = useState(false);
  const [showInvite, setShowInvite] = useState(false);
  const [inviteQuery, setInviteQuery] = useState("");
  const [inviteResults, setInviteResults] = useState<ChatUser[]>([]);
  const [linkCopied, setLinkCopied] = useState(false);
  const [messages, setMessages] = useState<ChatMsg[]>([]);
  const [historyState, setHistoryState] = useState<HistoryState>("idle");
  const [draft, setDraft] = useState("");
  const [ssoConfig, setSsoConfig] = useState<SsoConfig | null>(null);
  const [navTab, setNavTab] = useState<NavTab>("chat");
  const [settingsSection, setSettingsSection] = useState<SettingsSection>("appearance");
  const [sessionSearch, setSessionSearch] = useState("");
  const [friends, setFriends] = useState<FriendRow[]>([]);
  const [friendSearch, setFriendSearch] = useState("");
  const [showAddFriend, setShowAddFriend] = useState(false);
  const [addFriendQuery, setAddFriendQuery] = useState("");
  const [addFriendResults, setAddFriendResults] = useState<ChatUser[]>([]);
  const [themePref, setThemePref] = useState<ThemePreference>(() => getThemePreference());
  const [booting, setBooting] = useState(() => loadSession() !== null);
  const [botTyping, setBotTyping] = useState<string | null>(null);
  const [mentionMembers, setMentionMembers] = useState<MentionMember[]>([]);
  const listRef = useRef<HTMLDivElement>(null);
  const botTimerRef = useRef<number | null>(null);
  const historyLoadRef = useRef(0);
  const inviteInFlightRef = useRef(false);
  const groupID = activeGroup?.groupID ?? "";
  const isGroupAdmin = activeGroup?.ownerUserID === userID;
  const mentionMatch = draft.match(/@([\w\u4e00-\u9fff]*)$/);
  const mentionOpen = !!mentionMatch;
  const mentionFilter = (mentionMatch?.[1] ?? "").toLowerCase();
  const filteredMentionMembers = mentionMembers
    .filter((m) => m.userID !== userID)
    .filter((m) => {
      if (!mentionFilter) return true;
      const hay = `${m.nickname} ${m.userID}`.toLowerCase();
      return hay.includes(mentionFilter);
    })
    .sort((a, b) => Number(b.isBot) - Number(a.isBot));
  const groupMemberIds = useMemo(
    () => new Set(mentionMembers.map((m) => m.userID)),
    [mentionMembers],
  );

  const handleThemeChange = (pref: ThemePreference) => {
    setThemePref(pref);
    setThemePreference(pref);
  };

  const clearBotWait = useCallback(() => {
    if (botTimerRef.current) {
      window.clearTimeout(botTimerRef.current);
      botTimerRef.current = null;
    }
    setBotTyping(null);
  }, []);

  const pushSystemMsg = useCallback((text: string) => {
    setMessages((prev) => [
      ...prev,
      { id: `sys-${Date.now()}`, from: "", text, system: true },
    ]);
  }, []);

  const resetToLogin = useCallback(
    (message?: string) => {
      clearBotWait();
      void ensureLoggedOut();
      clearSession();
      setScreen("login");
      setNavTab("chat");
      setConn("idle");
      setUserID("");
      setChatToken("");
      setNickname("");
      setSessions([]);
      setActiveGroup(null);
      setMessages([]);
      setMentionMembers([]);
      setDraft("");
      setShowInvite(false);
      setShowCreateGroup(false);
      setInviteResults([]);
      setFriends([]);
      setFriendSearch("");
      setShowAddFriend(false);
      setAddFriendQuery("");
      setAddFriendResults([]);
      setInfo("");
      setError(message ?? "");
      setBooting(false);
    },
    [clearBotWait],
  );

  const handleTokenExpired = useCallback(() => {
    resetToLogin(t("app.sessionExpired"));
  }, [resetToLogin, t]);

  useImConnection(screen === "main", setConn, handleTokenExpired);

  const toChatMsg = useCallback(
    (m: MessageItem): ChatMsg | null => {
      const id = m.clientMsgID || m.serverMsgID;
      if (!id) return null;
      const text = messageText(m).trim();

      // 提取文件附件（OpenIM contentType 105）；无 sourceUrl 则不创建
      let attachment: FileAttachment | undefined;
      if (m.fileElem && m.fileElem.sourceUrl) {
        const ext = (m.fileElem.fileName || "").includes(".")
          ? (m.fileElem.fileName || "").split(".").pop()?.toLowerCase() || ""
          : "";
        attachment = {
          url: m.fileElem.sourceUrl,
          name: m.fileElem.fileName || "file",
          size: m.fileElem.fileSize,
          ext,
        };
      }

      // 文件消息：若 text 与文件名重复则置空，避免卡片与文本重复
      const displayText = attachment && text === attachment.name ? "" : text;

      // 文件消息允许 text 为空（只有卡片没有文本）
      if (!displayText && !attachment) return null;

      const bot = isBotUserId(m.sendID);
      return {
        id,
        sendID: m.sendID,
        from: bot ? botLabel(m.sendID, m.senderNickname) : m.senderNickname || m.sendID,
        text: displayText,
        mine: m.sendID === userID,
        isBot: bot,
        status: "sent",
        attachment,
      };
    },
    [userID],
  );

  const appendMessages = useCallback(
    (items: MessageItem[], mine?: boolean) => {
      setMessages((prev) => {
        const seen = new Set(prev.map((m) => m.id));
        const next = [...prev];
        for (const m of items) {
          const row = toChatMsg(m);
          if (!row || seen.has(row.id)) continue;
          if (mine !== undefined) row.mine = mine;
          seen.add(row.id);
          next.push(row);
          if (row.isBot) clearBotWait();
        }
        return next;
      });
    },
    [toChatMsg, clearBotWait],
  );

  const loadGroupHistory = useCallback(
    async (gid: string, opts?: { quiet?: boolean }) => {
      const loadId = ++historyLoadRef.current;
      if (!opts?.quiet) setHistoryState("loading");
      const im = getIM();
      let conversationID = `sg_${gid}`;
      try {
        const conv = await im.getOneConversation({
          sourceID: gid,
          sessionType: SessionType.Group,
        });
        if (conv.data?.conversationID) conversationID = conv.data.conversationID;
      } catch {
        /* fallback */
      }
      try {
        const res = await im.getAdvancedHistoryMessageList({
          conversationID,
          count: 50,
          startClientMsgID: "",
          viewType: ViewType.ViewHistory,
        });
        if (loadId !== historyLoadRef.current) return;
        const list = res.data?.messageList ?? [];
        const sorted = [...list].sort(
          (a, b) => (a.sendTime || a.createTime) - (b.sendTime || b.createTime),
        );
        const rows = sorted.map((m) => toChatMsg(m)).filter((m): m is ChatMsg => m !== null);
        if (opts?.quiet) {
          appendMessages(list);
          if (rows.some((r) => r.isBot)) clearBotWait();
        } else {
          setMessages(rows);
          if (rows.some((r) => r.isBot)) clearBotWait();
          setHistoryState("done");
        }
      } catch {
        if (loadId !== historyLoadRef.current) return;
        if (!opts?.quiet) setHistoryState("error");
      }
    },
    [toChatMsg, appendMessages, clearBotWait],
  );

  const refreshSessions = useCallback(async (opts?: { strict?: boolean }): Promise<GroupItem[]> => {
    const load = async (): Promise<GroupItem[]> => {
      const im = getIM();
      const res = await im.getJoinedGroupListPage({ offset: 0, count: 200 });
      const data = res.data;
      const groups = Array.isArray(data)
        ? data
        : ((data as { groups?: GroupItem[] })?.groups ?? []);

      let convMap = new Map<string, { preview: string; lastTime: number; unread: number }>();
      try {
        const convRes = await im.getConversationListSplit({ offset: 0, count: 200 });
        const convs = convRes.data ?? [];
        for (const c of convs) {
          if (!c.groupID) continue;
          convMap.set(c.groupID, {
            preview: parseLatestMsgPreview(c.latestMsg),
            lastTime: c.latestMsgSendTime ?? 0,
            unread: c.unreadCount ?? 0,
          });
        }
      } catch {
        /* 会话列表可选 */
      }

      const rows: SessionRow[] = groups
        .map((g) => {
          const meta = convMap.get(g.groupID);
          return {
            groupID: g.groupID,
            groupName: g.groupName,
            memberCount: g.memberCount,
            ownerUserID: g.ownerUserID,
            preview: meta?.preview,
            lastTime: meta?.lastTime,
            unreadCount: meta?.unread ?? 0,
          };
        })
        .sort((a, b) => (b.lastTime ?? 0) - (a.lastTime ?? 0));

      setSessions(rows);
      return groups;
    };

    try {
      return await withTimeout(
        load(),
        REFRESH_SESSIONS_MS,
        "refresh sessions timeout",
      );
    } catch (e) {
      if (opts?.strict) throw e;
      return [];
    }
  }, []);

  const refreshFriends = useCallback(async () => {
    try {
      const im = getIM();
      const res = await im.getFriendListPage({ offset: 0, count: 500 });
      const list = res.data ?? [];
      setFriends(
        list.map((f) => ({
          userID: f.userID,
          nickname: f.nickname,
          remark: f.remark,
        })),
      );
    } catch {
      /* 好友列表可选 */
    }
  }, []);

  const loadGroupMembers = useCallback(async (gid: string) => {
    try {
      const im = getIM();
      const res = await im.getGroupMemberList({
        groupID: gid,
        filter: 0,
        offset: 0,
        count: 200,
      });
      const list = (res.data ?? []) as GroupMemberItem[];
      const members = list.map(mapMemberToMention);
      const seen = new Set(members.map((m) => m.userID));

      for (const botId of BOT_USER_IDS) {
        if (seen.has(botId)) continue;
        try {
          const info = await im.getSpecifiedGroupMembersInfo({
            groupID: gid,
            userIDList: [botId],
          });
          const row = (info.data ?? []).find((m) => m.userID === botId);
          if (row) {
            members.push(mapMemberToMention(row));
            seen.add(botId);
          }
        } catch {
          /* Bot 可能未入群 */
        }
      }

      setMentionMembers(members);
    } catch {
      setMentionMembers([]);
    }
  }, []);

  useEffect(() => {
    captureInviteFromUrl();
    fetchSsoConfig().then(setSsoConfig);

    const params = new URLSearchParams(window.location.search);
    const ssoErr = params.get("sso_error");
    if (ssoErr) {
      setError(mapSsoError(ssoErr));
      window.history.replaceState({}, "", window.location.pathname);
    }

    const sessionId = params.get("sso_session");
    if (sessionId) {
      window.history.replaceState({}, "", window.location.pathname);
      setBooting(true);
      setBusy(true);
      void runAppBootstrap(async () => {
        await drainImSession();
        const s = await consumeSsoSession(sessionId);
        await sdkLogin({
          userID: s.userID,
          imToken: s.imToken,
          chatToken: "",
          account: s.userID,
        });
      })
        .catch((e) => setError(formatImError(e)))
        .finally(() => {
          setBusy(false);
          setBooting(false);
        });
      return;
    }

    const saved = loadSession();
    if (!saved) {
      setBooting(false);
      return;
    }

    setAccount(saved.account);
    if (saved.nickname) setNickname(saved.nickname);

    const safety = window.setTimeout(() => {
      resetImAuthChain();
      resetToLogin(translate("app.sessionExpired"));
    }, CONNECT_SAFETY_MS);

    void runAppBootstrap(async () => {
      await drainImSession();
      setSessions([]);
      setActiveGroup(null);
      setMessages([]);
      await sdkLogin(saved);
    })
      .catch(() => {
        resetImAuthChain();
        resetToLogin(translate("app.sessionExpired"));
      })
      .finally(() => {
        window.clearTimeout(safety);
        setBusy(false);
        setBooting(false);
      });
    // eslint-disable-next-line react-hooks/exhaustive-deps -- mount bootstrap
  }, []);

  useEffect(() => {
    if (screen !== "main") return;
    const im = getIM();
    const onNew = ({ data }: CallbackEvent<unknown>) => {
      const list = (data as MessageItem[] | undefined) ?? [];
      const inGroup = list.filter((m) => m.groupID === groupID);
      if (inGroup.length) appendMessages(inGroup);
      void refreshSessions();
    };
    const onConv = () => void refreshSessions();
    im.on(CbEvents.OnRecvNewMessages, onNew);
    im.on(CbEvents.OnConversationChanged, onConv);
    return () => {
      im.off(CbEvents.OnRecvNewMessages, onNew);
      im.off(CbEvents.OnConversationChanged, onConv);
    };
  }, [screen, groupID, appendMessages, refreshSessions]);

  useEffect(() => {
    if (screen !== "main") return;
    const im = getIM();
    const onFriendChange = () => void refreshFriends();
    im.on(CbEvents.OnFriendAdded, onFriendChange);
    im.on(CbEvents.OnFriendDeleted, onFriendChange);
    im.on(CbEvents.OnFriendInfoChanged, onFriendChange);
    return () => {
      im.off(CbEvents.OnFriendAdded, onFriendChange);
      im.off(CbEvents.OnFriendDeleted, onFriendChange);
      im.off(CbEvents.OnFriendInfoChanged, onFriendChange);
    };
  }, [screen, refreshFriends]);

  useEffect(() => {
    listRef.current?.scrollTo(0, listRef.current.scrollHeight);
  }, [messages, botTyping]);

  useEffect(() => {
    if (groupID) void loadGroupMembers(groupID);
  }, [groupID, loadGroupMembers]);

  const markGroupRead = async (gid: string) => {
    try {
      const im = getIM();
      const conv = await im.getOneConversation({
        sourceID: gid,
        sessionType: SessionType.Group,
      });
      if (conv.data?.conversationID) {
        await im.markConversationMessageAsRead(conv.data.conversationID);
      }
    } catch {
      /* ignore */
    }
  };

  const openChat = (row: SessionRow | GroupItem) => {
    setActiveGroup(row as GroupItem);
    setMessages([]);
    setHistoryState("idle");
    setShowInvite(false);
    setInviteResults([]);
    setInviteQuery("");
    setError("");
    setNavTab("chat");
    void markGroupRead(row.groupID);
    void loadGroupHistory(row.groupID);
    void refreshSessions();
  };

  const acceptInvite = async (invite: PendingInvite, list: GroupItem[]) => {
    const fallbackName = t("login.defaultGroup");
    const existing = list.find((g) => g.groupID === invite.groupID);
    if (existing) {
      clearPendingInvite();
      setInfo(
        t("app.joinedGroup", {
          name: existing.groupName || invite.groupName || fallbackName,
        }),
      );
      openChat(existing);
      return existing;
    }
    await getIM().joinGroup({
      groupID: invite.groupID,
      reqMsg: t("app.joinViaInvite"),
      joinSource: GroupJoinSource.QrCode,
    });
    clearPendingInvite();
    const updated = await refreshSessions();
    const joined =
      updated.find((g) => g.groupID === invite.groupID) ??
      ({ groupID: invite.groupID, groupName: invite.groupName ?? fallbackName } as GroupItem);
    setInfo(t("app.joinedGroup", { name: joined.groupName || fallbackName }));
    openChat(joined);
    return joined;
  };

  const processPendingInvite = async () => {
    const invite = getPendingInvite();
    if (!invite) return;
    try {
      const list = await refreshSessions();
      await acceptInvite(invite, list);
    } catch (e) {
      setError(formatImError(e));
    }
  };

  const sdkLogin = async (auth: {
    userID: string;
    imToken: string;
    chatToken: string;
    account?: string;
    nickname?: string;
  }) =>
    runImAuth(async () => {
      try {
        await drainImSession();
        setSessions([]);
        setActiveGroup(null);
        setMessages([]);
        setFriends([]);
        const im = getIM();
        setError("");
        await loginWithConnect({
          userID: auth.userID,
          token: auth.imToken,
          wsAddr: openimConfig.wsAddr,
          apiAddr: openimConfig.apiAddr,
          onConnecting: () => setConn("connecting"),
          onConnected: () => setConn("connected"),
          onFailed: () => setConn("failed"),
        });

        const displayAccount = auth.account?.trim() || account.trim() || auth.userID;
        const displayNick = auth.nickname ?? "";
        setUserID(auth.userID);
        setChatToken(auth.chatToken);
        setAccount(displayAccount);
        if (displayNick) setNickname(displayNick);
        saveSession({
          userID: auth.userID,
          imToken: auth.imToken,
          chatToken: auth.chatToken,
          account: displayAccount,
          nickname: displayNick || undefined,
        });
        setActiveGroup(null);
        setMessages([]);
        setScreen("main");
        setNavTab("chat");

        void (async () => {
          try {
            const self = await im.getSelfUserInfo();
            if (self.data?.nickname) setNickname(self.data.nickname);
          } catch {
            /* ignore */
          }
          await refreshSessions();
          await refreshFriends();
          if (getPendingInvite()) await processPendingInvite();
        })();
      } catch (e) {
        await drainImSession();
        clearSession();
        setScreen("login");
        setNavTab("chat");
        setConn("idle");
        setUserID("");
        setChatToken("");
        setSessions([]);
        setActiveGroup(null);
        setMessages([]);
        setFriends([]);
        throw e;
      }
    });

  const handleLogin = async () => {
    const acc = account.trim();
    if (!acc || !password) {
      setError(t("app.needAccountPassword"));
      return;
    }
    cancelAppBootstrap();
    resetImAuthChain();
    setBooting(false);
    setBusy(true);
    setError("");
    setInfo("");
    try {
      const auth = await loginAccount({ account: acc, password });
      await sdkLogin({ ...auth, account: acc, nickname: nickname || undefined });
    } catch (e) {
      const code =
        e && typeof e === "object" && "errCode" in e
          ? (e as { errCode?: number }).errCode
          : undefined;
      if (code === 10102) {
        clearSession();
        resetImAuthChain();
      }
      const msg = formatImError(e);
      if (/timeout|connect/i.test(msg)) resetImAuthChain();
      setError(msg);
      setConn("failed");
    } finally {
      setBusy(false);
    }
  };

  const handleCreateGroup = async () => {
    const name = newGroupName.trim();
    if (!name) {
      setError(t("app.needGroupName"));
      return;
    }
    setBusy(true);
    setError("");
    try {
      const im = getIM();
      const res = await im.createGroup({
        memberUserIDs: [],
        groupInfo: {
          groupName: name,
          groupType: 2,
          needVerification: GroupVerificationType.AllNot,
        },
        ownerUserID: userID,
      });
      const gid = res.data?.groupID as string | undefined;
      if (!gid) throw new Error(t("app.createGroupFailed"));
      setNewGroupName("");
      setShowCreateGroup(false);
      const updated = await refreshSessions();
      const created = updated.find((g) => g.groupID === gid);
      if (created) openChat(created);
    } catch (e) {
      setError(formatImError(e));
    } finally {
      setBusy(false);
    }
  };

  const handleSearchMembers = async () => {
    const q = inviteQuery.trim();
    if (!q) return;
    if (!chatToken) {
      setError(t("app.chatNotBound"));
      return;
    }
    setBusy(true);
    setError("");
    try {
      const users = await searchUsers(q, chatToken);
      setInviteResults(users.filter((u) => u.userID !== userID));
    } catch (e) {
      setError(formatImError(e));
    } finally {
      setBusy(false);
    }
  };

  const handleInviteUser = async (target: ChatUser) => {
    if (!groupID || inviteInFlightRef.current) return;
    const displayName =
      target.nickname || target.phoneNumber || target.userID;
    if (groupMemberIds.has(target.userID)) {
      setError("");
      setInfo(t("chat.alreadyInGroup", { name: displayName }));
      return;
    }
    inviteInFlightRef.current = true;
    setBusy(true);
    setError("");
    try {
      await getIM().inviteUserToGroup({
        groupID,
        userIDList: [target.userID],
        reason: t("app.inviteReason"),
      });
      setInfo(t("app.invitedUser", { name: displayName }));
      await loadGroupMembers(groupID);
      await refreshSessions();
    } catch (e) {
      if (isDuplicateGroupMemberError(e)) {
        setError("");
        setInfo(t("chat.alreadyInGroup", { name: displayName }));
        await loadGroupMembers(groupID);
      } else {
        setInfo("");
        setError(formatImError(e));
      }
    } finally {
      inviteInFlightRef.current = false;
      setBusy(false);
    }
  };

  const handleCopyInviteLink = async () => {
    if (!groupID) return;
    const link = buildInviteLink(groupID, activeGroup?.groupName);
    await navigator.clipboard.writeText(link);
    setLinkCopied(true);
    setTimeout(() => setLinkCopied(false), 2000);
  };

  const pollBotReply = useCallback(
    (gid: string) => {
      for (const ms of [1500, 4000, 8000]) {
        window.setTimeout(() => {
          if (groupID !== gid) return;
          void loadGroupHistory(gid, { quiet: true });
        }, ms);
      }
    },
    [groupID, loadGroupHistory],
  );

  const sendText = async (text: string, tempId: string) => {
    const im = getIM();
    const atIds = parseAtUserIds(text, mentionMembers);
    const created =
      atIds.length > 0
        ? await im.createTextAtMessage({
            text,
            atUserIDList: atIds,
            atUsersInfo: atIds.map((id) => {
              const m = mentionMembers.find((x) => x.userID === id);
              return { atUserID: id, groupNickname: m?.nickname ?? id };
            }),
          })
        : await im.createTextMessage(text);
    const msg = created.data;
    if (!msg) throw new Error(t("app.createMessageFailed"));
    await im.sendMessage({ recvID: "", groupID, message: msg });
    setMessages((prev) =>
      prev.map((m) => {
        if (m.id !== tempId) return m;
        const row = toChatMsg(msg);
        return row
          ? { ...row, text: row.text || m.text, status: "sent" as const }
          : { ...m, status: "sent" as const };
      }),
    );
    void refreshSessions();

    if (messageMentionsBot(text)) {
      const botName = t("app.defaultBotName");
      setBotTyping(botName);
      clearBotWait();
      pollBotReply(groupID);
      botTimerRef.current = window.setTimeout(() => {
        setBotTyping(null);
        pushSystemMsg(t("chat.botTimeout"));
      }, 30_000);
    }
  };

  const handleSend = async () => {
    const text = draft.trim();
    if (!text || !groupID) return;
    const tempId = `temp-${Date.now()}`;
    setMessages((prev) => [
      ...prev,
      {
        id: tempId,
        from: t("chat.me"),
        text,
        mine: true,
        status: "sending",
        retryText: text,
      },
    ]);
    setDraft("");
    setError("");
    try {
      await sendText(text, tempId);
    } catch (e) {
      setMessages((prev) =>
        prev.map((m) => (m.id === tempId ? { ...m, status: "failed" as const } : m)),
      );
      setError(formatImError(e));
    }
  };

  const handleRetry = async (msgId: string) => {
    const msg = messages.find((m) => m.id === msgId);
    if (!msg?.retryText || !groupID) return;
    setMessages((prev) =>
      prev.map((m) => (m.id === msgId ? { ...m, status: "sending" as const } : m)),
    );
    try {
      await sendText(msg.retryText, msgId);
    } catch (e) {
      setMessages((prev) =>
        prev.map((m) => (m.id === msgId ? { ...m, status: "failed" as const } : m)),
      );
      setError(formatImError(e));
    }
  };

  const handlePickMention = (m: MentionMember) => {
    setDraft((d) => d.replace(/@[\w\u4e00-\u9fff]*$/, `@${m.userID} `));
  };

  const handleSearchAddFriend = async () => {
    const q = addFriendQuery.trim();
    if (!q) return;
    if (!chatToken) {
      setError(t("app.chatNotBound"));
      return;
    }
    setBusy(true);
    setError("");
    try {
      const users = await searchUsers(q, chatToken);
      setAddFriendResults(users.filter((u) => u.userID !== userID));
    } catch (e) {
      setError(formatImError(e));
      setAddFriendResults([]);
    } finally {
      setBusy(false);
    }
  };

  const handleSendFriendRequest = async (u: ChatUser) => {
    setBusy(true);
    setError("");
    try {
      await getIM().addFriend({
        toUserID: u.userID,
        reqMsg: t("friends.requestMessage"),
      });
      setInfo(t("friends.requestSent", { name: u.nickname || u.userID }));
      setAddFriendResults((prev) => prev.filter((x) => x.userID !== u.userID));
    } catch (e) {
      setError(formatImError(e));
    } finally {
      setBusy(false);
    }
  };

  const handleShowAddFriend = (show: boolean) => {
    setShowAddFriend(show);
    if (!show) {
      setAddFriendQuery("");
      setAddFriendResults([]);
    }
  };

  const handleLogout = async () => {
    await runImAuth(async () => {
      try {
        await getIM().logout();
      } catch {
        /* ignore */
      }
      await drainImSession();
    });
    resetToLogin();
  };

  if (screen !== "main" || !userID) {
    return (
      <LoginScreen
        account={account}
        password={password}
        busy={busy}
        booting={booting}
        error={error}
        pending={getPendingInvite()}
        ssoConfig={ssoConfig}
        themePref={themePref}
        localePref={localePref}
        onAccount={setAccount}
        onPassword={setPassword}
        onTheme={handleThemeChange}
        onLocale={setLocalePref}
        onLogin={handleLogin}
      />
    );
  }

  const shellClass = `shell${activeGroup ? " shell-chat-open" : ""}`;

  return (
    <div className={shellClass}>
      <ShellNav
        navTab={navTab}
        account={account}
        nickname={nickname}
        onNav={setNavTab}
      />
      <div className="shell-body">
        <ConnectionBanner conn={conn} />
        {navTab === "settings" ? (
        <SettingsPanel
          settingsSection={settingsSection}
          themePref={themePref}
          localePref={localePref}
          account={account}
          userID={userID}
          conn={conn}
          onSection={setSettingsSection}
          onTheme={handleThemeChange}
          onLocale={setLocalePref}
          onLogout={handleLogout}
        />
      ) : navTab === "friends" ? (
        <FriendsPanel
          friends={friends}
          friendSearch={friendSearch}
          showAddFriend={showAddFriend}
          addFriendQuery={addFriendQuery}
          addFriendResults={addFriendResults}
          busy={busy}
          onSearch={setFriendSearch}
          onShowAdd={handleShowAddFriend}
          onAddQuery={setAddFriendQuery}
          onSearchUsers={() => void handleSearchAddFriend()}
          onSendRequest={(u) => void handleSendFriendRequest(u)}
          info={info}
          error={error}
        />
      ) : (
        <>
          <SessionList
            sessions={sessions}
            activeGroupId={activeGroup?.groupID ?? null}
            sessionSearch={sessionSearch}
            info={info}
            error={error}
            showCreateGroup={showCreateGroup}
            newGroupName={newGroupName}
            busy={busy}
            onSearch={setSessionSearch}
            onOpen={openChat}
            onShowCreate={setShowCreateGroup}
            onNewGroupName={setNewGroupName}
            onCreateGroup={handleCreateGroup}
          />
          <ChatPanel
            activeGroup={activeGroup}
            isGroupAdmin={isGroupAdmin}
            messages={messages}
            draft={draft}
            info={info}
            error={error}
            groupMemberIds={groupMemberIds}
            historyState={historyState}
            botTyping={botTyping}
            showInvite={showInvite}
            inviteQuery={inviteQuery}
            inviteResults={inviteResults}
            linkCopied={linkCopied}
            busy={busy}
            mentionOpen={mentionOpen}
            mentionFilter={mentionFilter}
            mentionMembers={filteredMentionMembers}
            listRef={listRef}
            onDraft={setDraft}
            onSend={handleSend}
            onRetry={handleRetry}
            onReloadHistory={() => groupID && void loadGroupHistory(groupID)}
            onToggleInvite={() => {
              setShowInvite((v) => {
                const next = !v;
                if (next && groupID) void loadGroupMembers(groupID);
                return next;
              });
            }}
            onInviteQuery={setInviteQuery}
            onSearchMembers={handleSearchMembers}
            onInviteUser={handleInviteUser}
            onCopyInviteLink={handleCopyInviteLink}
            onPickMention={handlePickMention}
            onBackMobile={() => setActiveGroup(null)}
          />
        </>
        )}
      </div>
    </div>
  );
}
