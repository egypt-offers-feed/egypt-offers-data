// Notification history for this device. The service worker writes one record for every push it
// actually received and showed; nothing here is invented, fetched or seeded. Newest first, at most 50.
const DB = 'awfar-notif';
const STORE = 'items';
const MAX = 50;

function open() {
  return new Promise((res, rej) => {
    let r;
    try { r = indexedDB.open(DB, 1); } catch (e) { rej(e); return; }
    r.onupgradeneeded = () => { const d = r.result; if (!d.objectStoreNames.contains(STORE)) d.createObjectStore(STORE, { keyPath: 'id' }); };
    r.onsuccess = () => res(r.result);
    r.onerror = () => rej(r.error);
  });
}

async function run(mode, fn) {
  const db = await open();
  try {
    return await new Promise((res, rej) => {
      const t = db.transaction(STORE, mode);
      const s = t.objectStore(STORE);
      let out;
      fn(s, (v) => { out = v; });
      t.oncomplete = () => res(out);
      t.onerror = () => rej(t.error);
    });
  } finally { db.close(); }
}

export async function all() {
  try {
    const rows = await run('readonly', (s, set) => { const q = s.getAll(); q.onsuccess = () => set(q.result || []); });
    return rows.sort((a, b) => b.ts - a.ts).slice(0, MAX);
  } catch { return []; }
}

export async function unread() {
  const rows = await all();
  return rows.filter((r) => !r.read).length;
}

export async function markAllRead() {
  try { await run('readwrite', (s) => { const q = s.getAll(); q.onsuccess = () => { for (const r of q.result || []) if (!r.read) s.put({ ...r, read: true }); }; }); } catch { /* ignore */ }
}

/** Delete only the records whose ids are given: used by «مسح المقروءة», which keeps the new ones. */
export async function clearIds(ids) {
  if (!Array.isArray(ids) || !ids.length) return;
  try { await run('readwrite', (s) => { for (const id of ids) s.delete(id); }); } catch { /* ignore */ }
}

export async function clearAll() {
  try { await run('readwrite', (s) => s.clear()); } catch { /* ignore */ }
}

/** The icon badge. Only an installed web app can carry one, and only with notification permission. */
export async function setBadge(n) {
  try {
    if (n > 0 && navigator.setAppBadge) await navigator.setAppBadge(n);
    else if (navigator.clearAppBadge) await navigator.clearAppBadge();
  } catch { /* not installed, or not permitted: the count stays in the header instead */ }
}
