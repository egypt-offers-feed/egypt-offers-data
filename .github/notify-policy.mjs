// Which stores are allowed to send a push notification.
//
// Rule: a store announces itself only when it is named in notify-allow.json "allow".
// Nothing is allowed by default, so a new store's first notification waits for an
// explicit entry (Moataz approves the wording first).
// "suppress" is the hard block list: a store there never notifies, even if allowed,
// while its offers still flow into the site normally.
export const EMPTY = { allow: [], suppress: [] };

export function mayNotify(policy, store) {
  const p = { ...EMPTY, ...(policy || {}) };
  const allow = Array.isArray(p.allow) ? p.allow : [];
  const suppress = Array.isArray(p.suppress) ? p.suppress : [];
  if (suppress.includes(store)) return false;
  return allow.includes(store);
}
