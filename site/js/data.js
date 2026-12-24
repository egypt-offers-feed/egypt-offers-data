import { CONFIG } from '../config.js';
import { parseFeed, parseStores } from './model.js';
import { normalizeSheetsInfo } from './images.js';
import { parseCodes } from './codes.js';

// codes.json settings live here (not in config.js) so an existing live config.js keeps working.
const CODES_FILE = CONFIG.codesFile || 'codes.json';
const BUNDLED_CODES = CONFIG.bundledCodes || 'data/codes.json';
// the offer photos that ship with the site (one 512px WebP per offer, cropped from the flyer page)
const PHOTOS_FILE = 'data/photos.json';
const photoSet = (raw) => new Set(Array.isArray(raw && raw.ids) ? raw.ids : []);

export function buildUrl(file, { now = Date.now(), exact = false, windowMs = CONFIG.cacheWindowMs, base = '' } = {}) {
  const t = exact ? now : Math.floor(now / windowMs) * windowMs;
  return `${base}${file}?t=${t}`;
}

async function fetchJson(url, timeoutMs = CONFIG.fetchTimeoutMs, fetchImpl = fetch) {
  const ctl = new AbortController();
  const timer = setTimeout(() => ctl.abort(), timeoutMs);
  try {
    const res = await fetchImpl(url, { signal: ctl.signal });
    if (!res.ok) throw new Error('http-' + res.status);
    return await res.json();
  } finally { clearTimeout(timer); }
}

// ---- last-good copy on the device (IndexedDB). Failures are never fatal. ----
const DB = 'awfar'; const STORE = 'kv';
function idb() {
  return new Promise((resolve, reject) => {
    if (typeof indexedDB === 'undefined') return reject(new Error('no-idb'));
    const r = indexedDB.open(DB, 1);
    r.onupgradeneeded = () => r.result.createObjectStore(STORE);
    r.onsuccess = () => resolve(r.result);
    r.onerror = () => reject(r.error);
  });
}
export async function kvGet(key) {
  try {
    const db = await idb();
    return await new Promise((res, rej) => { const q = db.transaction(STORE).objectStore(STORE).get(key); q.onsuccess = () => res(q.result ?? null); q.onerror = () => rej(q.error); });
  } catch { return null; }
}
export async function kvSet(key, val) {
  try {
    const db = await idb();
    await new Promise((res, rej) => { const tx = db.transaction(STORE, 'readwrite'); tx.objectStore(STORE).put(val, key); tx.oncomplete = res; tx.onerror = () => rej(tx.error); });
    return true;
  } catch { return false; }
}

/** The copy shipped with the site (site/data/*). Used when GitHub is unreachable/private/moved. */
async function loadBundled() {
  try {
    const [offersRaw, storesRaw, meta, codesRaw, magazinesRaw, photosRaw] = await Promise.all([
      fetchJson(CONFIG.bundledOffers, 20000), fetchJson(CONFIG.bundledStores, 20000).catch(() => null), fetchJson(CONFIG.bundledMeta, 10000).catch(() => null),
      fetchJson(BUNDLED_CODES, 10000).catch(() => null), fetchJson(CONFIG.magazinesFile, 10000).catch(() => null),
      fetchJson(PHOTOS_FILE, 10000).catch(() => null),
    ]);
    parseFeed(offersRaw);
    return { offersRaw, storesRaw, sheetsRaw: null, codesRaw, magazinesRaw, photosRaw, fetchedAt: meta && Date.parse(meta.generatedAt) ? Date.parse(meta.generatedAt) : null, bundled: true };
  } catch { return null; }
}

/** codes.json -> {codes: [], codesUpdated}. Always safe. */
const codesOut = (raw) => { const c = parseCodes(raw); return { codes: c.entries, codesUpdated: c.updated }; };

const finish = (saved, source, error, codesRaw) => ({
  offers: parseFeed(saved.offersRaw), stores: parseStores(saved.storesRaw), ...codesOut(saved.codesRaw ?? codesRaw),
  sheets: normalizeSheetsInfo(saved.sheetsRaw, CONFIG.sheetDefaults), magazines: saved.magazinesRaw || null,
  photos: photoSet(saved.photosRaw),
  source, fetchedAt: saved.fetchedAt || null, error,
});

/**
 * Load everything. Returns {offers, stores, sheets, source:'network'|'cache'|'bundled'|'none', fetchedAt, error}.
 * Order: GitHub -> newest of (last good copy on this device, copy bundled with the site). Never throws.
 */
export async function loadAll({ exact = false, now = Date.now() } = {}) {
  let error = null;
  try {
    // offers.json is a few MB: one slow response is not "the source is down", so give it a second try before
    // falling back to the saved copy.
    const offersUrl = buildUrl(CONFIG.offersFile, { now, exact });
    // The side files do not depend on offers.json, so they travel beside it instead of queueing behind a
    // 0.5 MB download (measured 14 Dec 2026: they started only after offers.json finished).
    const side = [
      fetchJson(buildUrl(CONFIG.storesFile, { now, exact })).catch(() => null),
      fetchJson(buildUrl(CONFIG.sheetsFile, { now, exact })).catch(() => null),
      fetchJson(buildUrl(CODES_FILE, { now, exact: true })).catch(() => null),
      fetchJson(buildUrl(CONFIG.magazinesFile, { now, exact })).catch(() => null),
      fetchJson(buildUrl(PHOTOS_FILE, { now, exact })).catch(() => null),
    ];
    const offersRaw = await fetchJson(offersUrl).catch(() => fetchJson(offersUrl, CONFIG.fetchTimeoutMs * 2));
    const offers = parseFeed(offersRaw); // validates shape
    const [storesRaw, sheetsRaw, codesRaw, magazinesRaw, photosRaw] = await Promise.all(side);
    kvSet('last-good', { offersRaw, storesRaw, sheetsRaw, codesRaw, magazinesRaw, photosRaw, fetchedAt: now });
    return { offers, stores: parseStores(storesRaw), ...codesOut(codesRaw), sheets: normalizeSheetsInfo(sheetsRaw, CONFIG.sheetDefaults), magazines: magazinesRaw || null, photos: photoSet(photosRaw), source: 'network', fetchedAt: now, error: null };
  } catch (e) { error = String(e && e.message || e); }
  const [saved, bundled] = await Promise.all([kvGet('last-good'), loadBundled()]);
  const cands = [saved && saved.offersRaw ? [saved, 'cache'] : null, bundled ? [bundled, 'bundled'] : null].filter(Boolean)
    .sort((a, b) => (b[0].fetchedAt || 0) - (a[0].fetchedAt || 0));
  for (const [c, kind] of cands) { try { return finish(c, kind, error, (bundled && bundled.codesRaw) ?? null); } catch { /* corrupt, try next */ } }
  return { offers: null, stores: new Map(), codes: [], codesUpdated: null, sheets: normalizeSheetsInfo(null, CONFIG.sheetDefaults), source: 'none', fetchedAt: null, error };
}
