// Discount codes / cashback / discounts per store. Data comes from codes.json in the data repo (filled by the data owner).
import { safeHttpUrl } from './model.js';

const TYPES = ['code', 'cashback', 'discount', 'installment'];
const ISO = /^\d{4}-\d{2}-\d{2}$/;
const isoOrNull = (v) => (typeof v === 'string' && ISO.test(v) ? v : null);
const text = (v) => {
  if (typeof v === 'string') return v.trim() ? v : null;
  if (v && typeof v === 'object' && !Array.isArray(v)) { const o = {}; for (const k of ['ar', 'en']) if (typeof v[k] === 'string' && v[k].trim()) o[k] = v[k]; return Object.keys(o).length ? o : null; }
  return null;
};

/** https only: safeHttpUrl() (http/https, parses with new URL) plus protocol "https:". Anything else counts as missing. */
export const httpsUrl = (v) => { const u = safeHttpUrl(v); return u && /^https:\/\//i.test(u) ? u : null; };

const num = (v) => (typeof v === 'number' && Number.isFinite(v) && v >= 0 ? v : null);
const names = (v) => (Array.isArray(v) ? v : []).filter((x) => typeof x === 'string' && x.trim()).map((x) => x.trim());

/** Raw JSON -> {updated, entries[]}. Malformed input gives an empty list; bad entries are dropped. Never throws.
 *  Each entry: {source ('store' | 'bank' | any other site), sourceName, stores:[...], store (first store), type, code, value, howTo, terms, cards, link, validFrom, validTo, verified, best, bestFor:[...]}. */
export function parseCodes(raw) {
  const out = { updated: null, entries: [] };
  if (!raw || typeof raw !== 'object' || !Array.isArray(raw.entries)) return out;
  out.updated = isoOrNull(raw.updated);
  for (const e of raw.entries) {
    if (!e || typeof e !== 'object' || Array.isArray(e)) continue;
    if (!TYPES.includes(e.type)) continue;
    // Any real source is allowed: the store itself (default), a bank, or another site. Non-store sources must name themselves.
    const source = typeof e.source === 'string' && e.source.trim() ? e.source.trim() : 'store';
    const pick = (v) => (typeof v === 'string' && v.trim() ? v.trim() : null);
    const sourceName = source === 'store' ? null : (pick(e.sourceName) || pick(e.bank));
    if (source !== 'store' && !sourceName) continue;
    // An entry without a declared end date is still shown (owner's rule, 13 Dec 2026): the card says «غير مذكور»
    // instead of hiding a real offer. A date that IS present must still be a real ISO date.
    const validTo = isoOrNull(e.validTo);
    const stores = [...new Set([...(typeof e.store === 'string' && e.store.trim() ? [e.store.trim()] : []), ...names(e.stores)])];
    if (!stores.length) continue; // an entry that names no store is ignored
    const code = typeof e.code === 'string' && e.code.trim() ? e.code.trim() : null;
    if (e.type === 'code' && !code) continue;
    // typed fields: an entry missing a field its type requires is dropped (never half-rendered)
    const months = num(e.months) > 0 ? e.months : null; const minAmount = num(e.minAmount); const capN = num(e.cap); const cap = capN > 0 ? capN : null;
    const appliesTo = names(e.appliesTo); const interestFree = typeof e.interestFree === 'boolean' ? e.interestFree : null;
    // A missing minimum is printed as «غير مذكور» rather than dropping the card; the entry still has to say what it applies to.
    if (!appliesTo.length) continue;
    if (e.type === 'installment' && (!months || interestFree === null)) continue;
    out.entries.push({
      months: e.type === 'installment' ? months : null, interestFree: e.type === 'installment' ? interestFree : null, minAmount, cap, appliesTo,
      source, sourceName, stores, store: stores[0], type: e.type, code, value: text(e.value) || text(e.title), howTo: text(e.howTo), terms: text(e.terms), cards: text(e.cards),
      sourceUrl: httpsUrl(e.sourceUrl), link: httpsUrl(e.link), validFrom: isoOrNull(e.validFrom), validTo, verified: e.verified === true, best: e.best === true, bestFor: names(e.bestFor),
    });
  }
  return out;
}

/** The official page of an entry's source: sourceUrl, else the old `link`, else (store entries only) the store's own website. Never built from other fields. */
export function sourceHref(entry, storeInfo) {
  if (entry.sourceUrl) return entry.sourceUrl;
  if (entry.link) return entry.link;
  if (entry.source === 'store' && storeInfo) return httpsUrl(storeInfo.website);
  return null;
}

/** Valid today (Cairo date, "YYYY-MM-DD"). A declared end date is inclusive; no end date = no expiry stated, and the card prints «غير مذكور». */
export function isActive(e, today) {
  if (e.validFrom && today && today < e.validFrom) return false;
  if (e.validTo && today && today > e.validTo) return false;
  return true;
}

/** Picks the string for a language from a plain string or {ar,en}. */
export function pickText(v, lang) {
  if (!v) return '';
  if (typeof v === 'string') return v;
  return v[lang] || v.ar || v.en || '';
}

/**
 * Entries valid today grouped by store; an entry naming several stores appears under EACH of them (never merged).
 * Inside a store (store entries and bank entries share one list): the FIRST entry in file order that is flagged best
 * for that store (`best` or `bestFor` containing the store) goes first and is the only one marked; the rest keep file order.
 * Nothing is computed when none is flagged.
 */
export function activeByStore(entries, today) {
  const m = new Map();
  for (const e of entries) {
    if (!isActive(e, today)) continue;
    for (const st of e.stores || [e.store]) {
      if (!m.has(st)) m.set(st, []);
      m.get(st).push({ ...e, at: st, isBest: false, flagged: e.best === true || (e.bestFor || []).includes(st) });
    }
  }
  for (const [store, list] of m) {
    const i = list.findIndex((e) => e.flagged);
    if (i >= 0) { const [b] = list.splice(i, 1); b.isBest = true; list.unshift(b); }
    m.set(store, list);
  }
  return m;
}
