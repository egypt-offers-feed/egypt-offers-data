import { safeHttpUrl } from './model.js';
import { isValidFlyerPath } from './images.js';

/**
 * Ordered "source" candidates: srcUrl -> flyer (opened inside the app) -> srcWeb -> store page. Never guesses a URL.
 * Each candidate: {kind:'src'|'facebook'|'flyer'|'web'|'store', url}. Empty array => "unavailable".
 */
export function sourceCandidates(offer, storeInfo, dataBase) {
  const out = [];
  const direct = safeHttpUrl(offer.srcUrl);
  if (direct) out.push({ kind: 'src', url: direct });
  if (isValidFlyerPath(offer.flyerFile)) {
    out.push({ kind: 'flyer', url: dataBase + offer.flyerFile, page: offer.srcPage || '' });
  }
  const web = safeHttpUrl(offer.srcWeb);
  if (web) out.push({ kind: 'web', url: web });
  // A Facebook source opens the store's own Facebook page when the data provides it.
  const fb = storeInfo && storeInfo.facebook ? safeHttpUrl(storeInfo.facebook) : null;
  if (fb && offer.srcKind === 'facebook' && !direct) out.unshift({ kind: 'facebook', url: fb });
  const site = storeInfo && storeInfo.website ? safeHttpUrl(storeInfo.website) : null;
  if (site) out.push({ kind: 'store', url: site });
  return out;
}

/** Picks the first candidate whose URL is reachable. `check(url)` -> Promise<boolean>. Only flyers are checked. */
export async function resolveSource(candidates, check) {
  for (const c of candidates) {
    if (c.kind !== 'flyer') return c;
    try { if (await check(c.url)) return c; } catch { /* try next */ }
  }
  return null;
}
