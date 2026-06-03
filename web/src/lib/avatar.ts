/** 侧栏/头像展示用：昵称或群名首字，手机号取首位数字前的策略 */
export function avatarInitial(name: string, fallback = "U"): string {
  const t = name.trim();
  if (!t) return fallback;
  if (/^1\d{10}$/.test(t)) {
    return fallback;
  }
  const ch = [...t][0];
  return ch ? ch.toUpperCase() : fallback;
}
