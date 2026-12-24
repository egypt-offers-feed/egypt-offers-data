// Web push, browser side. The sender (a GitHub Action using web-push) and the Supabase RPCs already exist.
// Only the public VAPID key and the public anon key are used here; no auth session is involved.
import { CONFIG } from '../config.js';
import { getLang } from './i18n.js';

export const VAPID_PUBLIC = 'BJKPtsb4tZrl-l7Rt-8FxUAq_8OHchq_FtuSkMPV6_by83Z0QSUe0ORleqxOhUm90NO3xuHDGUDkABdJEKX2KrI';
export const STORES_KEY = 'awfar-push-stores';
export const MAX_STORES = 40;

export const pushSupported = () => 'serviceWorker' in navigator && 'PushManager' in window && 'Notification' in window;
export const isStandalone = () => (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
const isIOS = () => { const ua = navigator.userAgent || ''; return /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1); };

export function urlBase64ToUint8Array(b64) {
  const pad = '='.repeat((4 - (b64.length % 4)) % 4);
  const raw = atob((b64 + pad).replace(/-/g, '+').replace(/_/g, '/'));
  return Uint8Array.from(raw, (c) => c.charCodeAt(0));
}

async function currentSub() {
  try { const reg = await navigator.serviceWorker.ready; return await reg.pushManager.getSubscription(); } catch { return null; }
}

/** 'unsupported' | 'needs-install' | 'denied' | 'off' | 'on' */
export async function getState() {
  if (isIOS() && !isStandalone()) return 'needs-install';
  if (!pushSupported() || !CONFIG.pushApi) return 'unsupported';
  if (Notification.permission === 'denied') return 'denied';
  if (Notification.permission === 'granted' && (await currentSub())) return 'on';
  return 'off';
}

export function savedStores() {
  try { const v = JSON.parse(localStorage.getItem(STORES_KEY)); return Array.isArray(v) ? v.filter((x) => typeof x === 'string') : null; } catch { return null; }
}
function rememberStores(stores) { try { localStorage.setItem(STORES_KEY, JSON.stringify(stores)); } catch { /* ignore */ } }

/** The push worker keeps the subscriptions (Cloudflare Worker + KV). No key on the client: the
 *  endpoint is public and only ever stores a browser push subscription. */
async function api(path, body) {
  if (!CONFIG.pushApi) throw new Error('no-api');
  const ctl = new AbortController(); const timer = setTimeout(() => ctl.abort(), CONFIG.fetchTimeoutMs);
  try {
    // carry the owner's session when there is one, so the worker can mark this as an admin subscription
    let auth = '';
    try {
      const raw = localStorage.getItem('sb-twqcpjykhdgchjgemzvq-auth-token');
      const sess = raw ? JSON.parse(raw) : null;
      auth = (sess && sess.access_token) || '';
    } catch { /* not signed in */ }
    const res = await fetch(String(CONFIG.pushApi).replace(/\/$/, '') + path, {
      method: 'POST', signal: ctl.signal, headers: { 'Content-Type': 'application/json', ...(auth ? { Authorization: 'Bearer ' + auth } : {}) }, body: JSON.stringify(body),
    });
    if (!res.ok) throw new Error('http-' + res.status);
  } finally { clearTimeout(timer); }
}

/** stores: null = every store, or an array of exact Arabic store names (at most 40). */
export async function save(sub, stores) {
  const k = sub.toJSON().keys || {};
  const list = Array.isArray(stores) ? stores.slice(0, MAX_STORES) : null;
  await api('/subscribe', { endpoint: sub.endpoint, p256dh: k.p256dh, auth: k.auth, stores: list, lang: getLang() });
  rememberStores(list);
}

/** Must be called straight from a tap (the permission prompt needs the user gesture). */
export async function enable(stores) {
  const perm = await Notification.requestPermission();
  if (perm !== 'granted') { const e = new Error('denied'); e.code = 'denied'; throw e; }
  const reg = await navigator.serviceWorker.ready;
  const sub = await reg.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: urlBase64ToUint8Array(VAPID_PUBLIC) });
  try { await save(sub, stores); } catch (err) { try { await sub.unsubscribe(); } catch { /* ignore */ } throw err; }
}

/** Re-save the existing subscription with another store choice. */
export async function resave(stores) { const sub = await currentSub(); if (!sub) throw new Error('no-subscription'); await save(sub, stores); }

export async function disable() {
  const sub = await currentSub(); if (!sub) return;
  const endpoint = sub.endpoint;
  await sub.unsubscribe();
  await api('/unsubscribe', { endpoint });
}

/** After a pushsubscriptionchange: save the (new) subscription again with the stores the user chose. */
export async function resync() { const sub = await currentSub(); if (sub) await save(sub, savedStores()); }

// flag set by the service worker when it could not tell any open page about a changed subscription
export function takeResyncFlag() {
  return new Promise((resolve) => {
    try {
      const r = indexedDB.open('awfar-push', 1);
      r.onupgradeneeded = () => r.result.createObjectStore('kv');
      r.onerror = () => resolve(false);
      r.onsuccess = () => { const db = r.result; const tx = db.transaction('kv', 'readwrite'); const st = tx.objectStore('kv'); const g = st.get('resync'); g.onsuccess = () => { const v = !!g.result; if (v) st.delete('resync'); tx.oncomplete = () => { db.close(); resolve(v); }; }; tx.onerror = () => resolve(false); };
    } catch { resolve(false); }
  });
}

/** The only two places a notification may send the app to. Returns the hash or null. */
export function safeHash(h) {
  if (typeof h !== 'string') return null;
  if (h === '#/codes' || h === '#/admin') return h;
  // the owner dashboard tabs, a store page, a single offer: the places a notification may open
  if (/^#\/admin\/[a-z]+$/.test(h)) return h;
  const m = /^#\/(store|offer)\/([^/]+)$/.exec(h);
  if (!m) return null;
  try { decodeURIComponent(m[2]); return h; } catch { return null; }
}
