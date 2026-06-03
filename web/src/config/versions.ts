/** 关于页展示的组件版本（OpenIM 相关仍可由 VITE_* 覆盖） */
export const componentVersions = [
  { key: "settings.versionWeb", version: import.meta.env.VITE_APP_VERSION },
  {
    key: "settings.versionSdk",
    version: import.meta.env.VITE_OPENIM_SDK_VERSION ?? "0.0.14",
  },
  {
    key: "settings.versionServer",
    version: import.meta.env.VITE_OPENIM_SERVER_VERSION ?? "release-v3.8.3",
  },
  {
    key: "settings.versionChat",
    version: import.meta.env.VITE_OPENIM_CHAT_VERSION ?? "release-v1.8.4",
  },
  {
    key: "settings.versionBridge",
    version: import.meta.env.VITE_IM_BRIDGE_VERSION ?? "0.1.0",
  },
] as const;

/** 登录页版本标签：v{x.y.z}-build{n}（x.y.z=package.json，n=构建自增） */
export function getAppVersionLabel(): string {
  const raw = import.meta.env.VITE_APP_VERSION;
  const version = raw.startsWith("v") ? raw : `v${raw}`;
  return `${version}-build${import.meta.env.VITE_APP_BUILD}`;
}
