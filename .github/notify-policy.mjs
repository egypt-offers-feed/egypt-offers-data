// Which stores are allowed to send a push notification.
//
// Default is open: Moataz asked for every store's new offers to announce themselves automatically
// (9 Dec, 20:17 Cairo). "allowAll": true therefore allows any store.
// Two narrower switches remain for later use:
//   "allow": []    names stores allowed when allowAll is false (nothing is allowed by default then)
//   "suppress": [] names stores that never notify, even when allowed; their offers still reach the site
export const EMPTY = { allowAll: false, allow: [], suppress: [] };

export function mayNotify(policy, store) {
  const p = { ...EMPTY, ...(policy || {}) };
  const suppress = Array.isArray(p.suppress) ? p.suppress : [];
  if (suppress.includes(store)) return false;
  if (p.allowAll === true) return true;
  const allow = Array.isArray(p.allow) ? p.allow : [];
  return allow.includes(store);
}
