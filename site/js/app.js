import { CONFIG } from '../config.js';
import { h, clear } from './dom.js';
import { icon } from './icons.js';
import { t, setLang, getLang, fmtNum, fmtMoneyNum, fmtUnitNum, fmtDiscount, fmtPctParens, fmtPct } from './i18n.js';
import { loadAll } from './data.js';
import { splitOffers, indexById, uniqueSorted, todayCairo, normalizeAr, withStoreFallbacks, isUpcoming, canShowUnit } from './model.js';
import { buildVocab, suggestQuery, setSynonymGroups } from './search.js';
import { applyFilters, compareByUnit, unitBases, genderOf, garmentOf, GENDER_TAGS, PRICE_BANDS } from './filters.js';
import { spriteStyle, flyerCropStyle, categoryIcon } from './images.js';
import { sourceCandidates, resolveSource } from './source.js';
import { emptyCart, addToCart, setQty, removeItem, cartCount, mergeCarts, groupCart, sanitizeCart, endingSoon } from './cart.js';
import { AuthService, validateEmail, validatePassword, normalizePhone, hasStoredSession } from './auth.js';
import { pullCart, pushCart } from './sync.js';
import { storeName, setStoreOverrides, detectBrand, STORE_EN, storeLatinHelp } from './brands.js';
import { dedupeOffers, groupProducts, similarTo, sameProductType, buildGroup, parseQty, qtyPrices } from './group.js';
import { unitLabel, sizeLabel, fmtDate, categoryLabel, COSM_SUB, deliveryLabel, phoneKindLabel } from './format.js';
import { nearestBranches, hasAnyCoordinates } from './geo.js';
import { captchaEnabled, mountCaptcha } from './captcha.js';
import { activeByStore, pickText, sourceHref } from './codes.js';
import { getState as pushState, enable as pushEnable, disable as pushDisable, resave as pushResave, savedStores, safeHash, resync as pushResync, takeResyncFlag, MAX_STORES } from './push.js';
import { all as notifAll, unread as notifUnread, markAllRead as notifMarkAll, clearAll as notifClearAll, clearIds as notifClearIds, setBadge as notifSetBadge } from './notif.js';

const PAGE = 60;
const $ = (id) => document.getElementById(id);
const ls = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* private mode */ } },
};
// A fresh visit starts on the offers that end soonest. It is the default order, not a choice in the sort list:
// the list itself stays the five the owner named.
const freshFilters = (sort = 'ending') => ({ q: '', store: '', category: '', cats: [], sub: '', minDiscount: 0, maxPrice: 0, onlyUnit: false, unitBasis: '', gender: '', garment: '', priceBand: '', stores: [], sort });

const S = {
  route: { name: 'offers', arg: '' }, data: null, all: [], groceries: [], clothing: [], cosmetics: [], groups: [], expired: 0, flagged: 0, merged: 0,
  byId: new Map(), today: todayCairo(), cart: emptyCart(), favs: [], auth: new AuthService(), loading: true,
  f: freshFilters(), shown: PAGE, syncMsg: '', installEvt: null, cmpMode: 'products', cmpCat: '', nearby: null, syncedFor: null, codes: [], codesUpdated: null,
};
window.__S = S; // for tests / debugging only
// ---- stores filter: the row carries two buttons, «المتاجر» and «كل الأقسام». Each opens one sliding strip under it.
// State is S.f.stores and S.f.cats (both lists); the sections offered always come from the chosen stores' offers.
// Both strips work the same way: a tap adds or removes, the chosen chips stay highlighted, the first chip clears.
// The filters survive opening an offer and coming back (sessionStorage, 30 minutes idle), and start clean after that.
const SF_ROWS = ['offers', 'cosmetics', 'stores']; // #/stores is the offers list with the stores strip open
const SF_KEEP = ['offers', 'cosmetics', 'clothes'];
const SF_TTL = 30 * 60 * 1000;
let sfOpen = ''; let sfSaved = {}; let sfTs = 0; let sfLast = ''; let sfScrollX = 0;
(function sfLoad() {
  try { const r = JSON.parse(sessionStorage.getItem('awfar-sf') || 'null'); if (r && Date.now() - r.ts < SF_TTL) { sfSaved = r.saved || {}; sfTs = r.ts; } } catch { /* private mode */ }
})();
function sfPersist() {
  const n = S.route.name; if (!SF_KEEP.includes(n)) return;
  sfSaved[n] = JSON.parse(JSON.stringify(S.f)); sfTs = Date.now();
  try { sessionStorage.setItem('awfar-sf', JSON.stringify({ ts: sfTs, saved: sfSaved })); } catch { /* private mode */ }
}
function sfRestore(name) {
  const base = freshFilters(name === 'clothes' ? 'price-asc' : 'ending');
  if (Date.now() - sfTs > SF_TTL) sfSaved = {};
  const s = SF_KEEP.includes(name) ? sfSaved[name] : null;
  if (!s) return base;
  sfTs = Date.now();
  const cats = Array.isArray(s.cats) ? [...s.cats] : (s.category ? [s.category] : []); // an older single section carries over
  return { ...base, ...s, stores: Array.isArray(s.stores) ? [...s.stores] : [], cats, category: '' };
}
function sfScoped(list) { const st = S.f.stores || []; return st.length ? list.filter((o) => st.includes(o.store)) : list; }
const sfCats = () => (Array.isArray(S.f.cats) ? S.f.cats : (S.f.cats = []));
function sfFixCat() { // a chosen section with no offer under the chosen stores must not stay behind as an empty list
  const cats = sfCats(); if (!cats.length) return;
  const have = new Set(sfScoped(listBase()).map((o) => o.category));
  const keep = cats.filter((c) => have.has(c));
  if (keep.length !== cats.length) S.f.cats = keep;
}
function sfClean() { // a remembered store that has no offers any more must not leave an empty list behind
  const have = new Set(listBase().map((o) => o.store));
  if ((S.f.stores || []).some((s) => !have.has(s))) { S.f.stores = S.f.stores.filter((s) => have.has(s)); sfFixCat(); }
}
function sfToggle(kind) {
  if (sfOpen === kind) {
    sfOpen = ''; renderChips();
    // a closed sheet must not leave the visitor on an address that looks like an open list
    if (location.hash === '#/stores') { try { history.replaceState(null, '', location.pathname + '#/offers'); } catch { /* ignore */ } }
    return;
  }
  sfOpen = kind; sfScrollX = 0; renderChips(); // a fresh open starts the strip at its beginning
}
function sfStoreChip() {
  const st = S.f.stores || [];
  const b = chip(h('span', { class: 'cl', text: st.length === 0 ? t('sf_stores') : t('sf_stores_n', { n: fmtNum(st.length) }) }), st.length > 0, () => sfToggle('store'));
  b.classList.add('sf-btn'); b.setAttribute('aria-expanded', String(sfOpen === 'store')); b.append(icon('chevD', 16));
  return b;
}
function sfCatChip() {
  const n = sfCats().length;
  const b = chip(h('span', { class: 'cl', text: n === 0 ? t('all_cats') : t('sf_cats_n', { n: fmtNum(n) }) }), n > 0, () => sfToggle('cat'));
  b.classList.add('sf-btn'); b.setAttribute('aria-expanded', String(sfOpen === 'cat')); b.append(icon('chevD', 16));
  return b;
}
function sfRenderPanel() {
  let p = $('sfpanel');
  if (!p) { p = h('div', { id: 'sfpanel', class: 'sfpanel' }); p.hidden = true; $('chips').after(p); }
  if (!SF_ROWS.includes(S.route.name) || !sfOpen || !S.data) { p.hidden = true; clear(p); sfLast = ''; sfScrollX = 0; return; }
  const same = sfLast === sfOpen;
  const old = p.querySelector('.sfstrip'); if (same && old) sfScrollX = old.scrollLeft;
  clear(p); p.hidden = false;
  const base = listBase();
  let strip;
  if (sfOpen === 'cat') {
    // the numbers stay those of the chosen stores: picking a section never moves them under the finger
    const counts = new Map();
    for (const o of sfScoped(base)) if (o.category) counts.set(o.category, (counts.get(o.category) || 0) + 1);
    const cats = sfCats();
    // one tap adds or removes a section: the chosen ones are a union, and each keeps its own count
    const flip = (c) => { S.f.cats = cats.includes(c) ? cats.filter((x) => x !== c) : [...cats, c]; refresh(); };
    strip = h('div', { class: 'sfstrip', role: 'group', 'aria-label': t('all_cats') },
      chip(t('sf_all'), cats.length === 0, () => { S.f.cats = []; refresh(); }),
      [...counts.entries()].sort((a, b) => b[1] - a[1]).map(([c, k]) => {
        const on = cats.includes(c);
        const b = chip(`${categoryLabel(c, lang())} (${fmtNum(k)})`, on, () => flip(c), on ? 'check' : null);
        b.setAttribute('aria-pressed', String(on)); return b;
      }));
  } else {
    const counts = new Map();
    for (const o of base) counts.set(o.store, (counts.get(o.store) || 0) + 1);
    const st = S.f.stores || [];
    // one tap applies at once: a store is added or removed, the row and the numbers follow immediately
    const flip = (s) => { S.f.stores = st.includes(s) ? st.filter((x) => x !== s) : [...st, s]; sfFixCat(); refresh(); };
    strip = h('div', { class: 'sfstrip', role: 'group', 'aria-label': t('sf_stores') },
      chip(t('sf_all_stores'), st.length === 0, () => { S.f.stores = []; sfFixCat(); refresh(); }),
      [...counts.entries()].sort((a, b) => b[1] - a[1]).map(([s, k]) => {
        const on = st.includes(s);
        const b = chip(`${sname(s)} (${fmtNum(k)})`, on, () => flip(s), on ? 'check' : null);
        b.setAttribute('aria-pressed', String(on)); return b;
      }),
      // A store with no live offer keeps its place in the row and says so (owner, 13 Dec 2026):
      // dropping it made the store look like it had vanished from the site.
      emptyStoreChips(counts));
  }
  p.append(strip);
  const on = strip.querySelector('.chip.on');
  if (same) strip.scrollLeft = sfScrollX;
  else if (on && on !== strip.firstChild) requestAnimationFrame(() => on.scrollIntoView({ inline: 'center', block: 'nearest' }));
  sfLast = sfOpen;
}
// a tap anywhere outside the row or the strip closes it; pointerdown so it answers a finger at once, click for the rest
const sfOutside = (e) => { if (sfOpen && !e.target.closest('#sfpanel, #chips')) { sfOpen = ''; renderChips(); } };
document.addEventListener('pointerdown', sfOutside, true);
document.addEventListener('click', sfOutside, true);
document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && sfOpen) { sfOpen = ''; renderChips(); } });


// ---------- persistence ----------
function loadCart() { try { S.cart = sanitizeCart(JSON.parse(ls.get('awfar-cart') || 'null')); } catch { S.cart = emptyCart(); } }
function saveCart() { ls.set('awfar-cart', JSON.stringify(S.cart)); scheduleSync(); renderChrome(); }
// Favorites live on the device only (owner's decision, 16 Dec 2026): the list holds offer ids, never a copy of the
// card, so a price that changed in the feed is the price the favorites page shows. An id the current data no longer
// carries (the offer ended) is simply not drawn; it stays saved in case the same offer comes back.
function loadFavs() {
  try {
    const raw = JSON.parse(ls.get('awfar-favs') || '[]');
    S.favs = Array.isArray(raw) ? [...new Set(raw.filter((x) => typeof x === 'string' && x).slice(0, 500))] : [];
  } catch { S.favs = []; }
}
function saveFavs() { ls.set('awfar-favs', JSON.stringify(S.favs)); }
const isFav = (id) => S.favs.includes(id);
function favOffers() {
  if (!S.favs.length) return [];
  const byId = new Map([...S.groceries, ...S.clothing].map((o) => [o.id, o]));
  return S.favs.map((id) => byId.get(id)).filter(Boolean);
}
function toggleFav(id) {
  const had = isFav(id);
  S.favs = had ? S.favs.filter((x) => x !== id) : [id, ...S.favs];
  saveFavs();
  toast(t(had ? 'fav_removed' : 'fav_added'));
  renderChrome(); renderView(true);
}
/** The heart on a card. It sits in the tools row with the other buttons, so it can never cover the price or the badge. */
function favBtn(o) {
  const on = isFav(o.id);
  const label = on ? t('a_unfav') : t('a_fav');
  const b = h('button', { class: 'ibtn tool favbtn' + (on ? ' on' : ''), type: 'button', 'aria-pressed': on ? 'true' : 'false', 'aria-label': label, title: label,
    onclick: (e) => { e.preventDefault(); e.stopPropagation(); toggleFav(o.id); } }, icon('heart', 20));
  const svg = b.querySelector('svg');
  if (svg && on) svg.setAttribute('fill', 'currentColor');
  return b;
}
let syncTimer = null;
function scheduleSync() {
  if (!S.auth.user || !S.auth.client) return;
  clearTimeout(syncTimer);
  syncTimer = setTimeout(async () => {
    try { await pushCart(S.auth.client, S.auth.user.id, S.cart); S.syncMsg = ''; } catch { S.syncMsg = 'auth_down'; }
    renderChrome();
  }, 800);
}
async function syncOnLogin() {
  if (!S.auth.user) return;
  try {
    const remote = await pullCart(S.auth.client, S.auth.user.id);
    S.cart = mergeCarts(S.cart, remote);
    ls.set('awfar-cart', JSON.stringify(S.cart));
    await pushCart(S.auth.client, S.auth.user.id, S.cart);
    S.syncMsg = '';
  } catch { S.syncMsg = 'auth_down'; }
  renderChrome(); renderView();
}

// ---------- theme / language ----------
function applyLang() {
  const l = getLang();
  document.documentElement.lang = l; document.documentElement.dir = l === 'ar' ? 'rtl' : 'ltr';
  document.title = t('site_title');
}
// English interface: no Arabic-Indic digit anywhere, including digits that come from the flyer data
// (addresses, opening hours, pack text). Arabic is untouched. One layer, applied to the whole document.
const AR_DIGITS = /[٠-٩۰-۹]/;
const toLatin = (s) => s.replace(/[٠-٩]/g, (d) => String(d.charCodeAt(0) - 0x0660)).replace(/[۰-۹]/g, (d) => String(d.charCodeAt(0) - 0x06F0));
function localizeNumbers(root) {
  if (getLang() !== 'en' || !root) return;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const jobs = []; let n;
  while ((n = walker.nextNode())) if (AR_DIGITS.test(n.nodeValue)) jobs.push(n);
  for (const t of jobs) t.nodeValue = toLatin(t.nodeValue);
}
const numObserver = new MutationObserver((muts) => {
  if (getLang() !== 'en') return;
  for (const m of muts) {
    if (m.type === 'characterData') { const v = m.target.nodeValue || ''; if (AR_DIGITS.test(v)) m.target.nodeValue = toLatin(v); }
    else for (const node of m.addedNodes) { if (node.nodeType === 3) { if (AR_DIGITS.test(node.nodeValue)) node.nodeValue = toLatin(node.nodeValue); } else if (node.nodeType === 1) localizeNumbers(node); }
  }
});
if (document.body) { numObserver.observe(document.body, { childList: true, subtree: true, characterData: true }); localizeNumbers(document.body); }
function applyTheme(mode) { if (mode) document.documentElement.setAttribute('data-theme', mode); else document.documentElement.removeAttribute('data-theme'); }

// ---------- data ----------
async function load(exact, ready) {
  S.loading = true; if (!S.data) renderView();
  const d = await (ready || loadAll({ exact }));
  S.data = d; S.loading = false; S.today = todayCairo();
  loadSynonymFile();
  if (d.offers) {
    d.stores = withStoreFallbacks(d.stores, d.offers);
    setStoreOverrides(d.stores);
    const sp = splitOffers(d.offers, S.today);
    // Offers with no source at all are not published (flagged for the data owner).
    const withSrc = (o) => o.hasSource || !!(d.stores.get(o.store) && d.stores.get(o.store).website);
    S.flagged = sp.groceries.filter((o) => !withSrc(o)).length + sp.clothing.filter((o) => !withSrc(o)).length;
    if (S.flagged) {
      const per = new Map(); for (const o of [...sp.groceries, ...sp.clothing]) if (!withSrc(o)) per.set(o.store, (per.get(o.store) || 0) + 1);
      const top = [...per.entries()].sort((a, b) => b[1] - a[1]).slice(0, 5).map(([k, n]) => `${k} (${n})`).join(', ');
      console.warn(`[awfar] ${S.flagged} offers have no source and were not published: ${top}`);
    }
    const dd = dedupeOffers(sp.groceries.filter(withSrc));
    S.merged = dd.merged; S.groceries = dd.offers;
    S.clothing = dedupeOffers(sp.clothing.filter(withSrc)).offers;
    S.cosmetics = S.groceries.filter((o) => o.isCosmetic);
    S.expired = sp.expired;
    S.byId = indexById(d.offers);
    S.groups = groupProducts(S.groceries).filter((g) => g && g.entries && g.entries.length);
    // only these can open «قارن»: the rest have no counterpart in the system
    S.cmpIds = new Set(); for (const g of S.groups) for (const id of g.ids) S.cmpIds.add(id);
  }
  S.codes = d.codes || []; S.codesUpdated = d.codesUpdated || null;
  bankSupplement();
  S.shown = PAGE;
  renderChrome(); renderView();
}

// ---------- helpers ----------
const money = (n) => `${fmtMoneyNum(n)} ${t('currency')}`;
const lang = () => getLang();
// The feed names stores in Arabic. In Arabic that is the name we show; in English the page shows the store's
// own Latin name through brands.js (the same map the catalog list uses), and falls back to the Arabic name
// when the store has none - a name is never invented (supervisor's report, 17 Dec 2026).
const sname = (s) => (getLang() === 'en' ? storeName(s) : s);
const sLatin = (s) => storeLatinHelp(s);

const OFFERS_TAB = { id: 'offers', ic: 'tag', label: 'nav_offers', show: true };
/** Visible tabs; Offers is always in the middle: the other visible tabs (fixed order) are split floor(k/2) before it, the rest after. */
function sections() {
  const flyerStores = magazineStores();
  const others = [
    { id: 'magazines', ic: 'book', label: 'nav_magazines', show: flyerStores.length > 0 },
    { id: 'compare', ic: 'scale', label: 'nav_compare', show: true },
    { id: 'cosmetics', ic: 'sparkle', label: 'nav_cosmetics', show: S.cosmetics.length > 0 },
    { id: 'clothes', ic: 'shirt', label: 'nav_clothes', show: S.clothing.length > 0 },
    { id: 'codes', ic: 'ticket', label: 'nav_codes', show: true },
    { id: 'cart', ic: 'cart', label: 'nav_cart', show: true },
  ].filter((x) => x.show);
  const before = Math.floor(others.length / 2);
  return [...others.slice(0, before), OFFERS_TAB, ...others.slice(before)];
}
/** The one tab that matches the route that is actually drawn (S.route comes from parseRoute(), so unknown hashes are already "offers"). */
function tabFor(r) {
  const n = r.name;
  if (n === 'offer' || n === 'nearby') return 'offers';
  if (n === 'cmpd') return 'compare';
  if (n === 'store') return magazineStores().some((m) => m.store === r.arg) ? 'magazines' : 'offers';
  return n;
}

// ---------- catalog pages: /catalog/<store-slug>/<flyer-slug>?page=N ----------
// An Arabic store name in a shared link is unreadable once WhatsApp encodes it, so every store that has a flyer
// carries a Latin slug. A store missing from this map simply gets no catalog link (the card hides the button).
const STORE_SLUGS = {
  'العثيم': 'alothaim', 'سبينس': 'spinneys', 'مترو ماركت': 'metro', 'هايبر بنده': 'panda',
  'لولو': 'lulu', 'كازيون': 'kazyon', 'زهران ماركت': 'zahran-market', 'بيت الجملة': 'beit-elgomla',
  'باسم ماركت': 'basem', 'هايبر وان': 'hyper-one', 'أولاد رجب': 'ragab', 'خير زمان': 'kheir-zaman',
  'سامي سلامة': 'samy-salama',
  'بيم': 'bim', 'كارفور': 'carrefour', 'سعودي ماركت': 'saudi', 'فتح الله ماركت': 'fathalla', 'سوپيكو': 'supeco',
  'رويال هاوس': 'royal-house', 'الفرجاني': 'farghaly',
  'الراية ماركت': 'alrayah-market',
  'رنين': 'raneen',
  'حلال ماركت': 'halal-market',
  'هايبر إيجل': 'hyper-eagle',
  'هايبر أسواق الشرقية': 'hyper-aswaq-el-sharqiya',
};
const storeSlug = (name) => STORE_SLUGS[name] || '';
// A magazine folder in the data repo carries its own Latin slug, and a shared /catalog link uses that folder slug;
// those two stores' folder names differ from the short slug above, so the link still has to resolve to a store.
const SLUG_ALIASES = { 'abdullah-alothaim-markets': 'العثيم', 'royal-house-supermarket': 'رويال هاوس' };
const storeBySlug = (slug) => Object.keys(STORE_SLUGS).find((n) => STORE_SLUGS[n] === slug) || SLUG_ALIASES[slug] || '';
/** Page images come from jsDelivr pinned to the data commit: a new snapshot is a new URL, so a replaced page is never served stale. */
// Pages load from raw.githubusercontent at the pinned commit: jsDelivr answers 403 for files it has not cached once
// the data repo passes its 50 MB package limit. jsDelivr stays as the fallback when raw fails.
// Every page a magazine can show ships with the site (build/pages/<page path folded>.jpg, copied at build
// time, same file, same quality), so reading a magazine never waits on raw.githubusercontent. A page that is
// missing here still falls back to the remote URL in the viewer's retry chain below.
const pageFile = (file) => '/pages/' + String(file).replace(/[^\w.-]+/g, '_');
const flyerUrl = (file) => pageFile(file);
// Store covers ship with the site (build/covers/<flyer basename>.webp, made at build time), so the المحلات grid
// does not depend on raw.githubusercontent for its first paint. A missing file falls back to the flyer URL.
const coverUrl = (file) => '/covers/' + String(file).replace(/[^\w.-]+/g, '_').replace(/\.[^.]+$/, '') + '.webp';
const flyerAltUrl = (file) => (CONFIG.flyerCommit ? CONFIG.flyerCdn + CONFIG.flyerCommit + '/' : CONFIG.dataBase) + file;
const fileSlug = (f) => String(f).replace(/^.*\//, '').replace(/\.[a-z0-9]+$/i, '');
/** The shareable page of one offer: its store, its flyer edition, and its page inside that store's magazine. */
function catalogHref(o) {
  if (!o || !o.flyerFile) return '';
  const mag = magazineStores().find((x) => x.store === o.store); if (!mag) return '';
  const ed = mag.editionOf.get(o.flyerFile); if (!ed) return '';
  // The store's short slug wins: a declared magazine names its own folder slug (royal-house-supermarket), and
  // that long path answers 301 to /magazines/ instead of opening the edition (checked on live, 13 Dec 2026).
  const slug = storeSlug(o.store) || ed.storeSlug; if (!slug) return '';
  const i = ed.index.get(o.flyerFile);
  // the page's place in its edition (p01 is page 1); the data's printed page number only when the file is unknown
  return `/catalog/${slug}/${ed.key}?page=${i === undefined ? (o.pageNo || 1) : i + 1}`;
}
function catalogRoute() {
  const m = /^\/catalog\/([a-z0-9-]+)\/([a-z0-9-]+)\/?$/.exec(location.pathname);
  if (!m) return null;
  const n = parseInt(new URLSearchParams(location.search).get('page') || '1', 10);
  return { slug: m[1], flyer: m[2], store: storeBySlug(m[1]), page: Number.isFinite(n) && n > 0 ? n : 1 };
}
/** Open one flyer edition at a page (1-based). The edition, not the store, decides which pages are shown. */
function openCatalog(storeName, editionKey, page, opts = {}) {
  const mag = magazineStores().find((x) => x.store === storeName);
  if (!mag) return false;
  const ed = mag.editions.find((x) => x.key === editionKey);
  if (!ed || !ed.pages.length) return false;
  const i = Math.min(Math.max(1, page), ed.pages.length) - 1;
  // the shared link shows what it opens: store, page and total of that edition
  document.title = `${sname(storeName)} · ${t('page_x_of_y', { x: fmtNum(i + 1), y: fmtNum(ed.pages.length) })} | ${t('appName')}`;
  openFlyer(null, ed.pages[i], storeName, { ...opts, page: i, pages: ed.pages });
  return true;
}
/** The card's «المصدر» button: our own magazine, at the page this offer was cut from. */
function openCatalogPage(o) {
  const href = catalogHref(o);
  if (!href) { toast(t('source_none', { s: sname(o.store) }), 'warn'); return; }
  const mag = magazineStores().find((x) => x.store === o.store);
  const ed = mag && mag.editionOf.get(o.flyerFile);
  if (!ed) { toast(t('source_failed'), 'warn'); return; }
  history.pushState({ viewer: 1 }, '', href);
  openCatalog(o.store, ed.key, ed.index.get(o.flyerFile) + 1, { push: false });
}
/** A shared /catalog link opens the magazine straight away; an unknown store or flyer falls back to the store page. */
function openCatalogFromUrl() {
  const cat = catalogRoute(); if (!cat) return false;
  if (!cat.store) { location.replace('/#/offers'); return true; }
  if (openCatalog(cat.store, cat.flyer, cat.page, { push: false, leave: true })) return true;
  // An edition the data still declares but no live offer points at (an opening flyer whose offers have ended) was
  // unreachable: the store's editions are built from the offers, so the edition was missing and the shared link fell
  // through to the store page. The magazines index is the authority for an edition and its pages, so the link is
  // opened from there (owner's order, 19 Dec 2026: match by the index, not by the folder name).
  if (openCatalogFromIndex(cat.store, cat.flyer, cat.page)) return true;
  location.replace('/#/store/' + encodeURIComponent(cat.store)); // an edition that no longer exists: the store page
  return true;
}
/** Open an edition straight from magazines/index.json: the entry's own pages, matched to the store the URL names. */
function openCatalogFromIndex(storeName, editionKey, page) {
  const entry = magazinesIndex().find((d) => d.key === editionKey && (SLUG_ALIASES[d.storeSlug] || storeBySlug(d.storeSlug) || '') === storeName);
  if (!entry || !entry.pages.length) return false;
  const i = Math.min(Math.max(1, page), entry.pages.length) - 1;
  document.title = `${sname(storeName)} · ${t('page_x_of_y', { x: fmtNum(i + 1), y: fmtNum(entry.pages.length) })} | ${t('appName')}`;
  openFlyer(null, entry.pages[i], storeName, { push: false, leave: true, page: i, pages: entry.pages });
  return true;
}

let magCache = null;
/** Magazines the data repo declares: "store-slug/edition-slug" -> page count + folder. A page is <dir>/p01.jpg ... */
function magazinesIndex() {
  const raw = S.data && S.data.magazines;
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return [];
  const out = [];
  for (const [key, v] of Object.entries(raw)) {
    const cut = key.indexOf('/');
    if (cut < 1 || !v || typeof v !== 'object') continue;
    const storeSlug = key.slice(0, cut), edition = key.slice(cut + 1);
    const dir = typeof v.dir === 'string' && v.dir ? v.dir : `magazines/${key}`;
    const n = Number(v.pages) || 0;
    if (!n || !edition) continue;
    // An edition whose pages were pruned has no page to show: its card, its catalog link and its sitemap entry all
    // go. It stayed in the index with a page count, so a pruned edition still answered a URL with a blank shell
    // (owner's report, 19 Dec 2026).
    if (Number(v.pagesRemoved) >= n && Number(v.pagesRemoved) > 0) continue;
    const pages = Array.from({ length: n }, (_, i) => `${dir}/p${String(i + 1).padStart(2, '0')}.jpg`);
    // The card's cover is the page the build picked: an edition can open with an advertising strip (a wide
    // banner that is not a cover), and the first portrait page is the edition's real face. The reader still
    // opens the edition on page 1; only the card uses this page.
    const cover = typeof v.cover === 'string' && /^p\d+\.jpg$/.test(v.cover) ? `${dir}/${v.cover}` : '';
    out.push({ key: edition, storeSlug, dir, pages, cover, note: typeof v.note === 'string' ? v.note : '' });
  }
  return out;
}
/**
 * The text list under the store cards: one line per magazine edition the data declares, newest first.
 * Every part of a line comes from the data itself: the store from the offers that belong to the edition,
 * the date line those offers carry, and the edition name exactly as magazines/index.json keys it. An
 * edition whose pages were published without offers has no dates to show, and says so instead of guessing.
 */
/**
 * The edition's own note (where it applies, or what it covers), exactly as magazines/index.json writes it.
 * A card shows it so a branch-only flyer is never read as a chain-wide price.
 */
let editionNotesSrc = null;
let editionNotesMap = [];
function editionNote(o) {
  if (!o || !o.flyerFile) return '';
  if (editionNotesSrc !== S.data) {
    editionNotesSrc = S.data;
    editionNotesMap = [];
    const raw = S.data && S.data.magazines;
    if (raw && typeof raw === 'object' && !Array.isArray(raw)) {
      for (const [key, v] of Object.entries(raw)) {
        if (!v || typeof v !== 'object' || typeof v.note !== 'string' || !v.note) continue;
        editionNotesMap.push([String(v.dir || ('magazines/' + key)).replace(new RegExp('/$'), ''), v.note]);
      }
    }
  }
  const f = String(o.flyerFile);
  for (const [dir, note] of editionNotesMap) if (f === dir || f.startsWith(dir + '/')) return note;
  return '';
}
function magazineEditions() {
  const idx = magazinesIndex();
  const byDir = new Map();
  for (const d of idx) byDir.set(d.dir, { key: d.key, storeSlug: d.storeSlug, store: '', start: '', end: '', text: '', n: 0 });
  for (const o of [...S.groceries, ...S.clothing]) {
    if (!o.flyerFile) continue;
    const d = idx.find((x) => o.flyerFile === x.dir || o.flyerFile.startsWith(x.dir + '/'));
    if (!d) continue;
    const e = byDir.get(d.dir);
    e.n++;
    if (!e.store) e.store = o.store;
    if (o.startDate && (!e.start || o.startDate < e.start)) e.start = o.startDate;
    if (o.endDate && (!e.end || o.endDate > e.end)) e.end = o.endDate;
    if (!e.text && o.dateText) e.text = o.dateText;
  }
  return [...byDir.values()].sort((a, b) => (b.start || '').localeCompare(a.start || '') || a.key.localeCompare(b.key));
}
/** The English name a line shows: the app's own store map first, then the data's own store slug, so no name is invented. */
function editionStoreName(e, lang) {
  if (lang !== 'en') return e.store ? sname(e.store) : e.storeSlug;
  const mapped = e.store ? STORE_EN[e.store] : '';
  if (mapped) return mapped;
  return String(e.storeSlug || '').split('-').filter(Boolean).map((w) => w.charAt(0).toUpperCase() + w.slice(1)).join(' ');
}
/** The date line in the current language: the flyer's own wording in Arabic, the data's two dates in English. */
function editionDates(e, lang) {
  if (lang !== 'en') return e.text || (e.start ? t('ed_from_to', { a: fmtDate(e.start, 'ar'), b: fmtDate(e.end || e.start, 'ar') }) : t('dates_unavailable'));
  if (!e.start) return t('dates_unavailable');
  return e.end && e.end !== e.start
    ? t('ed_from_to', { a: fmtDate(e.start, 'en'), b: fmtDate(e.end, 'en') })
    : t('ed_from', { a: fmtDate(e.start, 'en') });
}
/**
 * The Arabic name and store of each magazine edition, copied from the source flyer's own Arabic page.
 * English keeps the edition slug the data carries; Arabic shows these titles as they are, without a date
 * inside them, because the dates already have their own line in the list.
 */
const EDITION_AR = {
  "abdullah-alothaim-markets/arab-roastery-opening-al-lebini-haram": { t: "افتتاح محمصة العرب – اللبيني الهرم", s: "أسواق عبدالله العثيم" },
  "abdullah-alothaim-markets/grand-opening-offers-al-lebini-10-december": { t: "عروض الافتتاح الكبير – اللبيني", s: "أسواق عبدالله العثيم" },
  "abdullah-alothaim-markets/new-year-21-december-2-january": { t: "عروض ٢١ ديسمبر – ٢ يناير", s: "العثيم" },
  "alrayah-market/crazy-hour-1": { t: "عرض الساعة — كريزي آور", s: "الراية ماركت" },
  "alrayah-market/hello-winter-16-december": { t: "أهلًا بالشتا", s: "الراية ماركت" },
  "alrayah-market/midweek-offers": { t: "عروض منتصف الأسبوع", s: "الراية ماركت" },
  "alrayah-market/weekend-offers": { t: "عروض نهاية الأسبوع", s: "الراية ماركت" },
  "alrayah-market/wholesale-offers-18-december": { t: "وفّر أكتر واشتري بالكرتونة", s: "الراية ماركت" },
  "awlad-ragab/happy-new-year-offers": { t: "عروض ٢٤ ديسمبر – ١٠ يناير", s: "أولاد رجب" },
  "awlad-ragab/merry-christmas-10-december": { t: "ميري كريسماس", s: "أولاد رجب" },
  "bassem-market/bottled-water-weekend-deals-mokattam": { t: "عروض المياه — فرع المقطم", s: "باسم ماركت" },
  "bassem-market/new-year-offers-cairo-branches": { t: "عروض ٢٤ ديسمبر – ١٠ يناير", s: "باسم ماركت" },
  "bassem-market/winter-offers-sharm-el-sheikh-10-december": { t: "عروض ١٠ ديسمبر – ٢٧ ديسمبر", s: "باسم ماركت" },
  "beit-elgomla/chocolate-festival": { t: "مهرجان الشوكولاتة", s: "بيت الجملة" },
  "beit-elgomla/fresh-food-offers": { t: "أختيارات فريش وعروض تستاهل", s: "بيت الجملة" },
  "beit-elgomla/fresh-food-offers-7-december": { t: "عروض الفريش – ٧ ديسمبر", s: "بيت الجملة" },
  "beit-elgomla/seafood-meals-delta-landmark": { t: "طعم البحر — طازة كل يوم", s: "بيت الجملة" },
  "beit-elgomla/winter-offers-15-december": { t: "عروض الشتاء — ١٥ ديسمبر", s: "بيت الجملة" },
  "beit-elgomla/winter-offers-delta-landmark": { t: "عروض الشتاء — دلتا لاند مارك", s: "بيت الجملة" },
  "beit-elgomla/winter-savings": { t: "عروض توفير الشتاء", s: "بيت الجملة" },
  "beit-elgomla/year-end-clearance-alexandria": { t: "نهاية العام — الإسكندرية", s: "بيت الجملة" },
  "beit-elgomla/year-end-clearance-cairo-shibin-el-kom": { t: "نهاية العام — القاهرة وشبين الكوم", s: "بيت الجملة" },
  "beit-elgomla/weekend-offers": { t: "الويك إند أحلى مع عروض بيت الجملة", s: "بيت الجملة" },
  "bim-egypt/chef-meat-fresh-beef-offers": { t: "عرض ٣ أيام — لحوم بلدي", s: "بيم" },
  "bim-egypt/super-savings-on-essentials": { t: "عروض احتياجات البيت", s: "بيم" },
  "bim-egypt/two-day-bili-bili-white-eggs-offer": { t: "عرض يومين — بيض أبيض بيلي بيلي", s: "بيم" },
  "bim-egypt/two-day-pantry-essentials": { t: "عرض يومين — احتياجات البيت", s: "بيم" },
  "bim-egypt/weekend-cleaning-baby-care-offers": { t: "ماتشيش هم الشتا — حفاضات أطفال", s: "بيم" },
  "bim-egypt/weekend-fresh-produce-offers": { t: "عرض ٣ أيام — فاكهة طازة", s: "بيم" },
  "bim/fireway-frozen-meat-offers": { t: "عرض ٣ أيام — لحوم بدون صويا", s: "بيم" },
  "bim/super-savings": { t: "كل احتياجات البيت تحت البيت", s: "بيم" },
  "bim/weekend-offers-10-december": { t: "عروض نهاية الأسبوع - 10 ديسمبر", s: "بيم" },
  "bim/weekly-home-essentials": { t: "عروض البيت — تنظيف وإضاءة", s: "بيم" },
  "bim/weekly-household-essentials-7-december": { t: "عروض الأسبوع على احتياجات البيت – ٧ ديسمبر", s: "بيم" },
  "carrefour/avenue-95-branch-opening-offers": { t: "افتتاح فرع أفنيو ٩٥", s: "كارفور" },
  "carrefour/christmas-offers-13-december": { t: "عروض الكريسماس", s: "كارفور" },
  "carrefour/fish-festival": { t: "مهرجان الأسماك", s: "كارفور" },
  "carrefour/fresh-food-offers-4": { t: "عروض أكثر كل يوم — ٢١–٢٣ ديسمبر", s: "كارفور" },
  "carrefour/kayan-city-branch-opening-offers": { t: "افتتاح فرع كيان سيتي", s: "كارفور" },
  "carrefour/share-member-prices-december": { t: "أسعار شير — عروض ديسمبر", s: "كارفور" },
  "carrefour/weekend-fresh-food-offers": { t: "عروض أكثر كل يوم — ٢٤–٢٧ ديسمبر", s: "كارفور" },
  "carrefour/weekend-home-furniture-offers": { t: "عروض آخر سنة", s: "كارفور" },
  "carrefour/weekend-home-furniture-offers-10-december": { t: "عروض نهاية الأسبوع على الأثاث ومستلزمات المنزل - 10 ديسمبر", s: "كارفور" },
  "carrefour/weekend-offers-selected-stores-11-december": { t: "عروض نهاية الأسبوع في فروع مختارة – ١١ ديسمبر", s: "كارفور" },
  "carrefour/year-end-offers": { t: "عروض آخر السنة", s: "كارفور" },
  "el-fergany-market/winter-offers-10-december": { t: "أقوى عروض الشتاء – 10 ديسمبر", s: "الفرجاني ماركت" },
  "el-fergany-market/year-end-discounts": { t: "نهاية العام في الفرجاني", s: "الفرجاني" },
  "fathalla-market/egp-100-housewares-offers": { t: "عروض ١٠٠ جنيه", s: "فتح الله" },
  "fathalla-market/galaxy-z-fold8-free-gifts": { t: "جالاكسي Z فولد ٨ — اشتري الآن", s: "فتح الله ماركت" },
  "fathalla-market/household-grocery-offers-15-december": { t: "البيت طالب إيه؟", s: "فتح الله ماركت" },
  "fathalla-market/new-year-fish-offers": { t: "عروض رأس السنة — أسماك", s: "فتح الله ماركت" },
  "fathalla-market/peros-laundry-pods-offers": { t: "كبسولات بيروس لغسيل الملابس", s: "فتح الله ماركت" },
  "fathalla-market/weekend-offers": { t: "عروض الويكند", s: "فتح الله ماركت" },
  "fathalla-market/winter-needs-this": { t: "عروض ١٨ ديسمبر – ٣١ ديسمبر", s: "فتح الله ماركت" },
  "fathalla-market/year-end-appliance-offers": { t: "عروض الأجهزة الكهربائية", s: "فتح الله ماركت" },
  "halal/weekly-offers-1": { t: "عروض أسبوعية — خصم حتى ٥٠٪", s: "حلال ماركت" },
  "halal/one-day-luna-personal-care-offer": { t: "عرض اليوم — مجموعة لونا", s: "حلال ماركت" },
  "halal/one-day-remas-land-cheese-offer": { t: "عرض اليوم — جبنة ريماس لاند", s: "حلال ماركت" },
  "hyper-aswaq-el-sharqiya/weekend-deals-ghamra": { t: "عروض غمرة", s: "هايبر أسواق الشرقية" },
  "hyper-eagle/christmas-offers": { t: "أقوى العروض من هايبر النسر", s: "هايبر إيجل" },
  "hyper-eagle/christmas-weekend-dairy-deli-deals": { t: "عروض كريسماس نهاية الأسبوع", s: "هايبر إيجل" },
  "hyper-one/christmas-new-year-feast": { t: "عرض الكريسماس — ديك رومي", s: "هايبر وان" },
  "hyper-one/golden-days-second-edition": { t: "الأيام الذهبية – الإصدار الثاني", s: "هايبر وان" },
  "hyper-one/golden-days-weekend-mobile-offers-10-december": { t: "عروض موبايلات ويك إند الأيام الذهبية – ١٠ ديسمبر", s: "هايبر وان" },
  "hyper-one/mobile-christmas-savings-16-december": { t: "عروض الموبايلات — الكريسماس", s: "هايبر وان" },
  "hyper-one/screens-christmas-savings-18-december": { t: "عروض ١٨ ديسمبر – ٢٥ ديسمبر", s: "هايبر وان" },
  "hyper-one/winter-deals": { t: "توفير الشتاء", s: "هايبر وان" },
  "hyper-panda/weekend-offers-3": { t: "عروض نهاية الأسبوع", s: "هايبر بنده" },
  "hyper-panda/weekend-offers-ricon-plaza-mall": { t: "عروض الويكند — ريكن بلازا", s: "هايبر بنده" },
  "hyper-panda/year-end-and-new-year-savings-16-december": { t: "نهاية العام والسنة الجديدة", s: "هايبر بنده" },
  "kazyon/fresh-offers-10-december": { t: "عروض الطازج - 10 ديسمبر", s: "كازيون" },
  "kazyon/fresh-produce-dates-deals": { t: "فرش كازيون — خضار وفاكهة", s: "كازيون" },
  "kazyon/marjana-oil-special-offer": { t: "عروض رأس السنة — زيت مرجانة", s: "كازيون" },
  "kazyon/one-day-offer-9-december": { t: "عرض اليوم الواحد – ٩ ديسمبر", s: "كازيون" },
  "kazyon/one-day-offer-crystal-sunflower-oil": { t: "عرض اليوم الواحد — زيت كريستال", s: "كازيون" },
  "kazyon/one-day-savings": { t: "عرض اليوم — لبن بشاير ١ لتر", s: "كازيون" },
  "kazyon/one-day-savings-1": { t: "عرض اليوم — تونة صن شاين", s: "كازيون" },
  "kazyon/price-smash-offers-1": { t: "تعظيم الأسعار — ٥ أيام", s: "كازيون" },
  "kazyon/sweets-offers": { t: "أحلى سهرة بأوفر سعر", s: "كازيون" },
  "kazyon/weekly-price-surprise": { t: "مفاجآت أسعار", s: "كازيون" },
  "kazyon/weekly-savings-8-december": { t: "توفيرات الأسبوع – ٨ ديسمبر", s: "كازيون" },
  "kheir-zaman/new-year-savings-16-to-31-december": { t: "عروض ١٦ ديسمبر – ٣١ ديسمبر", s: "خير زمان" },
  "kheir-zaman/year-end-savings-december": { t: "عروض نهاية السنة", s: "خير زمان" },
  "lulu/anniversary-offers-2": { t: "عيد ميلاد لولو الحادي عشر", s: "لولو" },
  "lulu/exclusive-offers-park-mall-9-december": { t: "عروض حصرية – بارك مول", s: "اللولو" },
  "lulu/ramadan-savers-2": { t: "أهلًا رمضان – التوفير", s: "اللولو" },
  "lulu/ramadan-weekend-offers": { t: "أهلًا رمضان — نهاية الأسبوع", s: "لولو" },
  "lulu/seasonal-delights-9-december": { t: "عروض احتفالية – ٩ ديسمبر", s: "اللولو" },
  "metro/surprise-savings-16-to-31-december": { t: "عروض ١٦ ديسمبر – ٣١ ديسمبر", s: "مترو ماركت" },
  "metro/weekend-offers": { t: "عرض الويكند", s: "مترو ماركت" },
  "raneen/bags-offers-1": { t: "اختار شنطتك بأوفر سعر", s: "رنين" },
  "raneen/clothing-and-footwear-deals": { t: "خصومات على الملابس والأحذية — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/friday-textile-fashion-footwear-deals": { t: "أقوى العروض على المنسوجات والملابس والأحذية", s: "رنين" },
  "raneen/flash-sale-hourly-deals-3": { t: "عرض الساعة — ٣ نوافذ حتى ١٠ مساءً", s: "رنين" },
  "raneen/january-kitchenware-savings": { t: "خصومات قوية على منتجات المطبخ — ٢٥–٢٦ ديسمبر", s: "رنين" },
  "raneen/january-savings-sheikh-zayed": { t: "عروض يناير في فرع الشيخ زايد", s: "رنين" },
  "raneen/january-curtains-home-textiles": { t: "عروض يناير — المفروشات والستائر", s: "رنين" },
  "raneen/january-furniture-mattress-offers": { t: "عروض يناير — الأثاث والمراتب", s: "رنين" },
  "raneen/january-electrical-appliance-offers": { t: "عروض يناير — الأجهزة الكهربائية", s: "رنين" },
  "raneen/january-kitchenware-offers": { t: "عروض يناير — أدوات المطبخ", s: "رنين" },
  "raneen/january-home-decor-offers": { t: "عروض يناير — ديكور المنزل", s: "رنين" },
  "hyper-one/winter-deals-savoury-grocery-offers": { t: "عروض الشتاء — بقالة وأطعمة مالحة", s: "هايبر وان" },
  "raneen/curtains-home-furnishings": { t: "خصومات المفروشات والستائر — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/curtains-home-textiles": { t: "خصومات المفروشات والستائر — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/egp-200-home-essentials-offer": { t: "منتجات تكمل بيتك بـ٢٠٠ جنيه", s: "رنين" },
  "raneen/flash-sale-hourly-deals-1": { t: "عرض الساعة — من ٣ إلى ٤ مساءً", s: "رنين" },
  "raneen/flash-sale-hourly-deals-2": { t: "عرض الساعة — عروض يناير وأكثر", s: "رنين" },
  "raneen/furniture-offers": { t: "خصومات قوية على الأثاث — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/furniture-rugs-and-mattress-deals": { t: "خصومات المنسوجات والأثاث — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/furniture-rugs-mattress-discounts-20-december": { t: "خصومات المنسوجات والأثاث — ٢٠–٢٣ ديسمبر", s: "رنين" },
  "raneen/home-decor-discounts-20-december": { t: "بيتك يستاهل لمسة ديكور مميزة — ٢٠–٢٣ ديسمبر", s: "رنين" },
  "raneen/home-textiles-curtains-discounts-20-december": { t: "خصومات المفروشات والستائر — ٢٠–٢١ ديسمبر", s: "رنين" },
  "raneen/household-picks-at-egp-50-and-100": { t: "حاجات البيت من ٥٠ لـ١٠٠ جنيه", s: "رنين" },
  "raneen/kids-toys-bags": { t: "عروض الشنط وألعاب الأطفال — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/kids-toys-bags-offers": { t: "عروض الشنط وألعاب الأطفال — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/kids-toys-needs": { t: "كل احتياجات طفلك بأسعار مميزة — ٢٤–٢٨ ديسمبر", s: "رنين" },
  "raneen/kitchen-products-discounts-20-december": { t: "خصومات قوية على منتجات المطبخ — ٢٠–٢٣ ديسمبر", s: "رنين" },
  "raneen/kitchenware-deals": { t: "خصومات قوية على منتجات المطبخ — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/mobiles-accessories-discounts-20-december": { t: "عروض الموبايلات والإكسسوارات — ٢٠–٢٣ ديسمبر", s: "رنين" },
  "raneen/new-year-mobile-phones-electronics-offers": { t: "عروض يناير — الموبايلات", s: "رنين" },
  "raneen/new-year-savings": { t: "عروض يناير عندنا وأكثر", s: "رنين" },
  "raneen/second-appliance-at-half-price": { t: "جهازك الثاني بنص السعر — ٥٠٪", s: "رنين" },
  "raneen/sheikh-zayed-branch-offers": { t: "عروض متتفوتش في فرع الشيخ زايد — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/toys-offers": { t: "كل احتياجات طفلك بأسعار مميزة — ٢٢–٢٣ ديسمبر", s: "رنين" },
  "raneen/winter-home-savings-17-to-23-december": { t: "خصومات تدفى بيتك", s: "رنين" },
  "raneen/year-end-clothing-footwear-deals": { t: "خصومات على الملابس والأحذية — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-electrical-appliance-deals": { t: "عروض الأجهزة الكهربائية — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-electrical-appliance-offers": { t: "عروض الأجهزة الكهربائية — ٢٠–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-furniture-deals": { t: "خصومات قوية على الأثاث — ٢٤–٢٨ ديسمبر", s: "رنين" },
  "raneen/year-end-home-decor-deals": { t: "بيتك يستاهل لمسة ديكور مميزة — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-home-textiles-furnishings": { t: "خصومات المنسوجات والأثاث — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-kitchenware-deals": { t: "خصومات قوية على منتجات المطبخ — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-mobile-phones-accessories-deals": { t: "عروض الموبايلات والإكسسوارات — ٢٤–٢٦ ديسمبر", s: "رنين" },
  "raneen/year-end-offers-sheikh-zayed": { t: "عروض متتفوتش في فرع الشيخ زايد — ٢٠–٢٣ ديسمبر", s: "رنين" },
  "royal-house-supermarket/10-days-offers-1": { t: "عروض ١٠ أيام", s: "رويال هاوس" },
  "royal-house-supermarket/monthly-magazine-offers": { t: "عروض ٢٥ ديسمبر – ٢٠ يناير", s: "رويال هاوس" },
  "royal-house-supermarket/monthly-offers": { t: "العروض الشهرية", s: "رويال هاوس سوبر ماركت" },
  "royal-house-supermarket/weekend-offers": { t: "عروض الويكند", s: "رويال هاوس" },
  "saudi/daily-home-care-30-november": { t: "عناية يومية للبيت", s: "سعودي سوبر ماركت" },
  "spinneys/dokki-opening-offers-16-december": { t: "عروض الافتتاح — الفرع رقم ٣٦", s: "سبينس" },
  "spinneys/extra-weekly-offers-9-december": { t: "عروض إكسترا الأسبوعية – ٩ ديسمبر", s: "سبينس سوبرماركت" },
  "spinneys/extra-weekly-poultry-picks": { t: "عرض اكسترا الأسبوعي — الدواجن", s: "سبينس" },
  "spinneys/fish-festival": { t: "مهرجان الأسماك", s: "سبينس" },
  "spinneys/interest-free-instalments-december-weekends": { t: "تقسيط ٦ شهور بدون فوائد", s: "سبينس" },
  "spinneys/new-year-offers": { t: "عروض رأس السنة", s: "سبينس سوبرماركت" },
  "supeco/new-damietta-branch-opening-offers": { t: "افتتاح فرع دمياط الجديدة", s: "سوپيكو" },
  "supeco/year-end-savings-16-to-31-december": { t: "توفير آخر السنة مع عم السوق", s: "سوپيكو" },
  "zahran-market/app-exclusive-offers": { t: "عروض تطبيق زهران ماركت", s: "زهران ماركت" },
  "zahran-market/big-saving-3-december": { t: "عروض التوفير الكبير – ٣ ديسمبر", s: "زهران ماركت" },
  "zahran-market/happy-new-year": { t: "عروض ٢٤ ديسمبر – ٩ يناير", s: "زهران ماركت" }
};
function editionsList() {
  const rows = magazineEditions();
  if (!rows.length) return null;
  const lang = getLang();
  return h('div', { class: 'edlist' },
    h('div', { class: 'edhead-row' }, h('h2', { class: 'edhead', text: t('editions_title') })),
    rows.map((e) => {
      const ar = lang === 'ar' ? EDITION_AR[e.storeSlug + '/' + e.key] : null;
      const storeLabel = ar && ar.s ? ar.s : editionStoreName(e, lang);
      const titleLabel = ar && ar.t ? ar.t : e.key.replace(/-/g, ' ');
      const inner = [
        h('span', { class: 'edtitle' }, h('strong', { text: storeLabel }), h('span', { class: 'edname dim', text: titleLabel })),
        h('span', { class: 'eddates' + (editionDates(e, lang) === t('dates_unavailable') ? ' dim' : ''), text: editionDates(e, lang) }),
      ];
      // An edition row opens that edition, not the store's whole magazine: the row names one flyer, so it
      // must show that flyer's own pages (owner's report, 14 Dec 2026: «كازيون One Day» opened 30 pages).
      return e.store
        ? h('a', {
            class: 'edrow', href: '#/store/' + encodeURIComponent(e.store),
            onclick: (ev) => {
              if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button) return; // a new tab keeps the plain link
              ev.preventDefault();
              if (!openCatalog(e.store, e.key, 1)) go('#/store/' + encodeURIComponent(e.store));
            },
          }, ...inner)
        : h('div', { class: 'edrow' }, ...inner);
    }));
}
function magazineStores() {
  // Built once per data load: every card asks for its catalog link, so this must not rescan 4000 offers each time.
  if (magCache && magCache.data === S.data) return magCache.list;
  const m = new Map();
  for (const o of [...S.groceries, ...S.clothing]) {
    // A store is listed when it has flyer pages OR offers that came from a shop listing instead of a flyer:
    // the count is every published offer with a source, and only offers with a flyer page add a page.
    if (!o.flyerFile && !o.hasSource) continue;
    if (!m.has(o.store)) m.set(o.store, { store: o.store, files: new Set(), offers: [] });
    const e = m.get(o.store); if (o.flyerFile) e.files.add(o.flyerFile); e.offers.push(o);
  }
  // A magazine the data declares is authoritative for its edition's pages and page order; anything else
  // (an older single flyer page) becomes its own edition, named by its edition slug or by the flyer id.
  const idx = magazinesIndex();
  const declaredFor = (file) => idx.find((d) => file === d.dir || file.startsWith(d.dir + '/')) || null;
  const num = (f) => Number((/(\d+)/.exec(f) || [0, 0])[1]);
  const list = [...m.values()].map((e) => {
    const byKey = new Map();
    const editions = [];
    for (const o of e.offers) {
      if (!o.flyerFile) continue;
      const d = declaredFor(o.flyerFile);
      const key = d ? d.key : (o.flyer || fileSlug(o.flyerFile));
      let ed = byKey.get(key);
      if (!ed) {
        ed = d
          ? { key: d.key, storeSlug: d.storeSlug, dir: d.dir, pages: [...d.pages], cover: d.cover || '', index: new Map(d.pages.map((f, i) => [f, i])) }
          : { key, storeSlug: '', pages: [], index: new Map() };
        byKey.set(key, ed); editions.push(ed);
      }
      // a page the declaration did not name (a different file extension, say) still belongs to the edition
      if (!ed.index.has(o.flyerFile)) { ed.pages.push(o.flyerFile); ed.index.set(o.flyerFile, ed.pages.length - 1); }
    }
    for (const ed of editions) {
      if (ed.dir) continue; // a declared edition keeps its declared order
      ed.pages.sort((a, b) => num(a) - num(b));
      ed.index = new Map(ed.pages.map((f, i) => [f, i]));
    }
    editions.sort((a, b) => b.pages.length - a.pages.length || a.key.localeCompare(b.key));
    const editionOf = new Map();
    for (const ed of editions) for (const f of ed.pages) editionOf.set(f, ed);
    const pages = editions.flatMap((ed) => ed.pages); // the store's whole magazine, for browsing the المجلات tab
    const cover = (editions.find((ed) => ed.cover && ed.pages.includes(ed.cover)) || {}).cover || '';
    return { ...e, pages, cover, editions, editionOf, index: new Map(pages.map((f, i) => [f, i])) };
  }).sort((a, b) => b.offers.length - a.offers.length);
  magCache = { data: S.data, list };
  return list;
}
// ---------- components ----------
let io = null;
function lazyImage(el, style) {
  if (!('IntersectionObserver' in window)) { applySprite(el, style); return; }
  if (!io) io = new IntersectionObserver((entries) => { for (const e of entries) if (e.isIntersecting) { io.unobserve(e.target); const s = e.target.__sprite; if (s) applySprite(e.target, s); } }, { rootMargin: '300px' });
  el.__sprite = style; io.observe(el);
  // A tile inside a block that is built off-screen, or in a container the observer never reports, used to stay at its
  // grey «pending» box for the life of the page: «منتجات قريبة» on the compare page showed empty white squares
  // (owner's report, 16 Dec 2026). After a moment the picture is applied anyway; a wrong picture cannot come of it,
  // because the URL and the cell come from the same offer.
  setTimeout(() => { if (el.isConnected && el.__sprite && !el.classList.contains('has-img')) applySprite(el, el.__sprite); }, 900);
}
// A sheet that failed once is not requested again; its cards keep the category placeholder.
const failedSheets = new Set();
function degradeThumb(el) { el.classList.remove('has-img'); el.style.backgroundImage = 'none'; }
function applySprite(el, s) {
  if (failedSheets.has(s.url)) return degradeThumb(el);
  el.style.backgroundImage = `url("${s.url}")`;
  el.style.backgroundSize = s.size;
  el.style.backgroundPosition = s.pos;
  el.classList.add('has-img');
  // The picture host can be slow or blocked: a sprite that never arrives must show the placeholder, never an empty box.
  const probe = new Image();
  probe.onerror = () => { failedSheets.add(s.url); degradeThumb(el); };
  probe.src = s.url;
}
// ---------- a tile whose product is much smaller than its cell gets magnified, never past 1.5x ----------
// A card picture is one cell of a sprite sheet, so CSS cannot know whether the product fills that cell: measure
// the cell once (cached per tile) and zoom only a product that is both small and centred, so nothing is cut.
const tileFill = new Map();
// The measurement canvas needs a same-origin picture; the shipped thumb of the same sheet has the same 12x11 grid,
// so a card showing the full sheet (the offer page) is still measured from its local copy.
function measureSrc(sp) {
  if (sp.url.startsWith('data/')) return sp.url;
  const base = sp.url.split('/').pop();
  const info = S.data && S.data.sheets;
  return info && Array.isArray(info.thumbs) && info.thumbs.includes(base) ? 'data/sheets/t/' + base : sp.url;
}
function fillOf(sp, o) {
  const key = sp.url + '|' + o.imgCol + '|' + o.imgRow;
  if (tileFill.has(key)) return tileFill.get(key);
  const job = (async () => {
    const info = S.data && S.data.sheets;
    if (!info) return null;
    try {
      const img = new Image();
      img.crossOrigin = 'anonymous';
      img.src = measureSrc(sp);
      await img.decode();
      const W = 384, H = Math.max(1, Math.round((W * img.naturalHeight) / img.naturalWidth));
      const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
      const cx = cv.getContext('2d', { willReadFrequently: true });
      cx.drawImage(img, 0, 0, W, H);
      const cw = W / info.cols, ch = H / info.rows;
      const w = Math.max(1, Math.floor(cw)), h = Math.max(1, Math.floor(ch));
      const px = cx.getImageData(Math.floor(o.imgCol * cw), Math.floor(o.imgRow * ch), w, h).data;
      let x0 = w, y0 = h, x1 = -1, y1 = -1;
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const i = (y * w + x) * 4;
        if (px[i + 3] > 16 && (px[i] < 238 || px[i + 1] < 238 || px[i + 2] < 238)) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      }
      if (x1 < 0) return null;
      return { frac: Math.max((x1 - x0 + 1) / w, (y1 - y0 + 1) / h), dx: (x0 + x1) / 2 / w - 0.5, dy: (y0 + y1) / 2 / h - 0.5 };
    } catch { return null; } // a tainted canvas or a missing picture: leave the card exactly as it is
  })();
  tileFill.set(key, job);
  return job;
}
async function fitThumb(el, o) {
  if (el.classList.contains('photo')) return; // a real photo needs no measuring or zooming
  {
    const sp = el.__sprite;
    if (!sp || !o) return;
    const m = await fillOf(sp, o);
    const info = S.data && S.data.sheets;
    if (!m || !info || m.frac >= 0.72) return;
    // Fit the picture to the box: zoom until the product's larger side nearly fills it, and centre the box on the
    // product's own centre. A tile drawn in a corner of its cell (the December sheets draw each product in the top
    // left of a 512px cell) would otherwise sit small in white space. Nothing is cut: the window is centred on the
    // measured product, so both edges stay inside it.
    const z = Math.min(2.6, 0.86 / m.frac);
    if (!Number.isFinite(z) || z <= 1.05) return;
    // background-position percent p puts the window centre at (n - 1/z) * p + 1/(2z) cells; solve for p
    const pos = (c, n) => { const v = (c - 0.5 / z) / (n - 1 / z); return `${(Math.max(0, Math.min(1, v)) * 100).toFixed(4)}%`; };
    const zs = { url: sp.url, size: `${info.cols * z * 100}% ${info.rows * z * 100}%`,
      pos: `${pos(o.imgCol + 0.5 + m.dx, info.cols)} ${pos(o.imgRow + 0.5 + m.dy, info.rows)}` };
    el.__sprite = zs; applySprite(el, zs);
  }
}
async function zoomSmallThumbs(grid) {
  for (const el of grid.querySelectorAll('.card .thumb')) {
    const card = el.closest('.card'); const o = card && S.byId.get(card.dataset.id);
    if (o) await fitThumb(el, o);
  }
}
function thumb(o, cls = 'thumb') {
  // A card picture is the offer's own block on the flyer page, cropped at the page's own resolution
  // (docs/offer-photos.md): one 512px WebP per offer, fetched only when the card is on screen. A file that is
  // missing falls back to the sheet cell, and an offer without a photo keeps the sheet cell as it was.
  const hasPhoto = cls !== 'thumb sm' && S.data && S.data.photos && S.data.photos.has(o.id);
  if (hasPhoto) {
    // alt carries the product name: the survey found 61 of 61 product images with an empty alt, so a screen reader
    // announced nothing where the page shows a product (owner's report, 17 Dec 2026).
    const img = h('img', { class: cls + ' photo pending', src: '/offers/' + encodeURIComponent(o.id) + '.webp', alt: o.name || '', loading: 'lazy', decoding: 'async', width: '512', height: '512' });
    img.addEventListener('load', () => { img.classList.remove('pending'); }, { once: true });
    img.addEventListener('error', () => { img.replaceWith(spriteThumb(o, cls)); }, { once: true });
    return img;
  }
  return spriteThumb(o, cls);
}
// The two letters a picture-less card carries (owner's order, 19 Dec 2026): a tile with something written on it
// reads as intentional, an empty square reads as a broken page. The Arabic article «ال» is dropped first, so
// «الطحان بلح» gives «طح» and not «ال», which every second product would share.
function nameInitials(n) {
  const s = String(n || '').replace(/\s+/g, ' ').trim();
  if (!s) return '؟';
  const body = s.length > 4 && s.startsWith('ال') ? s.slice(2) : s;
  return body.slice(0, 2);
}
function spriteThumb(o, cls) {
  // No sprite photo: the printed cell of the flyer page is the next best picture, and it is the real product at the
  // real price rather than an empty square. Only when the row has no usable box does the placeholder show.
  const sp = spriteStyle(o, S.data.sheets, CONFIG.dataBase, cls !== 'thumb big') || flyerCropStyle(o);
  // No picture for this offer: a proportionate, intentional placeholder (tag icon + store name) instead of a big empty square.
  // No product picture for this offer: a category icon, the store name and an explicit «بدون صورة» marker. It never
  // borrows a picture from another offer, and the marker keeps it from reading as a real product photo.
  if (!sp && cls !== 'thumb sm') {
    return h('div', { class: cls + ' noimg', 'aria-hidden': 'true' }, icon('tag', 28),
      h('span', { class: 'noimg-ini', text: nameInitials(o.name) }),
      h('span', { class: 'noimg-store', text: sname(o.store) }),
      h('span', { class: 'noimg-tag', text: t('no_photo') }));
  }
  const box = h('div', { class: cls, 'aria-hidden': 'true' }, h('span', { class: 'ph', text: categoryIcon(o.category) }));
  if (sp) lazyImage(box, sp);
  return box;
}
const iconBtn = (ic, label, onclick, cls = '') => h('button', { class: `ibtn ${cls}`, type: 'button', 'aria-label': label, title: label, onclick: (e) => { e.stopPropagation(); onclick(e); } }, icon(ic, 20));

/** The card's one-line date: day and month only («١٠ ديسمبر»); the year stays on the offer page. */
// The list keeps loading as the customer scrolls. The «عرض المزيد» button stays for keyboards and for browsers
// without IntersectionObserver, and it fires itself the moment it comes into view (owner's decision, 19 Dec 2026:
// first 60 cards, then the rest on scroll — the filter and the search still run on the whole data, not on the slice).
function autoMore(btn, more) {
  if ('IntersectionObserver' in window) {
    const obs = new IntersectionObserver((es) => { for (const e of es) if (e.isIntersecting) { obs.disconnect(); more(); } }, { rootMargin: '600px' });
    obs.observe(btn);
  }
  btn.addEventListener('click', more);
  return btn;
}
function expiryShort(o) {
  // a date in the future is stated as what it is: the day the offer starts, never the day it ends
  if (isUpcoming(o, S.today)) return t('starts_on', { d: fmtDate(o.startDate, lang()) });
  if (o.endType === 'daily') return t('daily');
  if (o.endType === 'until_stock') return t('until_stock');
  if (!o.endDate) return t('date_unknown');
  return fmtDate(o.endDate, lang()).replace(/\s*(\d{4}|[٠-٩]{4})\s*$/, '').trim();
}
function expiryText(o) {
  // The flyer's own words ride with the date: «ساري حتى ٢٥ ديسمبر · حتى نفاد الكمية · فروع القاهرة وشبين الكوم».
  // A customer in Alexandria must know the offer is Cairo branches only, and one who comes on the last day and finds
  // nothing must not think the site is wrong (owner's decisions, 19 Dec 2026). The printed note REPLACES the suffix
  // derived from endType — printing both gave «حتى نفاد الكمية · حتى نفاد الكمية» on 2130 rows.
  const str = (v) => (typeof v === 'string' ? v.trim() : '');
  const note = str(o && o.availabilityNote);
  const branch = str(o && o.branchNote);
  let base;
  if (isUpcoming(o, S.today)) base = t('starts_on', { d: fmtDate(o.startDate, lang()) });
  else if (o.endDate) base = t('until', { d: fmtDate(o.endDate, lang()) });
  else if (o.endType === 'until_stock') base = t('until_stock');
  else base = t('date_unknown');
  const cond = note || (o.endType === 'until_stock' ? t('until_stock') : '');
  return [base, cond, branch].filter(Boolean).join(' · ');
}

const go = (hash) => { location.hash = hash; };
/** the discount percent we are willing to print: rounded, and 0 means "show nothing" */
const pctOf = (o) => Math.round(Number(o && o.discountShown) || 0);
// The badge shows the percentage the magazine prints when we know it, and the price block keeps the two printed
// prices. When the two disagree by more than a point the detail says so in one line, so a wrong magazine badge is
// never quietly repeated as if we had computed it.
const printedPctOf = (o) => (o && Number.isFinite(o.printedDiscount) ? o.printedDiscount : null);
const badgePct = (o) => (printedPctOf(o) !== null ? printedPctOf(o) : pctOf(o));
const pctMismatch = (o) => printedPctOf(o) !== null && Math.abs(printedPctOf(o) - pctOf(o)) > 1;
let toastTimer = null;
function toast(msg, kind = 'ok') {
  let el = $('toast');
  if (!el) { el = h('div', { id: 'toast', class: 'toast', role: 'status', 'aria-live': 'polite' }); document.body.append(el); }
  el.textContent = msg; el.className = 'toast show ' + kind;
  clearTimeout(toastTimer); toastTimer = setTimeout(() => { el.className = 'toast'; }, 3500);
}

// ---------- guest gate ----------
// A visitor with no account is asked to register the first time they add to the cart, open the cart
// or tap «قارن». The dialog shows once per browser session (sessionStorage, like the filter memory).
const GATE_KEY = 'awfar-gate';
let gatePending = null;
function gateSeen(kind) {
  try { return !!(JSON.parse(sessionStorage.getItem(GATE_KEY) || '{}')[kind]); } catch { return false; }
}
function gateMark(kind) {
  try { const o = JSON.parse(sessionStorage.getItem(GATE_KEY) || '{}'); o[kind] = 1; sessionStorage.setItem(GATE_KEY, JSON.stringify(o)); } catch { /* private mode */ }
}
/** true = let the action through, false = stopped (the dialog opened, or the toast was shown). */
function guestGate(kind, offer) {
  if (S.auth.user) return true;
  if (gateSeen(kind)) {
    if (kind === 'cart' && offer) toast(t('guest_gate_toast'));
    return !(kind === 'cart' && offer);
  }
  gateMark(kind);
  openGuestGate(kind, offer);
  return false;
}
function openGuestGate(kind, offer) {
  gatePending = { kind, id: offer ? offer.id : null };
  const dlg = $('dlg'); clear(dlg); dlg.className = 'dlg';
  let toAuth = false; // the close that follows is the account dialog taking over, not a cancel
  const cancel = h('button', { class: 'btn ghost', type: 'button', onclick: () => { gatePending = null; dlg.close(); } }, t('cancel'));
  const login = h('button', { class: 'btn primary', type: 'button', onclick: () => { toAuth = true; openAuth('signup'); } }, t('login'));
  dlg.append(h('h2', { text: t('guest_gate_title') }), h('p', { class: 'dim', text: t('guest_gate_body') }),
    h('div', { class: 'actions wide' }, cancel, login));
  showDlg(dlg);
  // closed by the backdrop or Escape = the same as cancel; closed after a successful sign-in keeps the pending action
  dlg.addEventListener('close', () => { dlg.className = 'dlg'; if (!toAuth || !S.auth.user) gatePending = null; }, { once: true });
}
/** After the visitor registers or signs in from the dialog, finish what they were stopped on. */
function runGatePending() {
  const p = gatePending; if (!p || !S.auth.user) return;
  gatePending = null;
  const o = p.id ? S.byId.get(p.id) : null;
  if (p.kind === 'cart' && o) { S.cart = addToCart(S.cart, o); saveCart(); renderView(true); }
  else if (p.kind === 'cart') go('#/cart');
  else if (p.kind === 'compare' && p.id) go('#/compare/' + encodeURIComponent(p.id));
}

// ---------- sharing one offer ----------
/** The address a shared offer opens: the app's own route, which works on any device from a fresh URL. */
function offerShareUrl(o) {
  // The app routes on the hash, so this link opens the offer from a fresh URL on any device. It used to point at
  // /offer/<id>/, a real page with Open Graph tags that only exists when the site's Functions run - they do not on
  // this project, so every share link was a 404 (owner's report, 13 Dec 2026). A working link without a rich preview
  // beats a preview that opens a dead page.
  return new URL('/#/offer/' + encodeURIComponent(o.id), location.origin).href;
}
/** What the message says: the product, its price and its store, then the link on its own line. */
function offerShareText(o) {
  return [o.name, money(o.price), o.store ? sname(o.store) : ''].filter(Boolean).join(' · ');
}
/** Clipboard. The old command runs inside the tap and needs no permission, so it goes first: the async API is
 *  the second try, because a browser that blocks it would otherwise leave the share sheet waiting forever. */
function copyToClipboard(text) {
  try {
    const ta = h('textarea', { style: 'position:fixed;top:-1000px;opacity:0' });
    ta.value = text; document.body.append(ta); ta.select();
    const ok = document.execCommand('copy'); ta.remove();
    if (ok) return Promise.resolve(true);
  } catch { /* the async API below is the only thing left */ }
  try { if (navigator.clipboard && navigator.clipboard.writeText) return navigator.clipboard.writeText(text).then(() => true, () => false); } catch { /* nothing else to try */ }
  return Promise.resolve(false);
}
/** One sheet for every way to pass an offer on: WhatsApp, Facebook, the link itself, and the phone's own
 *  share sheet when the browser has one (a desktop browser simply does not show that last button). */
function shareOffer(o) {
  const url = offerShareUrl(o), text = offerShareText(o);
  const dlg = $('dlg'); clear(dlg); dlg.className = 'dlg';
  dlg.addEventListener('close', () => { dlg.className = 'dlg'; }, { once: true });
  const open = (href) => () => { window.open(href, '_blank', 'noopener,noreferrer'); dlg.close(); };
  // three equal tiles, icon over a short label: the app's own card surface, no default button chrome
  const tile = (ic, label, onclick, primary) => h('button', { class: 'sh-tile' + (primary ? ' primary' : ''), type: 'button', 'aria-label': label, onclick },
    icon(ic, 24), h('span', { class: 'sh-tl', text: label }));
  const tiles = [
    tile('share', t('share_whatsapp'), open('https://wa.me/?text=' + encodeURIComponent(text + '\n' + url)), true),
    tile('share', t('share_facebook'), open('https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(url))),
    // the sheet closes on the tap and the toast follows the copy, so a browser that stalls the clipboard never freezes it
    tile('link', t('share_copy'), () => {
      const done = Promise.race([copyToClipboard(text + '\n' + url), new Promise((r) => setTimeout(() => r(false), 1500))]);
      dlg.close();
      done.then((ok) => toast(ok ? t('share_copied') : t('share_copy_failed'), ok ? 'ok' : 'warn'));
    }),
  ];
  // the phone's own sheet, when the browser has one, as a single full-width row under the tiles
  const more = navigator.share ? h('button', { class: 'sh-row', type: 'button', onclick: () => { navigator.share({ title: o.name, text, url }).catch(() => {}); dlg.close(); } },
    icon('dots', 20), h('span', { class: 'sh-rl', text: t('share_more') }), icon('chevL', 18)) : null;
  dlg.className = 'dlg sh-dlg';
  dlg.addEventListener('close', () => { dlg.className = 'dlg'; }, { once: true });
  dlg.append(...[h('h2', { text: t('share_title') }), h('p', { class: 'dim sh-sub', text: text }),
    h('div', { class: 'sh-tiles' }, tiles),
    more, // null when the browser has no share sheet of its own: filtered out, never printed
    h('button', { class: 'sh-cancel', type: 'button', onclick: () => dlg.close() }, t('cancel'))].filter(Boolean));
  showDlg(dlg);
}

async function openSource(o, btn) {
  const cands = sourceCandidates(o, S.data.stores.get(o.store) || null, CONFIG.dataBase);
  const check = async (url) => { try { const r = await fetch(url, { method: 'HEAD' }); return r.ok; } catch { return false; } };
  if (btn) btn.disabled = true;
  const c = await resolveSource(cands, check);
  if (btn) btn.disabled = false;
  // The button is never dead: when nothing can be opened, say why.
  if (!c) { toast(cands.length ? t('source_failed') : t('source_none', { s: sname(o.store) }), 'warn'); return; }
  if (c.kind === 'flyer') openFlyer(o); else window.open(c.url, '_blank', 'noopener,noreferrer');
}

function priceBlock(o) {
  return h('div', { class: 'prices' },
    h('span', { class: 'price', text: money(o.price) }),
    o.oldPrice ? h('s', { class: 'old', text: money(o.oldPrice) }) : h('span', { class: 'old none', text: t('old_price_missing') }),
    o.saving > 0 && h('span', { class: 'save', text: `${t('save')} ${money(o.saving)}` }));
}
// A flyer can limit an offer to named branches: the note comes from the flyer row itself (promoNote) and is
// printed as its own line on the card and on the offer page. Generic sale notes stay out of the cards.
const promoLine = (o) => (/\u0641\u0631\u0648\u0639/.test(o.promoNote || '') ? h('div', { class: 'promo', text: o.promoNote }) : null);
// The conditions the flyer prints (branches, membership discount, terms): a small card under the price, one short
// bullet per condition, so a long line never turns into a wall of text. A row with nothing recorded shows no card.
const termsItems = (o) => String(o.promoNote || '').split('\u00b7').map((x) => x.trim()).filter(Boolean);
const termsBlock = (o) => {
  const items = termsItems(o);
  if (!items.length) return null;
  return h('div', { class: 'terms-card' },
    h('div', { class: 'terms-head' }, h('span', { class: 'terms-ico', 'aria-hidden': 'true' }, icon('tag', 13)), h('span', { text: t('terms_head') })),
    items.length === 1 ? h('p', { class: 'terms-one', text: items[0] }) : h('ul', { class: 'terms-list' }, items.map((x) => h('li', { text: x }))));
};
function brandChip(o) { const b = detectBrand(o.nameNorm); return b ? h('span', { class: 'brand-chip', text: b.name }) : null; }
/** «تقديري» marks a unit price we worked out from an A+B pack (owner's choice, 13 Dec 2026); a printed total carries no mark. */
const estMark = (o) => (o && o.unitEst ? ' · ' + t('unit_est') : '');
const pieceVal = (o) => (o.piecePrice !== null && o.piecePrice !== undefined ? o.piecePrice : (o.pricePerPiece !== null && o.pricePerPiece !== undefined ? o.pricePerPiece : null));
const showUnitPrice = (o) => (o.unitShown === true || o.unitEst === true) && pieceVal(o) !== null;
// A single piece has no PER-PIECE price (owner's rule, 13 Dec 2026). A product sold by weight or volume does have a
// real per-kilo / per-litre price, and the feed states it (unitPrice + unitBasis), so that is printed instead of a
// dash (owner's report 14 Dec 2026: «برتقال بسرة ١ كجم» at 17.95 showed «سعر الكيلو: —»).
const massVal = (o) => (o.unitBasis === 'كجم' || o.unitBasis === 'لتر') && Number.isFinite(o.unitPrice) && o.unitPrice > 0 ? o.unitPrice : null;
// A row whose size is printed but whose unit price never reached the feed («1 ك» rows) still has a real per-kilo or
// per-litre figure: work it out from the same parser the comparison uses instead of printing a dash (15 Dec 2026).
const calcMass = (o) => {
  if (massVal(o) !== null) return null;
  // 16 Dec 2026: no `unitBasis` in the record means «no unit price» (the owner's rule, the same test cleanOffer uses
  // through canShowUnit). Without this the offer page and the card worked a per-kilo price out of the size text and
  // printed «سعر الكيلو: 2,986» for a 72 g popcorn row the data had deliberately left without a unit price.
  if (!canShowUnit(o)) return null;
  try {
    const p = qtyPrices(o);
    if (p.basis === 'kg' && p.unit > 0) return { val: p.unit, lbl: t('unit_kg_lbl') };
    if (p.basis === 'litre' && p.unit > 0) return { val: p.unit, lbl: t('unit_litre_lbl') };
  } catch { /* a row the parser cannot read keeps its dash */ }
  return null;
};
/** A per-piece price the feed itself states (owner's audit, 16 Dec 2026): 151 rows carry `unitPrice` with `unitBasis`
 *  «قطعة» and a piece count of 2 or more but no `pricePerPiece`, so the card printed a dash while the number was
 *  already in the data. Read straight from the record, and only when it is a real per-piece figure (below the price). */
const pieceFromData = (o) => {
  const b = o.unitBasis;
  if (!b || b === 'كجم' || b === 'لتر') return null;
  const n = Number(o.sizeValue);
  const v = Number(o.unitPrice);
  if (!(n >= 2) || !(v > 0) || !(Number(o.price) > v)) return null;
  return v;
};
/** price / pieces for a multi-piece pack with no weight or volume: the only honest unit price it can carry. */
const calcPiece = (o) => {
  let n = Number(o.packCount);
  if (!(n >= 2)) {
    // The count can be printed in the size field while packCount is empty in the data («١٢ قطعة», «٦ قطع»): both
    // the price and the count are on the flyer, so price / count is a real per-piece figure, not a guess
    // (owner's report, 18 Dec 2026: spinneys-ew16-p04-05 86.95 for 12 = 7.25, spinneys-ew16-p05-05 49.95 for 6 = 8.33).
    try { const q = parseQty(o); if (q && q.countKnown === true && q.count >= 2) n = q.count; } catch { /* unreadable pack */ }
  }
  if (!(n >= 2) || !(Number(o.price) > 0)) return null;
  if (massVal(o) !== null) return null;
  const cm = calcMass(o);
  if (cm) return null;
  return Math.round((Number(o.price) / n) * 100) / 100;
};
/** A multi-pack (6 × 500 sheets, 3 × 444 tissues) is bought as a pack: the card shows the PACK price and, when the
 *  sub-count is printed, the breakdown. A price per sheet reads as «the pack costs 6 piastres» (owner's decision,
 *  17 Dec 2026). Nothing is worked out from a size that is not in the data. */
const packSplit = (o) => {
  if (o.unitBasis === 'كجم' || o.unitBasis === 'لتر') return null;   // weight and volume keep their own line
  const price = Number(o.price);
  if (!(price > 0)) return null;
  let total = null;
  try { const q = parseQty(o); if (q && q.known && q.count > 0) total = q.count; } catch { /* unreadable pack */ }
  let packs = Number(o.packCount) >= 2 ? Number(o.packCount) : null;
  if (!packs) {
    // «500 × 6», «3 × 500»: the small factor is how many packs, the big one is what is inside each pack
    // «500 × 6» or «3 × 500», never «90*70»: a star joins measurements (a bin bag is 90×70 cm), and a pack count is
    // a small number of packs (2..24), not 70.
    const m = /(\d{2,5})\s*[×xX]\s*(\d{1,2})(?!\d)|(\d{1,2})\s*[×xX]\s*(\d{2,5})(?!\d)/.exec(`${o.size || ''} ${o.name || ''}`);
    if (m) packs = m[2] ? Number(m[2]) : Number(m[3]);
    if (packs !== null && !(packs >= 2 && packs <= 24)) packs = null;
  }
  if (!packs) return null;
  const perPack = total && total >= packs && total % packs === 0 ? total / packs : null;
  return { packs, total, perPack, unit: Math.round((price / packs) * 100) / 100 };
};
function unitText(o) {
  const pk = packSplit(o);
  if (pk && pk.perPack !== null && pk.perPack >= 2) return t('unit_pack', { v: `${fmtUnitNum(pk.unit)} ${t('currency')}` });
  // The number is right and the label was wrong: a row whose figure is the price of a PACK prints «سعر الباكيت» with the
  // same figure (owner's decision, 18 Dec 2026 - the tissue rows counted tissues in the data and priced the pack).
  if (o.pieceLabel === 'pack' && pieceVal(o) !== null) return t('unit_pack', { v: `${fmtUnitNum(pieceVal(o))} ${t('currency')}` });
  if (showUnitPrice(o)) return t('unit_piece', { v: `${fmtUnitNum(pieceVal(o))} ${t('currency')}` }) + estMark(o);
  const lbl = o.unitBasis === 'كجم' ? t('unit_kg_lbl') : o.unitBasis === 'لتر' ? t('unit_litre_lbl') : t('unit_price');
  const um = unitPerMass(o);
  if (um) return `${um.l}: ${fmtUnitNum(um.v)} ${t('currency')}` + estMark(o);
  // A pack of N pieces with no weight has a real per-piece price: the owner's rule is price / pieces, and the card
  // printed a dash for it (owner's report, 15 Dec 2026: «Pack of 6» at 87.75 showed «سعر الوحدة: —»).
  const pp = calcPiece(o);
  if (pp !== null) return `${t('unit_piece_lbl')}: ${fmtUnitNum(pp)} ${t('currency')}`;
  const pd = pieceFromData(o);
  if (pd !== null) return `${o.unitBasis === 'قطعة' ? t('unit_piece_lbl') : t('unit_price')}: ${fmtUnitNum(pd)} ${t('currency')}`;
  // A printed range wider than 10% has no unit price at all, and the line says «غير معروفة» rather than a dash
  // (owner's wording, 15 Dec 2026: the Crunchy bag read 137.93/kg off the top of 48 - 58 g).
  if (o.unitRangeWide === true) return `${t('unit_price')}: ${t('unit_unknown')}`;
  // A single piece of an unknown size keeps the line with a dash: nothing is guessed.
  return `${lbl}: ${t('dash')}`;
}
/** The card line has one line only: «١٨٩٫٩٥ ج.م/كجم» first, then «١٨٩٫٩٥/كجم»; hiding it is the last resort. */
function unitShort(o) {
  const pk = packSplit(o);
  if (pk && pk.perPack !== null && pk.perPack >= 2) return `${fmtUnitNum(pk.unit)} ${t('currency')}/${t('unit_pack_lbl')}`;
  if (showUnitPrice(o)) return `${fmtUnitNum(pieceVal(o))} ${t('currency')}/${unitLabel('قطعة', lang())}` + estMark(o);
  const um = unitPerMass(o);
  if (um) return `${fmtUnitNum(um.v)} ${t('currency')}/${unitLabel(um.l === t('unit_kg_lbl') ? 'كجم' : 'لتر', lang())}` + estMark(o);
  const pp = calcPiece(o);
  if (pp !== null) return `${fmtUnitNum(pp)} ${t('currency')}/${unitLabel('قطعة', lang())}`;
  const pd = pieceFromData(o);
  return pd !== null ? `${fmtUnitNum(pd)} ${t('currency')}/${o.unitBasis === 'قطعة' ? unitLabel('قطعة', lang()) : o.unitBasis}` : t('dash');
}
/** The per-kilo / per-litre figure, from ONE place: the card, the offer page and the compare row all read this, so the
 *  same offer can never print two different unit prices (owner's rule, 15 Dec 2026). */
function unitPerMass(o) {
  const w = massVal(o);
  if (w !== null) return { v: w, l: o.unitBasis === 'كجم' ? t('unit_kg_lbl') : t('unit_litre_lbl') };
  const cm = calcMass(o);
  return cm ? { v: cm.val, l: cm.lbl } : null;
}
function unitTiny(o) {
  const pk0 = packSplit(o);
  if (pk0 && pk0.perPack !== null && pk0.perPack >= 2) return `${fmtUnitNum(pk0.unit)}/${t('unit_pack_lbl')}`;
  if (showUnitPrice(o)) return `${fmtUnitNum(pieceVal(o))}/${unitLabel('قطعة', lang())}` + estMark(o);
  const um = unitPerMass(o);
  if (um) return `${fmtUnitNum(um.v)}/${unitLabel(um.l === t('unit_kg_lbl') ? 'كجم' : 'لتر', lang())}` + estMark(o);
  const pp = calcPiece(o);
  return pp !== null ? `${fmtUnitNum(pp)}/${unitLabel('قطعة', lang())}` : t('dash');
}

/** One compact meta line: size · unit price · expiry. Missing parts are simply left out. */
function metaLine(o) {
  const pk = packSplit(o);
  const breakdown = pk && pk.perPack !== null && pk.perPack >= 2 && !/[×xX*]/.test(String(o.size || ''))
    ? [`\u2066${fmtNum(pk.perPack)} × ${fmtNum(pk.packs)} = ${fmtNum(pk.total)}\u2069 ${unitLabel('قطعة', lang())}`, 'mpack']
    : null;
  // The printed conditions ride with the card too, in expiryText's order (availabilityNote then branchNote):
  // a branch-only offer must not read as a general one on the card while its own page says otherwise (20 Dec 2026).
  const note = String(o.availabilityNote || '').trim();
  const branch = String(o.branchNote || '').trim();
  const parts = [
    o.size && [sizeLabel(o.size, lang()), 'msize'],
    breakdown,
    note && [note, 'mnote'],
    branch && [branch, 'mbranch'],
    [expiryShort(o), 'mexp'],
    [unitShort(o), 'munit', unitTiny(o)],
  ].filter(Boolean);
  return h('div', { class: 'meta dim' }, parts.map(([text, cls, tiny]) => h('span', { class: cls, text, dataset: tiny ? { tiny } : null })));
}

/** A product opens «قارن» only when it sits in a compare group: two stores or more share it. */
const canCompare = (o) => !!(S.cmpIds && S.cmpIds.has(o.id));

/** − qty + : one tap adds a single piece, then the same slot becomes a counter, so a second tap can
 *  never add the product again. − at 1 takes it out and the add button comes back. A small bin next to
 *  the counter empties the line in one go. */
function qtyControl(o, big) {
  const qty = S.cart.items[o.id] ? S.cart.items[o.id].qty : 0;
  const stop = (fn) => (e) => { e.preventDefault(); e.stopPropagation(); fn(); };
  const step = (n) => stop(() => { S.cart = setQty(S.cart, o.id, qty + n); saveCart(); renderView(true); });
  const del = stop(() => { S.cart = removeItem(S.cart, o.id); saveCart(); renderView(true); });
  const bin = h('button', { class: 'qm-del', type: 'button', 'aria-label': t('a_remove'), title: t('a_remove'), onclick: del }, icon('trash', big ? 17 : 14));
  const pill = h('div', { class: 'qty-mini' + (big ? ' big' : ''), role: 'group', 'aria-label': `${t('in_cart')} (${fmtNum(qty)})` },
    h('button', { class: 'qm', type: 'button', 'aria-label': t('a_dec'), title: t('a_dec'), onclick: step(-1) }, icon('minus', big ? 18 : 16)),
    h('span', { class: 'qn', text: fmtNum(qty) }),
    h('button', { class: 'qm', type: 'button', 'aria-label': t('a_inc'), title: t('a_inc'), onclick: step(1) }, icon('plus', big ? 18 : 16)),
    null); // the bin stays only on the offer page (big), where there is room for it
  if (!big) return pill;
  return h('div', { class: 'qty-wrap' }, pill, h('button', { class: 'ibtn del', type: 'button', 'aria-label': t('a_remove'), title: t('a_remove'), onclick: del }, icon('trash', 18)));
}

function toolRow(o) {
  const inCart = S.cart.items[o.id];
  const srcHref = catalogHref(o); // no saved flyer = no source button at all
  const cmp = canCompare(o);
  return h('div', { class: 'tools' },
    favBtn(o),
    inCart ? qtyControl(o) : h('button', { class: 'ibtn tool', type: 'button', 'aria-label': t('a_add'), title: t('a_add'),
      onclick: (e) => { e.stopPropagation(); if (!guestGate('cart', o)) return; S.cart = addToCart(S.cart, o); saveCart(); renderView(true); } }, icon('cartAdd', 20)),
    srcHref ? h('a', { class: 'ibtn tool', href: srcHref, 'aria-label': t('a_source'), title: t('a_source'), onclick: (e) => { e.preventDefault(); e.stopPropagation(); openCatalogPage(o); } }, icon('link', 20)) : null,
    h('button', { class: 'ibtn tool', type: 'button', disabled: !cmp, 'aria-label': cmp ? t('a_compare') : t('a_cmp_none'), title: cmp ? t('a_compare') : t('a_cmp_none'),
      onclick: (e) => { e.stopPropagation(); if (cmp && guestGate('compare', o)) go('#/compare/' + encodeURIComponent(o.id)); } }, icon('compare', 20)),
    h('button', { class: 'ibtn tool', type: 'button', 'aria-label': t('a_share'), title: t('a_share'),
      onclick: (e) => { e.stopPropagation(); shareOffer(o); } }, icon('share', 20)),
    // «بلّغ عن سعر غلط» belongs in the card's own tool row, not floating over the picture (owner's order, 17 Dec 2026).
    // The dialog lives in track.js; this only asks it to open for this offer.
    h('button', { class: 'ibtn tool', type: 'button', 'aria-label': t('a_report'), title: t('a_report'),
      onclick: (e) => { e.stopPropagation(); if (window.awfarReport) window.awfarReport(o.id, o.name, sname(o.store), o.price); } }, icon('flag', 20)));
}

let cardLvl = 'h2'; // heading level of card titles: one below the section title above them
/** Stretched-link card: the title is the one real link (its ::after covers the card); the tool buttons are siblings above it. */
function offerCard(o, lvl = cardLvl) {
  const card = h('article', { class: 'card', 'data-id': o.id },
    thumb(o),
    (pctOf(o) >= 1 || printedPctOf(o) !== null) && h('span', { class: 'badge', text: fmtDiscount(badgePct(o)) }),
    h('div', { class: 'body' },
      h('div', { class: 'pline' }, h('span', { class: 'price', text: money(o.price) }), o.oldPrice ? h('s', { class: 'old', text: money(o.oldPrice) }) : h('span', { class: 'old none', text: t('old_price_missing_short') }), o.saving > 0 && h('span', { class: 'chip-save', text: `${t('save')} ${money(o.saving)}` })),
      h(lvl, { class: 'name' }, h('a', { class: 'card-link', href: '#/offer/' + encodeURIComponent(o.id), text: o.name })),
      h('div', { class: 'store' }, h('span', { text: sname(o.store) }), brandChip(o)),
      editionNote(o) && h('div', { class: 'meta editionnote', text: editionNote(o) }),
      metaLine(o),
      o.alsoAt.length > 0 && h('div', { class: 'meta also', text: `${t('also_at')}: ${o.alsoAt.map((a) => `${sname(a.store)} (${fmtMoneyNum(a.price)})`).join(t('list_sep'))}` }),
      toolRow(o)));
  return card;
}

// ---------- search suggestions ----------
// A dead-end search offers what the reader most likely meant as a choice («هل تقصد: …؟»), never as a silent
// rewrite. The words come from the catalogue itself, so a suggestion only appears when it really finds something.
let suggCache = null;
let logSuggestionChoice = () => {};
// The owner's synonym list is a plain JSON file (data/search-synonyms.json) so it can grow without a
// code change: read it once, hand it to the search module, and drop the cached suggestion.
let synFile = null;
function loadSynonymFile() {
  if (synFile) return synFile;
  synFile = fetch('data/search-synonyms.json', { cache: 'no-cache' })
    .then((r) => (r.ok ? r.json() : null))
    .then((j) => { if (j && setSynonymGroups(j.groups)) suggCache = null; })
    .catch(() => {});
  return synFile;
}

/** The stores the catalogue knows that have no live offer right now, as inert chips. */
function emptyStoreChips(counts) {
  const known = S.data && S.data.stores instanceof Map ? [...S.data.stores.keys()] : [];
  return known.filter((n) => !counts.has(n)).sort((a, b) => sname(a).localeCompare(sname(b), 'ar'))
    .map((n) => {
      const el = h('span', { class: 'chip off', role: 'note', 'aria-disabled': 'true' },
        h('span', { class: 'cl', text: sname(n) }),
        h('span', { class: 'dim', text: ' — ' + t('store_no_offers') }));
      return el;
    });
}

function searchSuggestion(raw, betterThan = 0) {
  const q = String(raw || '').trim();
  if (q.length < 2) return null;
  if (suggCache && suggCache.q === q && suggCache.betterThan === betterThan && suggCache.data === S.data && suggCache.list === currentList) return suggCache.res;
  if (!S.vocab || S.vocabData !== S.data) { S.vocab = buildVocab([S.groceries, S.clothing]); S.vocabData = S.data; }
  const all = [...S.groceries, ...S.clothing];
  const res = suggestQuery(q, {
    vocab: S.vocab,
    run: (x) => applyFilters(currentList, { ...baseFilters(), q: x }),
    stores: [...new Set(all.map((o) => o.store))],
    categories: [...new Set(all.map((o) => o.category).filter(Boolean))],
    betterThan,
  });
  suggCache = { q, betterThan, data: S.data, list: currentList, res };
  return res;
}
/** Tapping a suggestion is the reader telling us what they meant: run it and log that choice. */
function chooseSuggestion(text, hits) {
  S.f.q = text; S.shown = PAGE;
  const box = $('q'); if (box) box.value = text;
  logSuggestionChoice(text, hits);
  renderResults();
}

// ---------- list views ----------
let currentList = []; let resultsEl = null;
function baseFilters() { return { ...S.f }; }
function renderResults() {
  if (!resultsEl) return;
  sfPersist();
  const res = applyFilters(currentList, baseFilters());
  clear(resultsEl);
  const cntEl = h('div', { class: 'count', text: t('count_offers', { n: fmtNum(res.length) }) });
  // This number is this list only. On an unfiltered العروض screen say how many are in الملابس, so ٣٩٢١ + ٦٤ never looks like a wrong total.
  const unfiltered = !S.f.q && !S.f.store && !(S.f.stores || []).length && !(S.f.cats || []).length && !S.f.category && !S.f.minDiscount && !S.f.maxPrice && !S.f.onlyUnit && !S.f.sub;
  if (unfiltered && S.route.name === 'offers' && S.clothing.length) cntEl.append(h('span', { class: 'dim', text: ' · ' + t('plus_clothes', { n: fmtNum(S.clothing.length) }) }));
  resultsEl.append(cntEl);
  // A synonym is offered in both directions (owner's rule, 13 Dec 2026): when the search found
  // nothing it is the way out, and when it found something a synonym that finds more is still offered.
  const sg = S.f.q ? searchSuggestion(S.f.q, res.length ? 1 : 0) : null;
  if (!res.length) {
    if (sg && sg.query && sg.offers.length) {
      resultsEl.append(h('div', { class: 'sugg' },
        h('span', { class: 'sugg-lead', text: t('did_you_mean') }),
        h('button', { class: 'chip', type: 'button', text: sg.query, onclick: () => chooseSuggestion(sg.query, sg.offers.length) })));
      cntEl.textContent = t('count_offers', { n: fmtNum(sg.offers.length) });
      const g2 = h('div', { class: 'grid' }, sg.offers.slice(0, S.shown).map((o) => offerCard(o)));
      resultsEl.append(g2);
      zoomSmallThumbs(g2).catch(() => {});
      return;
    }
    if (sg && (sg.stores.length || sg.categories.length)) {
      resultsEl.append(h('div', { class: 'sugg' },
        sg.stores.length ? h('span', { class: 'sugg-lead', text: t('sugg_stores') }) : null,
        ...sg.stores.map((n) => h('button', { class: 'chip', type: 'button', text: n, onclick: () => { S.f.q = n; S.f.stores = []; const box = $('q'); if (box) box.value = n; renderResults(); } })),
        sg.categories.length ? h('span', { class: 'sugg-lead', text: t('sugg_cats') }) : null,
        ...sg.categories.map((n) => h('button', { class: 'chip', type: 'button', text: n, onclick: () => { S.f.category = n; const box = $('q'); if (box) box.value = ''; S.f.q = ''; renderResults(); } }))));
      resultsEl.append(h('p', { class: 'empty', text: t('sugg_none') }));
      return;
    }
    resultsEl.append(h('p', { class: 'empty', text: t('no_results') }));
    return;
  }
  if (sg && sg.query && sg.offers.length) {
    resultsEl.append(h('div', { class: 'sugg' },
      h('span', { class: 'sugg-lead', text: t('did_you_mean') }),
      h('button', { class: 'chip', type: 'button', text: sg.query, onclick: () => chooseSuggestion(sg.query, sg.offers.length) })));
  }
  // A search that returns one or two offers used to leave them hugging one edge of a five-column grid with the rest
  // of the row empty (owner's point 5, 12 Dec 2026, re-checked 17 Dec 2026). «few» centres them; a full grid is
  // untouched, and on a phone the two-column rule still wins.
  const shown = res.slice(0, S.shown);
  const grid = h('div', { class: 'grid' + (shown.length > 0 && shown.length <= 2 ? ' few' : '') }, shown.map((o) => offerCard(o)));
  resultsEl.append(grid);
  // one line for the meta row: the unit price goes first when there is no room, then whole items from the end,
  // so a label is never cut in the middle of a word and nothing spills out of the card
  for (const m of grid.querySelectorAll('.card .meta')) {
    // the row is one line and never shrinks its items, so an overflow is real: the unit price goes first,
    // then whole items from the end, so a label is never cut in the middle of a word
    const over = () => m.scrollWidth > m.clientWidth + 1;
    const unit = m.querySelector('.munit');
    if (unit && over() && unit.dataset.tiny) unit.textContent = unit.dataset.tiny; // shortest form first
    if (unit && over()) {
      // then its own small line under the price, and only when there is no price line to sit under is it dropped
      const pline = m.parentElement && m.parentElement.querySelector('.pline');
      if (pline) pline.after(h('div', { class: 'unitline dim', text: unit.dataset.full || unit.textContent }));
      unit.remove();
    }
    while (over()) {
      const spans = [...m.querySelectorAll('span')];
      if (spans.length < 2) break;
      spans[spans.length - 1].remove();
    }
  }
  zoomSmallThumbs(grid).catch(() => {});
  if (res.length > S.shown) resultsEl.append(autoMore(h('button', { class: 'btn more', type: 'button' }, t('show_more')), () => { S.shown += PAGE; renderResults(); }));
  if (S.route.name === 'offers' && !S.f.q) resultsEl.append(pageLinks());
}
/** The foot of the home list: real links to the three pages Google can index, so a reader and a crawler both
 *  have a path from the home page. Thin on purpose: one dim line, nothing else on the screen changes. */
function pageLinks() {
  return h('nav', { class: 'pagelinks', 'aria-label': t('pages_label') },
    h('a', { href: '/stores/', text: t('pages_stores') }), h('span', { text: '·' }),
    h('a', { href: '/magazines/', text: t('pages_magazines') }), h('span', { text: '·' }),
    h('a', { href: '/plus/', text: t('pages_plus') }));
}
const srH1 = (text) => h('h1', { class: 'sr-only', text });
function listView(list, header, lvl = 'h2') {
  currentList = list; cardLvl = lvl;
  resultsEl = h('div', { class: 'results' });
  queueMicrotask(renderResults);
  return h('section', { class: 'view' }, header, resultsEl);
}

// ---------- offer detail ----------
function detailView(id) {
  const o = S.byId.get(id) && [...S.groceries, ...S.clothing].find((x) => x.id === id);
  const v = h('section', { class: 'view detail' }, h('button', { class: 'btn ghost back', type: 'button', onclick: () => (history.length > 1 ? history.back() : go('#/offers')) }, icon('back', 18), t('back')));
  if (!o) { v.append(srH1(t('nav_offers')), h('p', { class: 'empty', text: t('no_results') })); return v; }
  // Same pack size first: a 1 كجم bag is never put in the same row as a 5 كجم one. parseQty already folds the
  // spellings (1 كجم / 1 كيلو / 1000 جم) into one key. A different size is still shown, in its own section.
  const qtyKeyOf = (x) => { const q = parseQty(x); return q.known ? q.key : null; };
  const anchorQty = qtyKeyOf(o);
  const similarAll = (o.isClothing ? [] : similarTo(o, S.groceries, 40));
  const others = (anchorQty ? similarAll.filter((x) => qtyKeyOf(x) === anchorQty) : similarAll).slice(0, 16);
  // «أحجام تانية لنفس المنتج» only for the SAME product in another size: a different product type is not a size
  // (owner's rule, 14 Dec 2026). The looser «مشابه» list above keeps its breadth.
  const otherSizes = (anchorQty ? similarAll.filter((x) => qtyKeyOf(x) !== anchorQty && sameProductType(o, x)) : []).slice(0, 8);
  // A look-alike that is NOT the same product (a different brand, a gift pack, a different variant) is a similar
  // offer, never another size of the same one: it gets its own section, so «أحجام تانية لنفس المنتج» keeps its
  // meaning and the row still shows up as a suggestion (owner's rule, 17 Dec 2026).
  const similarOther = similarAll.filter((x) => !others.includes(x) && !otherSizes.includes(x)).slice(0, 8);
  const sameCat = S.groceries.concat(S.clothing).filter((x) => x.category === o.category && x.id !== o.id && !others.includes(x) && !otherSizes.includes(x) && !similarOther.includes(x)).sort((a, b) => b.dated - a.dated || b.discountShown - a.discountShown).slice(0, 12);
  const heroThumb = thumb(o, 'thumb big');
  fitThumb(heroThumb, o).catch(() => {});
  // the crop is whatever the flyer page gave us: shown wider than its own pixels it only gets soft, so a small
  // picture keeps its own width and sits centred in the column instead of filling it
  if (heroThumb.tagName === 'IMG') {
    const native = () => {
      const w = heroThumb.naturalWidth;
      if (w > 0 && w < 360) { heroThumb.style.width = w + 'px'; heroThumb.style.maxWidth = w + 'px'; heroThumb.style.marginInline = 'auto'; }
    };
    if (heroThumb.complete) native(); else heroThumb.addEventListener('load', native, { once: true });
  }
  v.append(
    h('div', { class: 'hero' }, heroThumb, h('div', { class: 'hero-info' },
      h('div', { class: 'store' }, h('span', { text: sname(o.store) }), brandChip(o)),
      promoLine(o),
      // what the offer is and until when: under the store name, above the price, not under the picture
      h('div', { class: 'dmeta dim' }, [
        (o.size || o.category) && h('div', { class: 'dline dim' }, [o.size && sizeLabel(o.size, lang()), o.category && categoryLabel(o.category, lang())].filter(Boolean).map((p) => h('span', { text: p }))),
        h('div', { class: 'dline dim', text: expiryText(o) }),
      ]),
      h('h1', { text: o.name }), priceBlock(o),
      pctMismatch(o) && h('p', { class: 'pctwarn', text: t('printed_pct_mismatch', { printed: fmtNum(printedPctOf(o)), real: fmtNum(pctOf(o)), save: money(o.saving) }) }),
      (pctOf(o) >= 1 || printedPctOf(o) !== null) && h('span', { class: 'badge inline', text: fmtDiscount(badgePct(o)) }),
      h('div', { class: 'actions wide' },
        S.cart.items[o.id] ? qtyControl(o, true) : h('button', { class: 'btn primary', type: 'button', onclick: () => { if (!guestGate('cart', o)) return; S.cart = addToCart(S.cart, o); saveCart(); renderView(true); } }, icon('cartAdd', 16), h('span', { class: 'lbl', text: t('a_add') })),
        catalogHref(o) ? h('button', { class: 'btn', type: 'button', onclick: () => openCatalogPage(o) }, icon('link', 16), h('span', { class: 'lbl', text: t('a_source') })) : null,
        h('button', { class: 'btn', type: 'button', disabled: !canCompare(o), title: canCompare(o) ? t('a_compare') : t('a_cmp_none'), 'aria-label': canCompare(o) ? t('a_compare') : t('a_cmp_none'), onclick: () => { if (canCompare(o) && guestGate('compare', o)) go('#/compare/' + encodeURIComponent(o.id)); } }, icon('compare', 16), h('span', { class: 'lbl', text: t('a_compare') })),
        h('div', { class: 'row-break' }), // on a phone the two icon-only buttons get a line of their own
        h('button', { class: 'btn share-btn', type: 'button', 'aria-label': t('share_title'), title: t('share_title'), onclick: () => shareOffer(o) }, icon('share', 16))))),
    h('div', { class: 'dfacts' },
      h('div', { class: 'dline dim', text: unitText(o) }),
      termsBlock(o)));
  if (others.length) v.append(h('h2', { class: 'sec', text: t('similar_other') }), h('div', { class: 'grid' }, others.map((x) => offerCard(x, 'h3'))));
  if (otherSizes.length) v.append(h('h2', { class: 'sec', text: t('same_product_sizes') }), h('div', { class: 'grid' }, otherSizes.map((x) => offerCard(x, 'h3'))));
  if (similarOther.length) v.append(h('h2', { class: 'sec', text: t('similar_other_size') }), h('div', { class: 'grid' }, similarOther.map((x) => offerCard(x, 'h3'))));
  if (sameCat.length) v.append(h('h2', { class: 'sec', text: t('more_in_category') }), h('div', { class: 'grid' }, sameCat.map((x) => offerCard(x, 'h3'))));
  return v;
}

// ---------- compare ----------
// compare rows: the pack size and the unit price sit on every row that has them; nothing is guessed (no size = no size line, unit price not computable = no unit line, never a zero)
const hasSize = (e) => !!e.size && !!sizeLabel(e.size, lang());
const hasUnit = (e) => Number.isFinite(e.unitPrice) && e.unitPrice > 0;
function qtyText(e) {
  // "count × size" when the data states a count; otherwise the size exactly as the flyer prints it (no placeholder in
  // front of it). No size at all: no line, and the row prints «غير معروفة» in the quantity place.
  const q = parseQty(e); if (!q.known) return '';
  const size = q.multiSize && q.sizeFieldHasUnit && hasSize(e) ? sizeLabel(e.size, lang()) : (q.sizeText ? sizeLabel(q.sizeText, lang()) : '');
  // A pack with no unit size («500 × 3» tissues) has a known count and no size: the count IS the quantity, so the row
  // prints it instead of «غير معروفة» next to a «different quantity» mark (owner's report, 15 Dec 2026).
  if (!size) return q.countKnown ? fmtNum(q.count) : '';
  // One offer can be written two ways: the size field says «1260 جم» while the name says «12 × 105 جم». Both are the
  // same pack, so the row prints the NAME's form — the one the shopper reads on the flyer — instead of «1 × 1260جم»
  // beside a neighbour's «12 × 105جم» (owner's report, 16 Dec 2026).
  const nameLatn = String(e.name || '').replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
  const nm = /(\d+)\s*[x×*]\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملل|ملي)(?![\u0621-\u064a])/i.exec(nameLatn);
  if (nm && q.sizeVal > 0) {
    const mult = parseFloat(String(nm[2]).replace(',', '.')) * (/^(كجم|كيلو|لتر)$/.test(nm[3]) ? 1000 : 1);
    const prod = +nm[1] * mult;
    if (prod > 0 && Math.abs(prod - q.sizeVal) / Math.max(1, q.sizeVal) <= 0.02) {
      return `${fmtNum(+nm[1])} × ${sizeLabel(`${nm[2]} ${nm[3]}`, lang())}`;
    }
  }
  return q.countKnown ? `${fmtNum(q.count)} × ${size}` : size;
}
/** Proper Arabic for a store count: 1 متجر واحد, 2 متجرين, 3-10 متاجر, 11+ متجرًا; none = no line. */
function storesNote(n) {
  const k = Math.round(Number(n) || 0);
  if (k <= 0) return '';
  if (k === 1) return t('stores_1');
  if (k === 2) return t('stores_2');
  return t(k <= 10 ? 'stores_n' : 'stores_many', { n: fmtNum(k) });
}

// ---------- comparison cards + comparison detail screen ----------
// A compare card's picture is the first entry that actually has a tile. The cheapest offer may not have one cut yet,
// and a grey placeholder for a product we do have a picture of reads as a bug. No tile anywhere: category icon + store name.
function groupThumb(g) {
  // A sprite photo first; otherwise the printed flyer cell, which is the real product on the real page. The empty
  // white square the compare card used to show for a row without a cut photo is gone (owner's report, 16 Dec 2026).
  const withImg = g.entries.find((e) => spriteStyle(e, S.data.sheets, CONFIG.dataBase) || flyerCropStyle(e));
  if (withImg) return thumb(withImg);
  const e0 = g.entries[0];
  return h('div', { class: 'thumb noimg cat', 'aria-hidden': 'true' },
    h('span', { class: 'ph big', text: categoryIcon(e0.category) }),
    h('span', { class: 'noimg-ini', text: nameInitials(e0.name) }),
    h('span', { class: 'noimg-store', text: sname(e0.store) }));
}

/** One compare row. mode: 'main' (same quantity: cheapest tag + saving), 'diff' (other quantity: badge, no tag, not ranked), 'unk' (quantity unknown: badge, no tag, no saving).
 *  Every row and the card itself open the comparison detail screen; only the cart button acts on its own. */
function groupRow(e, mode, best, rowsN, onOpen) {
  // Every store shows the same five items in the same order - quantity, price per piece, price per litre, price,
  // saving - so two stores can be read against each other. A value the data does not have says «غير معروفة» in its
  // own place instead of dropping out of that row (owner's spec, 12 Dec 2026). The row's look is unchanged.
  const q = parseQty(e); const p = qtyPrices(e, q); const own = qtyText(e);
  const unk = t('cmp_unknown');
  // The unit price (per piece, per kilo, per litre) belongs to a carton: a single piece is its own unit and shows the
  // price only (owner's rule, 13 Dec 2026).
  const showUnit = showUnitPrice(e); // the same test the card and the offer page use, so a per-piece price cannot appear in one view only
  const per = p.basis === 'kg' ? ['unit_kg', p.perKg] : ['unit_litre', p.perLitre];
  // A dash where a number would go reads as broken data, not as «we do not have this» (owner's report, 17 Dec 2026).
  // The piece price is simply left out when the row has none; the quantity and the per-kilo line stay in place.
  const pieceShownRow = showUnit && pieceVal(e) !== null ? pieceVal(e) : null;
  const unitLine = h('div', { class: 'gunit dim' },
    h('span', { class: 'gq', text: t('cmp_qty', { q: own || unk }) }),
    pieceShownRow !== null ? h('span', { text: t('unit_piece', { v: `${fmtUnitNum(pieceShownRow)} ${t('currency')}` }) }) : null,
    h('span', { text: (() => { const u = unitPerMass(e); return u ? `${u.l}: ${fmtUnitNum(u.v)} ${t('currency')}` : t(per[0], { v: t('dash') }); })() }));
  const dataUnit = false; // the row already states the per-kilo / per-litre price above, so it is not repeated
  return h('div', { class: 'grow hq' + (best ? ' best' : ''), onclick: onOpen },
    unitLine,
    h('div', { class: 'gstore' }, h('strong', { text: sname(e.store) }), mode === 'main' && best && rowsN > 1 && h('span', { class: 'tag', text: t('cheapest') }),
      mode === 'diff' && h('span', { class: 'tag qdiff', text: t('cmpd_diff_short') }),
      mode === 'unk' && h('span', { class: 'tag qdiff', text: t('cmpd_unk_short') })),
    h('div', { class: 'gprice' }, h('strong', { text: money(e.price) }), e.oldPrice && h('s', { class: 'old', text: money(e.oldPrice) })),
    // «غير معروفة» belongs where a VALUE is missing. On a different-quantity row nothing is missing: the saving cannot
    // be compared across pack sizes, so the cell says so plainly instead of reading as broken data (owner, 16 Dec 2026).
    h('div', { class: 'gsave' }, (mode === 'main' || mode === 'same') && e.saving > 0 ? h('span', { class: 'good', text: `${t('save')} ${money(e.saving)} ${fmtPctParens(e.discountShown)}` }) : h('span', { class: 'miss', text: mode === 'main' ? unk : t('dash') }), hasSize(e) ? h('span', { class: 'dim', text: sizeLabel(e.size, lang()) }) : null, dataUnit ? h('span', { class: 'dim', text: unitText(e) }) : null),
    iconBtn('cartAdd', t('a_add'), () => { if (!guestGate('cart', e)) return; S.cart = addToCart(S.cart, e); saveCart(); }));
}
function groupCardEl(g, lvl = 'h2') {
  const rows = collapseRows(g.entries); const top = rows[0];
  const open = () => go('#/cmpd/' + encodeURIComponent(top.id));
  const pct = g.kind.get(top.id) === 'main' && top.discountShown > 0 ? top.discountShown : 0;
  return h('article', { class: 'card gcard' },
    h('div', { class: 'gthumb', onclick: open }, groupThumb(g), pct > 0 && h('span', { class: 'badge', text: fmtDiscount(pct) })),
    h('div', { class: 'body', onclick: open },
      h(lvl, { class: 'name', text: g.title }),
      // The tag says how many rows are on another size, not that the whole card is (owner's report, 17 Dec 2026: a
      // card where five stores shared one size read as if every row were a different quantity).
      (g.diffQty && g.diffQty.length) ? h('div', { class: 'meta' }, h('span', { class: 'tag qdiff', text: t(g.diffQty.length === 1 ? 'cmp_size_diff_1' : 'cmp_size_diff_n', { n: fmtNum(g.diffQty.length) }) })) : null,
      h('div', { class: 'store' }, g.brand && h('span', { class: 'brand-chip', text: g.brand }), storesNote(g.stores) && h('span', { class: 'dim', text: storesNote(g.stores) })),
      g.saveVsMax > 0 && h('div', { class: 'meta' }, h('span', { class: 'good', text: t('saves_vs_max', { x: money(g.saveVsMax) }) })),
      h('div', { class: 'gtable' }, rows.map((e, i) => groupRow(e, g.kind.get(e.id), i === 0 && g.main.length > 1, g.main.length, open))),
      h('div', { class: 'gmore' }, icon('compare', 15), h('span', { text: t('cmpd_open') }), icon('chevD', 15))));
}

/** One row per store and price: the same offer picked up from two flyers is one offer, not two shops.
 *  When a store and a price repeat, the earliest expiry wins. */
function collapseRows(rows) {
  // Same shop, same price = one offer even when two flyers wrote the price with a different float tail.
  const key = (e) => e.store + '|' + (Number.isFinite(Number(e.price)) ? Math.round(Number(e.price) * 100) : String(e.price));
  const keep = new Map();
  for (const e of rows) {
    const k = key(e);
    const cur = keep.get(k);
    if (!cur) { keep.set(k, e); continue; }
    const a = cur.endDate || '9999-12-31', b = e.endDate || '9999-12-31';
    if (b < a) keep.set(k, e);
  }
  return rows.filter((e) => keep.get(key(e)) === e);
}

/** The comparison detail screen: every offer of one comparison card, each with the facts we hold. Missing reads «غير متاح». */
function cmpDetailView(arg) {
  const v = h('section', { class: 'view cmpd' }, h('button', { class: 'btn ghost back', type: 'button', onclick: () => (history.length > 1 ? history.back() : go('#/compare')) }, icon('back', 18), t('back')));
  const o = [...S.groceries, ...S.clothing].find((x) => x.id === arg);
  if (!o) { v.append(srH1(t('cmp_title')), h('p', { class: 'empty', text: t('no_results') })); return v; }
  const g = groupForOffer(o);
  const rows = collapseRows(g.entries); const best = g.main[0] || null; const top = rows[0];
  v.append(h('div', { class: 'cmpd-hero' }, groupThumb(g), h('div', { class: 'cmpd-hero-info' },
    h('div', { class: 'store' }, storesNote(g.stores) && h('span', { class: 'dim', text: storesNote(g.stores) }), g.brand && h('span', { class: 'brand-chip', text: g.brand })),
    h('h1', { text: g.title }),
    h('div', { class: 'dfacts' },
      top.category && h('div', { class: 'dline dim', text: categoryLabel(top.category, lang()) }),
      best && h('div', { class: 'dline dim', text: `${t('cheapest')}: ${sname(best.store)} · ${money(best.price)}` }),
      g.saveVsMax > 0 && h('div', { class: 'dline good', text: t('saves_vs_max', { x: money(g.saveVsMax) }) })))));
  v.append(h('h2', { class: 'sec', text: `${t('cmpd_offers')} (${fmtNum(rows.length)})` }));
  v.append(h('div', { class: 'cmpd-scroll' }, cmpTable(rows, g, best)));
  const sim = similarBlock(similarForOffer(o, g));
  if (sim) v.append(sim);
  return v;
}

/** The comparison detail screen as a real table: one row per store, six equal columns (owner's spec, 12 Dec 2026).
 *  Nothing is invented: an absent fact reads «غير متاح» or «—», never a zero. */
function cmpTable(rows, g, best) {
  const th = (k) => h('th', { scope: 'col', text: t(k) });
  // A column that would hold a dash in every row is not a column: it makes a complete table read as a broken one
  // (owner's report, 17 Dec 2026 — the Lipton 250 g table printed «—» sixteen times). The per-piece column is
  // dropped when no row in the group has a piece price; the other five always show.
  const showPiece = (rows || []).some((e) => pieceCellText(e) !== null);
  const col = () => h('col', { style: showPiece ? 'width:16.666%' : 'width:20%' });
  return h('table', { class: 'cmpd-table' + (showPiece ? '' : ' nopiece') },
    h('colgroup', null, col(), col(), showPiece ? col() : null, col(), col(), col()),
    // The unit column is named for the unit the rows are actually priced on: a kilo of chicken is «سعر الكيلو»,
    // a juice «سعر اللتر», and a table that mixes both keeps the neutral «سعر الوحدة» (owner's note, 14 Dec 2026).
    h('thead', null, h('tr', null,
      th('cmp_col_store'), th('cmp_col_qty'), showPiece ? th('cmp_col_piece') : null,
      h('th', { scope: 'col', text: unitColumnLabel(rows) }), th('cmp_col_price'), th('cmp_col_save'))),
    rows.map((e) => cmpDetailRow(e, g.kind.get(e.id), best, showPiece)));
}

/** The header of the unit-price column, from the units the rows are compared on. */
function unitColumnLabel(rows) {
  const bases = new Set((rows || []).map((e) => qtyPrices(e).basis).filter(Boolean));
  if (bases.size === 1 && bases.has('kg')) return t('unit_kg_lbl');
  if (bases.size === 1 && bases.has('litre')) return t('unit_litre_lbl');
  if (bases.size === 1 && bases.has('piece')) return t('cmp_col_piece');
  return t('unit_price');
}

/** The per-piece cell as text, or null when this row has no piece price at all. */
function pieceCellText(e) {
  const q = parseQty(e); const p = qtyPrices(e, q);
  const pieceShown = p.perPiece !== null ? p.perPiece : (Number.isFinite(e.pricePerPiece) && e.pricePerPiece > 0 && e.pricePerPiece < e.price ? e.pricePerPiece : pieceFromData(e));
  if (pieceShown === null) return null;
  if (!(e.unitShown === true || e.unitEst === true || pieceFromData(e) !== null)) return null;
  return `${fmtUnitNum(pieceShown)} ${t('currency')}${estMark(e)}`;
}

/** One store's row. */
function cmpDetailRow(e, kind, best, showPiece = true) {
  const q = parseQty(e); const p = qtyPrices(e, q);
  const wasVal = Number.isFinite(Number(e.oldPrice)) && Number(e.oldPrice) > 0 ? Number(e.oldPrice) : null;
  const save = wasVal && wasVal > e.price ? Math.round((wasVal - e.price) * 100) / 100 : null;
  const pct = save ? Math.round((save / wasVal) * 100) : 0;
  const pieceShown = p.perPiece !== null ? p.perPiece : (Number.isFinite(e.pricePerPiece) && e.pricePerPiece > 0 && e.pricePerPiece < e.price ? e.pricePerPiece : pieceFromData(e));
  const unitVal = pieceCellText(e) || t('dash');
  // The per-kilo / per-litre column reads the CARD's own source (unitPerMass), so the same offer can never print one
  // figure on the card and another in this table (owner's order, 15 Dec 2026, closed 16 Dec 2026 when the last two
  // calculators were made to agree: scripts/card-table-guard.mjs now refuses a publish where they differ).
  const um = unitPerMass(e);
  const perKgShown = um && um.l === t('unit_kg_lbl') ? um.v : (p.perKg !== null ? p.perKg : (e.unitEst === true && e.unitBasis === 'كجم' && Number.isFinite(e.unitPrice) ? e.unitPrice : null));
  const perLitreShown = um && um.l === t('unit_litre_lbl') ? um.v : (p.perLitre !== null ? p.perLitre : (e.unitEst === true && e.unitBasis === 'لتر' && Number.isFinite(e.unitPrice) ? e.unitPrice : null));
  const basisShown = um ? (um.l === t('unit_kg_lbl') ? 'kg' : 'litre') : p.basis;
  const litreVal = basisShown === 'kg'
    ? (perKgShown !== null ? `${fmtUnitNum(perKgShown)} ${t('currency')}${estMark(e)}` : t('dash'))
    : (perLitreShown !== null ? `${fmtUnitNum(perLitreShown)} ${t('currency')}${estMark(e)}` : t('dash'));
  const pack = hasSize(e) ? sizeLabel(e.size, lang()) : (qtyText(e) || t('unavailable'));
  const isBest = !!(best && e.id === best.id && kind === 'main');
  const sp = spriteStyle(e, S.data.sheets, CONFIG.dataBase) || flyerCropStyle(e);
  const tile = sp ? thumb(e, 'thumb sm') : h('div', { class: 'thumb sm nstile', 'aria-hidden': 'true' }, h('span', { class: 'nst', text: sname(e.store) }));
  return h('tbody', { class: isBest ? 'best' : null },
    h('tr', null,
    h('td', { class: 'c-store' },
      h('div', { class: 'c-store-in' }, tile, h('div', { class: 'c-store-txt' },
        h('strong', { text: sname(e.store) }),
        isBest && h('span', { class: 'tag', text: t('cheapest') }),
        h('div', { class: 'cmpd-name', text: e.name || t('unavailable') }))),
      h('div', { class: 'c-foot' }, h('span', { class: 'dim small c-exp', text: expiryText(e) }))),
    h('td', { class: 'c-qty', 'data-label': t('cmp_col_qty'), text: pack }),
    showPiece ? h('td', { class: 'c-num', 'data-label': t('cmp_col_piece'), text: unitVal }) : null,
    h('td', { class: 'c-num', 'data-label': basisShown === 'kg' ? t('unit_kg_lbl') : basisShown === 'litre' ? t('unit_litre_lbl') : t('unit_price'), text: litreVal }),
    h('td', { class: 'c-price', 'data-label': t('cmp_col_price') }, h('strong', { text: money(e.price) }), wasVal ? h('s', { class: 'old', text: money(wasVal) }) : null),
    h('td', { class: 'c-save', 'data-label': t('cmp_col_save'), text: save ? `${money(save)} ${fmtPctParens(pct)}` : t('unavailable') })),
    h('tr', null, h('td', { class: 'c-actions-cell', colspan: showPiece ? 6 : 5 },
      h('div', { class: 'c-links' },
        e.flyerFile && h('button', { class: 'btn sm', type: 'button', onclick: () => openFlyer(e, e.flyerFile, e.store) }, icon('book', 14), t('cmpd_flyer')),
        h('button', { class: 'btn sm ghost', type: 'button', onclick: () => go('#/offer/' + encodeURIComponent(e.id)) }, icon('tag', 14), t('product_details')),
        iconBtn('cartAdd', t('a_add'), () => { if (!guestGate('cart', e)) return; S.cart = addToCart(S.cart, e); saveCart(); })))));
}

function groupForOffer(o) {
  const q = parseQty(o); const anchor = q.known ? q.key : null; // the main group = the quantity of the offer being looked at
  const g = S.groups.find((x) => x.ids.has(o.id));
  if (g) return buildGroup(g.all, anchor);
  // No real match in another store: the screen shows this offer on its own, so «متوفر في كام متجر» is the true count
  // (owner's report, 13 Dec 2026). Look-alike products are listed by similarForOffer and never counted here.
  return buildGroup([o], anchor);
}

/** Look-alike products from other stores: a separate block, and never part of the store count or «الأرخص». */
function similarForOffer(o, g) {
  const taken = new Set(g.entries.map((e) => e.id));
  return collapseRows(similarTo(o, S.groceries, 40).filter((x) => x.store !== o.store && !taken.has(x.id))).slice(0, 8);
}

/** The «منتجات قريبة» block: what it is, said plainly, then the rows. */
function similarBlock(sim) {
  if (!sim.length) return null;
  return h('div', { class: 'simblock' },
    h('h2', { class: 'sec', text: `${t('cmpd_similar')} (${fmtNum(sim.length)})` }),
    h('p', { class: 'note', text: t('cmpd_similar_hint') }),
    h('div', { class: 'cmpd-list similar' }, sim.map((e) => cmpDetailRow(e, 'similar', null))));
}

function compareView(arg) {
  const v = h('section', { class: 'view' + (arg ? ' cmp-one' : '') });
  if (arg) {
    const o = [...S.groceries, ...S.clothing].find((x) => x.id === arg);
    v.append(h('button', { class: 'btn ghost back', type: 'button', onclick: () => history.back() }, icon('back', 18), t('back')));
    if (!o) { v.append(srH1(t('cmp_title')), h('p', { class: 'empty', text: t('no_results') })); return v; }
    const g = groupForOffer(o);
    v.append(h('h1', { text: t('cmp_for', { n: o.name }) }), groupCardEl(g));
    if (g.entries.length < 2) v.append(h('p', { class: 'note', text: t('cmp_only_one') }));
    const sim = similarBlock(similarForOffer(o, g));
    if (sim) v.append(sim);
    return v;
  }
  v.append(h('h1', { text: t('cmp_title') }),
    h('div', { class: 'seg' }, ['products', 'units'].map((m) => h('button', { type: 'button', class: S.cmpMode === m ? 'on' : '', onclick: () => { S.cmpMode = m; renderView(); } }, t(m === 'products' ? 'view_products' : 'view_units')))));
  const out = h('div', { class: 'results' }); v.append(out);
  queueMicrotask(() => {
    const q = S.f.q.trim();
    if (S.cmpMode === 'units') {
      // The tab used to open on nothing: with no query it printed one grey line, and a query with no rows printed
      // «لا نتائج» and stopped (owner's survey report, 17 Dec 2026). It now opens on a real default list - the
      // cheapest unit prices per basis - so the tab always has something to show, and a query that finds nothing
      // keeps the hint instead of a dead end.
      const renderUnits = (rows) => {
        const { groups } = compareByUnit(rows);
        for (const g of groups) out.append(h('h2', { class: 'cmp-h', text: `${t('cmp_basis')}: ${unitLabel(g.basis, lang())}` }),
          h('div', { class: 'grid' }, g.items.slice(0, 30).map((o, i) => { const c = offerCard(o, 'h3'); if (i === 0 && g.items.length > 1) { c.classList.add('best'); c.append(h('span', { class: 'tag topbest', text: t('cmp_cheapest') })); } return c; })));
      };
      if (!q) {
        // Default list: everything with a unit price in the data, cheapest per kilo/litre/piece first, 12 per basis.
        const all = applyFilters(S.groceries, { sort: 'unit-asc', category: S.f.category });
        const { groups } = compareByUnit(all);
        const trimmed = groups.map((g) => ({ ...g, items: g.items.slice(0, 12) })).filter((g) => g.items.length);
        out.append(h('p', { class: 'dim', text: t('cmp_hint') }));
        if (!trimmed.length) { out.append(h('p', { class: 'empty', text: t('no_results') })); return; }
        for (const g of trimmed) out.append(h('h2', { class: 'cmp-h', text: `${t('cmp_basis')}: ${unitLabel(g.basis, lang())}` }),
          h('div', { class: 'grid' }, g.items.map((o, i) => { const c = offerCard(o, 'h3'); if (i === 0 && g.items.length > 1) { c.classList.add('best'); c.append(h('span', { class: 'tag topbest', text: t('cmp_cheapest') })); } return c; })));
        return;
      }
      const found = applyFilters(S.groceries, { q, sort: 'unit-asc', category: S.f.category });
      if (!found.length) {
        out.append(h('p', { class: 'empty', text: t('no_results') }));
        out.append(h('p', { class: 'dim', text: t('cmp_hint') }));
        return;
      }
      renderUnits(found);
      // an offer without a unit price in the data is not listed here: nothing is estimated for the unit tab
      return;
    }
    // belt and braces: a group with no rows must never reach the card builder (it throws and blanks the list)
    let gs = S.groups.filter((g) => g && g.entries && g.entries.length);
    if (S.f.category) gs = gs.filter((g) => g.all.some((e) => e.category === S.f.category));
    if (q) gs = gs.filter((g) => applyFilters(g.all, { q }).length > 0);
    out.append(h('div', { class: 'count', text: t('count_groups', { n: fmtNum(gs.length) }) }));
    if (!gs.length) {
      // No comparison group for this query: the reader still gets the offers it found on a single store rather
      // than an empty page (owner's spec, 12 Dec 2026).
      const single = q ? applyFilters(S.groceries, { q, category: S.f.category }) : [];
      out.append(h('p', { class: 'empty', text: t('cmp_none') }));
      if (single.length) {
        out.append(h('div', { class: 'grid' }, single.slice(0, S.shown).map((o) => offerCard(o, 'h3'))));
        if (single.length > S.shown) out.append(autoMore(h('button', { class: 'btn more', type: 'button' }, t('show_more')), () => { S.shown += PAGE; renderView(true); }));
      }
      return;
    }
    out.append(h('div', { class: 'grid gwrap' }, gs.slice(0, S.shown).map((g) => groupCardEl(g))));
    // A matching offer with no comparison partner still answers the search: the reader sees it here instead of a
    // page that shows only the one shop the group happens to hold (owner's report, 13 Dec 2026).
    if (q) {
      const shownIds = new Set(gs.slice(0, S.shown).flatMap((g) => [...g.ids]));
      const extra = applyFilters(S.groceries, { q, category: S.f.category }).filter((o) => !shownIds.has(o.id));
      if (extra.length) {
        out.append(h('h2', { class: 'sec', text: t('offers_matching') }));
        out.append(h('div', { class: 'grid' }, extra.slice(0, S.shown).map((o) => offerCard(o, 'h3'))));
      }
    }
    if (gs.length > S.shown) out.append(autoMore(h('button', { class: 'btn more', type: 'button' }, t('show_more')), () => { S.shown += PAGE; renderView(true); }));
  });
  return v;
}

// ---------- magazines ----------
/**
 * A store's cover. Stores whose offers come from a shop listing instead of a flyer have no page at all (سعودي),
 * and a page whose cover file is missing fails to load: both used to leave a blank white box with the name in
 * it. The card tries the store's first four pages, then the page itself from the data repo, then a designed
 * tile, so every card looks finished.
 */
function coverEl(s) {
  if (!s.pages.length) return storeLogoEl(s.store);
  const pages = s.cover && s.pages.includes(s.cover) ? [s.cover, ...s.pages.filter((f) => f !== s.cover)] : s.pages;
  const im = h('img', { src: coverUrl(pages[0]), alt: (s.name || s.store || '') + ' — غلاف المجلة', loading: 'lazy', width: '160', height: '226' });
  im.addEventListener('error', () => {
    const i = Number(im.dataset.try || '0');
    const next = pages[i + 1];
    if (next && i < 3) { im.dataset.try = String(i + 1); im.src = coverUrl(next); return; }
    if (!im.dataset.remote) { im.dataset.remote = '1'; im.src = flyerAltUrl(pages[0]); return; }
    im.replaceWith(storeTile(s.store, t('no_magazine_available')));
  });
  return im;
}
/**
 * A store with offers but no live edition shows its own logo in the middle of the pale green card, and nothing else:
 * no text, no icon. The logo ships with the site (site/covers/store/<store>.webp) so it never waits on another host.
 * A store with no logo file keeps the text card «لم يتوفر مجلة حاليًا».
 */
function storeLogoEl(store) {
  const label = sname(store) || String(store || '');
  const hue = Array.from(label).reduce((a, c) => (a * 31 + (c.codePointAt(0) || 0)) % 360, 11);
  const im = h('img', { class: 'tile-logo', src: '/covers/store/' + encodeURIComponent(store) + '.webp', alt: label, loading: 'lazy' });
  const box = h('div', { class: 'mnoimg', style: `--tile-h:${hue}` }, im);
  im.addEventListener('error', () => box.replaceWith(storeTile(store, t('no_magazine_available'))), { once: true });
  return box;
}
/**
 * The stand-in cover: a pale green card carrying only the message. A store without a live edition and without a
 * logo gets «لم يتوفر مجلة حاليًا»; a store with no offers at all gets «لا يوجد عروض حاليًا». No icon, no phone.
 */
function storeTile(name, note) {
  const label = sname(name) || String(name || '');
  const hue = Array.from(label).reduce((a, c) => (a * 31 + (c.codePointAt(0) || 0)) % 360, 11);
  return h('div', { class: 'mnoimg', style: `--tile-h:${hue}`, role: 'img', 'aria-label': label },
    note ? h('span', { class: 'tile-note', text: note }) : null);
}
function magazinesView() {
  const stores = magazineStores();
  const q = normalizeAr(S.f.q);
  const list = stores.filter((s) => !q || normalizeAr(s.store + ' ' + storeName(s.store)).includes(q));
  // Every store without a current flyer still gets a card in the same style, carrying the message that it has
  // no offers right now (and its phone, when the data has one). Never a bare phone block, never a missing store.
  const have = new Set(stores.map((x) => x.store));
  // A declared edition whose store has no offers used to vanish from this page: the list is built from offers, so an
  // edition that exists only in magazines.json had no card and no way in (owner's report, 19 Dec 2026: the Saudi
  // «daily home care» edition, 87 pages). Every declared edition gets a card now, offers or not — hiding content that
  // exists is worse than ordering it last.
  const coveredDirs = new Set();
  for (const s of stores) for (const ed of (s.editions || [])) if (ed.dir) coveredDirs.add(ed.dir);
  const orphanEditions = magazinesIndex().filter((d) => d.pages.length && !coveredDirs.has(d.dir)
    && (!q || normalizeAr(d.storeSlug + ' ' + sname(d.storeSlug)).includes(q)));
  const noMag = [...(S.data && S.data.stores ? S.data.stores.entries() : [])].filter(([n]) => !have.has(n) && (!q || normalizeAr(n + ' ' + storeName(n)).includes(q))).map(([n]) => n);
  // A store with no flyer page shows only its offer count: "0 صفحة · 187 عرض" reads as an error.
  const cardMeta = (s) => (s.pages.length ? `${t('pages_n', { n: fmtNum(s.pages.length) })} · ` : '') + t('count_offers', { n: fmtNum(s.offers.length) });
  const view = h('section', { class: 'view' }, h('h1', { text: t('magazines_title') }),
    h('div', { class: 'mgrid' }, list.map((s) => h('a', { class: 'mcard', href: '#/store/' + encodeURIComponent(s.store) },
      coverEl(s),
      h('div', { class: 'mname' }, h('strong', { text: sname(s.store) }), h('span', { class: 'dim', text: cardMeta(s) })))),
      noMag.map((n) => {
        return h('div', { class: 'mcard' },
          storeTile(n, t('no_current_offers')),
          h('div', { class: 'mname' }, h('strong', { text: sname(n) })));
      }),
      orphanEditions.map((d) => h('div', { class: 'mcard', role: 'button', tabindex: '0', onclick: () => openFlyer(null, d.pages[0], d.storeSlug) },
        coverEl({ pages: d.pages, cover: d.cover, store: d.storeSlug, name: sname(d.storeSlug) }),
        h('div', { class: 'mname' }, h('strong', { text: sname(d.storeSlug) }),
          h('span', { class: 'dim', text: `${t('pages_n', { n: fmtNum(d.pages.length) })} · ${t('no_current_offers')}` }))))),
    editionsList());
  return view;
}
function storeMagazineView(name) {
  const s = magazineStores().find((x) => x.store === name);
  if (!s) {
    // A store can have offers but no magazine (yet): show its offers instead of an empty page.
    const offers = [...S.groceries, ...S.clothing].filter((o) => o.store === name);
    if (!offers.length) return h('section', { class: 'view' }, srH1(sname(name)), h('p', { class: 'empty', text: t('no_results') }));
    return listView(offers, h('div', {},
      h('button', { class: 'btn ghost back', type: 'button', onclick: () => go('#/offers') }, icon('back', 18), t('back')),
      h('h1', { text: sname(name) })));
  }
  // The magazine itself, then the store's own products, then its details. A store page that shows only a cover
  // hides everything the store sells, so the products sit right under the magazine button.
  const offers = applyFilters([...S.groceries, ...S.clothing].filter((o) => o.store === s.store), { sort: 'discount' });
  return h('section', { class: 'view' },
    h('button', { class: 'btn ghost back', type: 'button', onclick: () => go('#/magazines') }, icon('back', 18), t('back')),
    h('h1', { text: sname(s.store) }),
    sLatin(s.store) && h('p', { class: 'dim small storelat', text: sLatin(s.store) }),
    s.pages.length ? h('button', { class: 'btn primary open-mag', type: 'button', onclick: () => openFlyer(null, s.pages[0], s.store) }, icon('book', 20), `${t('open_magazine')} · ${t('pages_n', { n: fmtNum(s.pages.length) })}`) : null,
    offers.length ? h('div', { class: 'storeoffers' },
      h('h2', { class: 'sec', text: t('count_offers', { n: fmtNum(offers.length) }) }),
      h('div', { class: 'grid' }, offers.slice(0, S.shown).map((o) => offerCard(o, 'h3'))),
      offers.length > S.shown ? h('button', { class: 'btn more', type: 'button', onclick: () => { S.shown += PAGE; renderView(true); } }, t('show_more')) : null) : null,
    (branchesBlock(s.store, S.data.stores.get(s.store), { h, icon, t, fmt: fmtNum }) || storeInfoBlock(s.store)));
}
const telHref = (p) => 'tel:' + String(p).replace(/[^\d+]/g, '');
function phoneLink(p) { return h('a', { class: 'tel', href: telHref(p), dir: 'ltr', text: p }); }
/** Store details from stores.json: brand, then each branch (address, map link, phone, delivery phone). Only what exists is shown. */
// ---- store branches: city accordion + branch cards/table (Awfar) ----
// No value is ever invented: a missing address, phone, map or hours shows as «غير متاح».
const BR_GOVS = [
  ['القاهرة', /القاهرة|Cairo/i],
  ['الجيزة', /الجيزة|Giza|Gizeh/i],
  ['الإسكندرية', /الإسكندرية|الاسكندرية|Alexandria/i],
  ['القليوبية', /القليوبية|Qalyubia|Qaliubiya|بنها|Banha|شبرا الخيمة/i],
  ['الشرقية', /الشرقية|Sharqia|Sharqiya|الزقازيق|Zagazig|بلبيس/i],
  ['الدقهلية', /الدقهلية|Dakahlia|المنصورة|Mansoura|ميت غمر/i],
  ['الغربية', /الغربية|Gharbia|طنطا|Tanta|المحلة|Mahalla/i],
  ['المنوفية', /المنوفية|Monufia|Menoufia|شبين الكوم|Shebin/i],
  ['البحيرة', /البحيرة|Beheira|دمنهور|Damanhour|كفر الدوار/i],
  ['كفر الشيخ', /كفر الشيخ|Kafr El ?Sheikh|Kafr el-Sheikh/i],
  ['دمياط', /دمياط|Damietta/i],
  ['بورسعيد', /بورسعيد|بور سعيد|Port Said/i],
  ['الإسماعيلية', /الإسماعيلية|الاسماعيلية|Ismailia/i],
  ['السويس', /السويس|Suez/i],
  ['شمال سيناء', /شمال سيناء|North Sinai|العريش|Arish/i],
  ['جنوب سيناء', /جنوب سيناء|South Sinai|شرم الشيخ|Sharm/i],
  ['البحر الأحمر', /البحر الأحمر|البحر الاحمر|Red Sea|الغردقة|Hurghada/i],
  ['الوادي الجديد', /الوادي الجديد|الوادى الجديد|New Valley|الخارجة/i],
  ['مطروح', /مطروح|Matrouh|مرسى مطروح|Marsa Matrouh/i],
  ['بني سويف', /بني سويف|Beni ?Suef|Beni Suef/i],
  ['الفيوم', /الفيوم|Fayoum|Fayum|Fayyum/i],
  ['المنيا', /المنيا|Minya|Minia/i],
  ['أسيوط', /أسيوط|اسيوط|Asyut|Assiut/i],
  ['سوهاج', /سوهاج|Sohag|Suhag/i],
  ['قنا', /قنا|Qena|Qina/i],
  ['الأقصر', /الأقصر|الاقصر|Luxor/i],
  ['أسوان', /أسوان|اسوان|Aswan|Assuan/i],
];
// Districts that name their governorate without naming it. Only districts I am sure of.
const BR_DISTRICTS = [
  ['القاهرة', /nasr city|heliopolis|maadi|mokattam|new cairo|zamalek|downtown|abbaseya|abbasiya|helwan|madinty|rehab|مدينة نصر|مصر الجديدة|المعادي|حلوان|المرج|عين شمس|الزيتون/i],
  ['الجيزة', /6th of october|sheikh zayed|sheikh zaid|dokki|mohandessin|haram|faisal|imbaba|فيصل|الدقي|المهندسين|الهرم|امبابة|6 اكتوبر|الشيخ زايد/i],
  ['الإسكندرية', /sidi gaber|smouha|sporting|gleem|agami|bourj al arab|سموحة|سيدي جابر|العجمي|برج العرب|المنتزة/i],
  ['القليوبية', /shubra el kheima|qalyub|بنها|قليوب/i],
];
// Reference points: every branch whose own address names its governorate, as [lat, lon, governorate].
// They are used only for a branch whose address says nothing at all; the nearest one is adopted when it is
// close and no other governorate is anywhere near. Nothing is guessed further than that.
const BR_POINTS = [
  [30.1059,31.3254,'القاهرة'],
  [30.0354,31.2471,'بورسعيد'],
  [30.0081,31.4266,'القاهرة'],
  [30.0371,31.2346,'القاهرة'],
  [30.0062,31.4789,'القاهرة'],
  [30.0827,31.2619,'القاهرة'],
  [30.1411,31.3518,'القاهرة'],
  [30.0378,31.1896,'الجيزة'],
  [30.0502,31.2558,'بورسعيد'],
  [30.1513,31.3344,'القاهرة'],
  [30.0397,31.3326,'القاهرة'],
  [30.0444,31.2357,'القاهرة'],
  [30.1954,31.1355,'القليوبية'],
  [30.1598,31.3216,'القليوبية'],
  [30.1306,31.3489,'السويس'],
  [30.152,31.3159,'القليوبية'],
  [30.1384,31.2393,'القليوبية'],
  [30.0555,31.1888,'الجيزة'],
  [30.1681,31.3132,'القليوبية'],
  [30.1865,31.411,'القاهرة'],
  [30.091,31.3227,'القاهرة'],
  [30.2346,31.4683,'القليوبية'],
  [30.148,31.2951,'القليوبية'],
  [30.0512,31.3656,'القاهرة'],
  [30.084,31.2873,'القاهرة'],
  [30.1076,31.3078,'القاهرة'],
  [30.3422,31.6926,'الشرقية'],
  [30.1174,31.3172,'القاهرة'],
  [30.0057,31.4286,'القاهرة'],
  [30.0817,31.365,'السويس'],
  [30.0632,31.0275,'القاهرة'],
  [29.9614,31.2781,'الغربية'],
  [29.9985,31.1716,'الجيزة'],
  [30.0172,31.4132,'القاهرة'],
  [29.9818,31.3175,'القاهرة'],
  [29.9617,31.2781,'القاهرة'],
  [30.2312,31.4558,'القليوبية'],
  [30.0749,31.4317,'القاهرة'],
  [30.0593,30.9467,'الجيزة'],
  [30.0176,31.4971,'القاهرة'],
  [30.0782,31.6671,'القاهرة'],
  [29.9691,30.9483,'الجيزة'],
  [30.095,31.3209,'القاهرة'],
  [30.0729,31.3476,'القاهرة'],
  [30.0411,31.4755,'القاهرة'],
  [30.0554,30.9427,'الجيزة'],
  [29.2905,32.601,'السويس'],
  [29.9647,31.3243,'القاهرة'],
  [29.9948,31.5463,'القاهرة'],
  [30.9719,28.7414,'الإسكندرية'],
  [30.0654,31.262,'القاهرة'],
  [30.0884,31.2995,'القاهرة'],
  [30.1039,31.3199,'القاهرة'],
  [30.0458,31.2133,'الجيزة'],
  [30.1244,31.3352,'القاهرة'],
  [30.1065,31.3137,'القاهرة'],
  [30.1309,31.2291,'قنا'],
  [30.106,31.215,'الجيزة'],
  [30.1361,31.2676,'القليوبية'],
  [30.127,31.3494,'السويس'],
  [30.1223,31.319,'القاهرة'],
  [30.0474,31.3973,'القاهرة'],
  [30.065,31.2725,'القاهرة'],
  [30.1137,31.2968,'القاهرة'],
  [30.0609,31.3564,'القاهرة'],
  [30.1083,31.3186,'القاهرة'],
  [30.1221,31.3344,'القاهرة'],
  [30.1054,31.3067,'القاهرة'],
  [30.0768,31.2514,'القاهرة'],
  [30.0987,31.2896,'القاهرة'],
  [30.1334,31.2778,'القليوبية'],
  [30.088,31.2113,'الجيزة'],
  [30.0337,31.2393,'القاهرة'],
  [30.0469,31.3261,'القاهرة'],
  [30.0476,31.3791,'القاهرة'],
  [30.1271,31.3138,'بورسعيد'],
  [30.0415,31.196,'الجيزة'],
  [30.0816,31.1959,'الجيزة'],
  [30.039,31.3726,'القاهرة'],
  [30.0657,31.2096,'الجيزة'],
  [30.0391,31.2017,'الجيزة'],
  [30.0642,31.4797,'القاهرة'],
  [30.0948,31.2892,'القاهرة'],
  [30.038,31.3435,'القاهرة'],
  [30.0029,31.1657,'الجيزة'],
  [30.0954,31.3059,'القاهرة'],
  [30.1149,31.3171,'القاهرة'],
  [30.0395,31.2086,'الجيزة'],
  [30.0512,31.3351,'القاهرة'],
  [30.0087,31.1885,'الجيزة'],
  [30.0535,31.3619,'القاهرة'],
  [30.0108,31.1765,'الجيزة'],
  [29.9859,31.1606,'الجيزة'],
  [29.8279,31.3697,'القاهرة'],
  [29.8509,31.2762,'الجيزة'],
  [30.0028,31.2423,'القاهرة'],
  [30.1756,31.2201,'القليوبية'],
  [30.5692,31.0028,'المنوفية'],
  [29.8941,31.0612,'الجيزة'],
  [30.1812,31.2115,'قنا'],
  [29.9913,31.2029,'الجيزة'],
  [30.0147,31.4989,'القاهرة'],
  [30.0406,31.3343,'القاهرة'],
  [30.0654,31.388,'القاهرة'],
  [29.9587,31.2512,'القاهرة'],
  [29.9925,31.1546,'الجيزة'],
  [31.2674,29.9877,'الإسكندرية'],
  [30.8798,29.6161,'الإسكندرية'],
  [29.9451,31.0508,'الجيزة'],
  [30.0974,31.3128,'السويس'],
  [30.1283,31.3213,'القاهرة'],
  [31.2132,29.9681,'الإسكندرية'],
  [30.0515,31.3661,'القاهرة'],
  [30.0748,31.302,'القاهرة'],
  [30.0019,31.1687,'الجيزة'],
  [30.4627,31.1687,'القليوبية'],
  [30.9904,28.6795,'مطروح'],
  [30.8772,29.358,'مطروح'],
  [31.0882,29.751,'الإسكندرية'],
  [31.1101,29.7874,'الإسكندرية'],
  [30.0861,31.2484,'القاهرة'],
  [30.0563,31.205,'الجيزة'],
  [29.9652,31.2487,'القاهرة'],
  [30.1185,31.2625,'القليوبية'],
  [29.9945,31.16,'شمال سيناء'],
  [30.119,31.3325,'القاهرة'],
  [30.0673,31.3346,'القاهرة'],
  [30.0617,31.4815,'القاهرة'],
  [30.0746,31.3374,'القاهرة'],
  [30.1033,31.3742,'القاهرة'],
  [30.0154,31.2818,'القاهرة'],
  [30.137,31.6133,'القاهرة'],
  [29.9622,31.3214,'القاهرة'],
  [30.0382,31.2114,'الجيزة'],
  [30.121,31.1315,'الجيزة'],
  [30.1029,31.6378,'القاهرة'],
  [29.9603,31.2576,'القاهرة'],
  [30.1938,31.4602,'القليوبية'],
  [30.0721,31.2474,'القاهرة'],
  [29.982,31.3546,'القاهرة'],
  [30.1364,31.3088,'الغربية'],
  [30.1175,31.266,'قنا'],
  [30.0032,31.1731,'الجيزة'],
  [30.0695,31.2277,'القاهرة'],
  [30.1165,31.349,'القاهرة'],
  [30.0577,31.3534,'القاهرة'],
  [29.9797,31.1482,'الجيزة'],
  [29.948,31.0534,'الجيزة'],
  [30.0381,31.2436,'السويس'],
  [30.0061,31.1678,'الجيزة'],
  [30.0972,31.2807,'القاهرة'],
  [30.139,31.3872,'القاهرة'],
  [30.1542,31.3347,'القاهرة'],
  [29.952,31.1971,'الجيزة'],
  [29.9406,31.2026,'الجيزة'],
  [29.952,31.1971,'الجيزة'],
  [30.1988,31.2725,'القليوبية'],
  [30.3529,31.2012,'القليوبية'],
  [30.2632,31.485,'القليوبية'],
  [30.0121,31.4897,'القاهرة'],
  [29.96,31.26,'القاهرة'],
  [30.8223,29.1741,'الإسكندرية'],
  [30.7955,30.9843,'الغربية'],
  [29.9827,31.3399,'القاهرة'],
  [31.2119,29.9473,'الإسكندرية'],
  [30.1332,31.1685,'الجيزة'],
  [30.0706,31.3351,'القاهرة'],
  [29.8409,31.3417,'القاهرة'],
  [30.993,28.6745,'الإسكندرية'],
  [30.4201,30.9487,'بورسعيد'],
  [30.7111,31.2387,'القليوبية'],
  [30.8806,31.3249,'الدقهلية'],
  [30.7165,31.2561,'بورسعيد'],
  [30.012,31.4892,'القاهرة'],
  [30.5788,31.511,'الشرقية'],
  [30.96,28.7575,'مطروح'],
  [30.7156,31.2438,'الغربية'],
  [30.5785,31.5109,'الشرقية'],
  [30.0008,31.1513,'الجيزة'],
  [29.8583,31.2291,'الجيزة'],
  [31.0042,31.1454,'الغربية'],
  [29.9972,31.156,'الجيزة'],
  [31.1448,31.6318,'الدقهلية'],
  [30.2496,31.206,'القليوبية'],
  [30.8159,29.0414,'مطروح'],
  [31.0032,29.6142,'الإسكندرية'],
  [30.8221,29.1787,'مطروح'],
  [31.2354,30.9995,'كفر الشيخ'],
  [30.0302,31.0219,'الجيزة'],
  [30.0302,31.0212,'الجيزة'],
  [30.2423,31.7261,'الإسماعيلية'],
  [30.1086,31.7498,'القاهرة'],
  [30.3292,31.0022,'المنوفية'],
  [30.0286,31.0217,'الجيزة'],
  [30.0293,31.0227,'الجيزة'],
  [30.0294,31.0234,'الجيزة'],
  [30.7525,31.4597,'الشرقية'],
  [30.0276,31.0197,'الجيزة'],
  [30.0285,31.0227,'الجيزة'],
  [30.1625,30.8195,'القاهرة'],
  [30.031,31.0201,'الجيزة'],
  [30.0305,31.0211,'الجيزة'],
  [30.0306,31.0217,'الجيزة'],
  [30.0313,31.0204,'الجيزة'],
  [30.2432,31.7269,'الشرقية'],
  [30.0575,30.9592,'الجيزة'],
  [30.03,31.021,'الجيزة'],
  [30.0604,31.0064,'الجيزة'],
  [30.1638,30.8217,'القاهرة'],
  [29.9892,31.1472,'الجيزة'],
  [30.0294,31.4964,'القاهرة'],
  [29.9701,31.2878,'القاهرة'],
  [29.9664,31.2699,'القاهرة'],
  [30.0487,31.5168,'القاهرة'],
  [30.0511,31.3656,'القاهرة'],
  [30.0486,31.5167,'القاهرة'],
  [30.0553,31.2032,'الجيزة']
];
const kmBetween = (a, b) => {
  const rad = (d) => d * Math.PI / 180;
  const dLat = rad(b[0] - a[0]), dLon = rad(b[1] - a[1]);
  const x = Math.sin(dLat / 2) ** 2 + Math.cos(rad(a[0])) * Math.cos(rad(b[0])) * Math.sin(dLon / 2) ** 2;
  return 2 * 6371 * Math.asin(Math.sqrt(x));
};
/** Coordinates of a branch: an explicit lat/lon, else the ones inside its maps link. */
function branchCoords(b) {
  if (b && typeof b.lat === 'number' && typeof b.lon === 'number') return [b.lat, b.lon];
  const m = /!3d(-?[\d.]+)!4d(-?[\d.]+)/.exec((b && b.mapsUrl) || '');
  return m ? [+m[1], +m[2]] : null;
}
/** City for a branch, in this order: the stored city (it always wins), the governorate named in the address,
 *  a known district, then the nearest reference point if it is within 15 km and at least 2.5x closer than any
 *  other governorate. Otherwise '' and the UI says «مدينة غير محددة». */
function branchCity(b) {
  if (b && typeof b.city === 'string' && b.city.trim()) return b.city.trim();
  const a = (b && typeof b.address === 'string') ? b.address : '';
  if (a) {
    for (const [name, re] of BR_GOVS) if (re.test(a)) return name;
    for (const [name, re] of BR_DISTRICTS) if (re.test(a)) return name;
  }
  const ll = branchCoords(b);
  if (!ll) return '';
  let d1 = Infinity, g1 = '', d2 = Infinity;
  for (const p of BR_POINTS) {
    const d = kmBetween(ll, [p[0], p[1]]);
    if (d < d1) { if (g1 && g1 !== p[2]) d2 = d1; d1 = d; g1 = p[2]; }
    else if (p[2] !== g1 && d < d2) d2 = d;
  }
  return (g1 && d1 <= 15 && d2 >= d1 * 2.5) ? g1 : '';
}
// Map link: a stored maps URL, else coordinates, else nothing. Never a text guess.
function branchMapHref(b) {
  if (b && typeof b.mapsUrl === 'string' && /^https?:\/\//.test(b.mapsUrl)) return b.mapsUrl;
  const la = b && (typeof b.lat === 'number' ? b.lat : null);
  const ln = b && (typeof b.lng === 'number' ? b.lng : typeof b.lon === 'number' ? b.lon : null);
  if (la !== null && ln !== null) return 'https://www.google.com/maps/search/?api=1&query=' + la + ',' + ln;
  return '';
}
function branchesBlock(name, info, deps) {
  const h = deps.h, icon = deps.icon, t = deps.t;
  const fmt = deps.fmt || ((n) => String(n));
  const list = (info && Array.isArray(info.branchList)) ? info.branchList : [];
  if (!list.length) return null;
  const groups = new Map();
  for (const b of list) {
    const c = branchCity(b);
    if (!groups.has(c)) groups.set(c, []);
    groups.get(c).push(b);
  }
  const cities = [...groups.entries()].sort((x, y) => (x[0] ? 0 : 1) - (y[0] ? 0 : 1) || y[1].length - x[1].length);
  const el = h('section', { class: 'branches' }, h('h2', { class: 'sec', text: t('store_branches') }));
  cities.forEach(([city, branches], i) => {
    const rows = branches.map((b) => {
      const mapHref = branchMapHref(b);
      const tel = b && b.phone ? String(b.phone).replace(/[^\d+]/g, '') : '';
      return h('article', { class: 'bcard' },
        h('div', { class: 'bmain' },
          h('strong', { class: 'bname', text: (b && b.name) || city || t('unavailable') }),
          h('p', { class: 'baddr' }, icon('pin', 16), h('span', { dir: 'auto', text: (b && b.address) || t('unavailable') })),
          h('div', { class: 'bact' },
            mapHref
              ? h('a', { class: 'btn sm', href: mapHref, target: '_blank', rel: 'noopener noreferrer' }, icon('compass', 16), t('store_map'))
              : h('span', { class: 'bact-off', text: t('store_map') + ': ' + t('unavailable') }),
            b && b.phone
              ? h('a', { class: 'btn sm', href: 'tel:' + tel }, icon('phone', 16), h('span', { class: 'num', dir: 'ltr', text: b.phone }))
              : h('span', { class: 'bact-off', text: t('store_phone') + ': ' + t('unavailable') }))),
        );
    });
    el.append(h('details', { class: 'bcity', open: i === 0 },
      h('summary', null,
        h('span', { class: 'cname', text: city || t('city_unknown') }),
        h('span', { class: 'cnt', text: t('branches_count', { n: fmt(branches.length) }) }),
        h('span', { class: 'plus', 'aria-hidden': 'true' }, icon('chevD', 18))),
      h('div', { class: 'bbody' },
        h('div', { class: 'bthead', 'aria-hidden': 'true' }, h('span', { text: t('store_address') })),
        rows)));
  });
  return el;
}

// ---------- bank & card offers ----------
// A bank offer is a code offer, so it belongs in أوفر بلس with all the others: one filter row for the
// section, one card design. codes.json (written by the data owner) already carries them with the Arabic
// title, the cap, the card required, the end date and the bank's own page as the source, and those cards
// render through codeCard() like every other entry.
// bank-offers.json is kept only as a top-up: an offer that is in that file but not yet in codes.json is
// added here as an ordinary entry, so it gets the same card instead of a second, different-looking one.
const BANK_FILE = 'data/bank-offers.json';
let BANK_DONE = false;

async function loadBank() {
  const get = async (u) => {
    const r = await fetch(u, { cache: 'no-cache' });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    const j = await r.json();
    if (!j || !Array.isArray(j.offers)) throw new Error('shape');
    return j;
  };
  // GitHub raw serves a cached copy for a few minutes after a push, so ask for a fresh one every load.
  // The build copies bank-offers.json into the site, so the file we ship is the one we read: same origin, no
  // GitHub call at runtime. The remote copy stays only as a last resort if the shipped file is missing.
  try { return await get(BANK_FILE + '?t=' + Date.now()); }
  catch {
    const remote = (CONFIG.dataBase || '') + 'bank-offers.json?t=' + Date.now();
    try { return await get(remote); } catch { return null; }
  }
}

// The bank feed names stores in Latin ("HyperOne"); codes.json and the app use the Arabic name.
function bankStoreAr(latin) {
  const k = String(latin || '').trim().toLowerCase();
  if (!k) return '';
  for (const [ar, en] of Object.entries(STORE_EN)) if (String(en).trim().toLowerCase() === k) return ar;
  const stores = S.data && S.data.stores ? S.data.stores : new Map();
  for (const [ar, info] of stores) if (info && String(info.nameEn || '').trim().toLowerCase() === k) return ar;
  return String(latin || '').trim();
}

function bankEntry(o) {
  const title = String(o.title || '').trim();
  const installment = o.type === 'installment';
  const months = /(\d+)\s*(?:months?|شهر|شهور)/i.exec(title);
  const min = Number(o.minSpend), cap = Number(o.maxDiscount);
  const src = /^https:\/\//i.test(String(o.source || '')) ? String(o.source) : null;
  const store = bankStoreAr(o.store);
  return {
    type: installment ? 'installment' : 'code',
    code: o.code ? String(o.code).trim() : null,
    source: 'bank', sourceName: o.bank || null, store, stores: [store],
    value: title ? { en: title } : null,
    minAmount: Number.isFinite(min) && min >= 0 ? min : null,
    cap: Number.isFinite(cap) && cap > 0 ? cap : null,
    appliesTo: Array.isArray(o.appliesTo) ? o.appliesTo.filter((x) => typeof x === 'string' && x.trim()) : [],
    howTo: o.usage || null, terms: o.conditions || null, cards: o.cardRequired || null,
    sourceUrl: src, link: null, validFrom: null, validTo: o.validTo || null,
    verified: true, best: false, bestFor: [],
    months: months ? Number(months[1]) : null,
    interestFree: installment ? /0\s*%|interest[- ]free/i.test(title) : null,
  };
}

async function bankSupplement() {
  if (BANK_DONE) return;
  BANK_DONE = true;
  const data = await loadBank();
  if (!data || !Array.isArray(S.codes)) return;
  const today = S.today;
  const codes = new Set(S.codes.map((e) => String(e.code || '').trim().toUpperCase()).filter(Boolean));
  let added = 0;
  for (const o of data.offers || []) {
    const e = bankEntry(o);
    if (!e.store || (e.validTo && today && e.validTo < today)) continue;
    if (e.code) { if (codes.has(e.code.toUpperCase())) continue; codes.add(e.code.toUpperCase()); }
    else if (S.codes.some((x) => x.type === e.type && x.store === e.store && x.minAmount === e.minAmount && x.cap === e.cap)) continue;
    S.codes.push(e);
    added++;
  }
  if (added) renderView(true);
}

function storeInfoBlock(name, compact) {
  const info = S.data && S.data.stores ? S.data.stores.get(name) : null;
  const branches = info && info.branchList ? info.branchList : [];
  const row = (label, node) => h('div', { class: 'cline' }, h('span', { class: 'dim', text: label }), node);
  if (!branches.length || compact) {
    if (!info || !info.phone) return compact ? null : h('div', { class: 'sinfo' }, h('strong', { text: sname(name) }));
    return h('div', { class: 'sinfo' }, h('strong', { text: sname(name) }), row(t('store_phone'), phoneLink(info.phone)));
  }
  return h('div', { class: 'sinfo' }, h('h2', { class: 'sec', text: `${sname(name)} · ${t('store_branches')}` }),
    branches.map((b) => h('div', { class: 'sbranch' },
      b.name && h('strong', { text: b.name }),
      b.address && h('div', { text: b.address }),
      b.mapsUrl && h('a', { class: 'btn sm', href: b.mapsUrl, target: '_blank', rel: 'noopener noreferrer' }, icon('link', 16), t('store_map')),
      b.phone && row(t('store_phone'), phoneLink(b.phone)),
      b.deliveryPhone && row(t('store_delivery_phone'), phoneLink(b.deliveryPhone)))),
    info.phone && !branches.some((b) => b.phone) ? row(t('store_phone'), phoneLink(info.phone)) : null);
}

// ---------- magazine viewer (inside the app): one continuous vertical column of whole pages, page counter ----------
// No swipe, no crop, no boxes drawn on the pages. Each page is the original image at its full resolution, as wide as the column.
function openFlyer(offer, file, store, opts = {}) {
  const dlg = $('viewer'); clear(dlg); dlg.scrollTop = 0;
  if (dlg._ac) dlg._ac.abort(); const ac = dlg._ac = new AbortController(); // listeners of an earlier opening are removed
  const storeName0 = store || (offer && offer.store);
  const mag = magazineStores().find((x) => x.store === storeName0);
  const first = offer ? offer.flyerFile : file;
  // an edition link shows that edition only; browsing a store's magazine still shows every page of the store
  const pages = opts.pages && opts.pages.length ? opts.pages : (mag && mag.pages.length ? mag.pages : [first]);
  const counter = h('span', { class: 'vcount', 'aria-live': 'polite' });
  const close = () => { ac.abort(); if (dlg.open) dlg.close(); };
  // opened from a shared /catalog link: closing goes to the store page, never out of the site
  const back = h('button', { class: 'btn primary', type: 'button', onclick: () => { close(); if (opts.leave) { history.replaceState(null, '', '/#/store/' + encodeURIComponent(storeName0)); route(); return; } if (history.state && history.state.viewer) history.back(); } }, icon('back', 18), t('back'));
  let els = []; let userScrolled = false; let full = false; let startIdx = 0; let settled = false;
  const setCount = (n) => { counter.textContent = t('page_x_of_y', { x: fmtNum(n), y: fmtNum(pages.length) }); };
  function onScroll() {
    // until the start page has been positioned, the counter keeps showing it instead of the top of the stack
    if (!settled) return;
    const mid = dlg.getBoundingClientRect().top + dlg.clientHeight / 2; let cur = 0;
    els.forEach((el, k) => { if (el.getBoundingClientRect().top <= mid) cur = k; });
    // the last page is often shorter than the viewport, so the bottom of the stack counts as that page
    if (dlg.scrollTop + dlg.clientHeight >= dlg.scrollHeight - 4) cur = els.length - 1;
    setCount(cur + 1);
  }
  const toStart = () => { if (userScrolled || !els[startIdx]) return; dlg.scrollTop = startIdx === 0 ? 0 : els[startIdx].offsetTop - 56; settled = true; onScroll(); };
  // Desktop had no way to enlarge a page, so a small printed price could not be read (owner's report, 15 Dec 2026).
  // The zoom keeps its level across the full-edition view, and a click on a page toggles between fit and 2x.
  let zoom = 1; let zlabel = null; let col = null;
  const applyZoom = () => {
    if (!col) return;
    col.style.width = zoom === 1 ? '' : (zoom * 100) + '%';
    col.style.maxWidth = zoom === 1 ? '' : 'none';
    dlg.style.overflowX = zoom === 1 ? '' : 'auto';
    if (zlabel) zlabel.textContent = fmtNum(Math.round(zoom * 100)) + '%';
  };
  const setZoom = (z) => { zoom = Math.min(3, Math.max(1, z)); applyZoom(); };
  const render = (isFull) => {
    full = isFull; startIdx = isFull ? 0 : (opts.page !== undefined ? opts.page : Math.max(0, pages.indexOf(first))); userScrolled = false; settled = false;
    clear(dlg); dlg.scrollTop = 0;
    const fullBtn = !full && h('button', { class: 'btn sm', type: 'button', onclick: () => render(true) }, t('flyer_open_full'));
    const info = !full && offer ? h('div', { class: 'vinfo' }, h('strong', { text: offer.name }), h('span', { text: money(offer.price) })) : null;
    col = h('div', { class: 'vpages' });
    els = pages.map((f, k) => {
      const img = h('img', { class: 'vpage', src: flyerUrl(f), alt: t('flyer_page', { n: fmtNum(k + 1) }), decoding: 'async', loading: k <= startIdx + 2 ? 'eager' : 'lazy', draggable: 'false' });
      img.addEventListener('click', () => setZoom(zoom === 1 ? 2 : 1), { signal: ac.signal });
      img.onload = toStart;
      // a burst of pages can be rate-limited or drop once: retry the same page before giving up, and keep the
      // placeholder the height of a page so the page counter and the scroll position stay on the right page
      img.onerror = () => {
        if (!img.dataset.retried) { img.dataset.retried = '1'; img.src = flyerAltUrl(f); return; }
        if (!img.dataset.retried2) { img.dataset.retried2 = '1'; img.src = img.src.split('?')[0] + '?r=' + Date.now(); return; }
        img.replaceWith(h('p', { class: 'empty vpage-err', text: t('source_unavailable') }));
      };
      const wrap = h('div', { class: 'vpg', 'data-page': String(k + 1) }, img); col.append(wrap); return wrap;
    });
    zlabel = h('span', { class: 'vzoom-l', 'aria-live': 'polite', text: '100%' });
    const zoomBar = h('div', { class: 'vzoom' },
      h('button', { class: 'btn sm', type: 'button', 'aria-label': t('a_dec'), onclick: () => setZoom(zoom / 1.5) }, '\u2212'),
      zlabel,
      h('button', { class: 'btn sm', type: 'button', 'aria-label': t('a_inc'), onclick: () => setZoom(zoom * 1.5) }, '+'));
    dlg.append(h('div', { class: 'vbar' }, back, counter, h('span', { class: 'grow1' }), zoomBar, fullBtn || ''), info || '', col);
    applyZoom();
    setCount(startIdx + 1); toStart();
  };
  for (const ev of ['wheel', 'touchstart', 'keydown']) dlg.addEventListener(ev, () => { userScrolled = true; settled = true; }, { passive: true, signal: ac.signal });
  dlg.addEventListener('scroll', onScroll, { passive: true, signal: ac.signal });
  render(false);
  if (opts.push !== false) history.pushState({ viewer: 1 }, '');
  dlg.showModal();
  toStart();
}
window.addEventListener('popstate', () => { const d = $('viewer'); if (d && d.open) d.close(); });

// ---------- codes / cashback / discounts ----------
async function copyText(str) {
  try { if (navigator.clipboard && navigator.clipboard.writeText) { await navigator.clipboard.writeText(str); return true; } } catch { /* fall through to the old way */ }
  try {
    const ta = h('textarea', { readonly: true, 'aria-hidden': 'true' }); ta.style.position = 'fixed'; ta.style.insetBlockStart = '0'; ta.style.opacity = '0'; ta.value = str; document.body.append(ta); ta.select(); ta.setSelectionRange(0, str.length);
    const ok = document.execCommand('copy'); ta.remove(); return ok;
  } catch { return false; }
}
function validText(e) {
  if (e.validFrom && e.validTo) return t('codes_valid_range', { a: fmtDate(e.validFrom, lang()), b: fmtDate(e.validTo, lang()) });
  if (!e.validTo) return t('codes_unstated');
  return t('until', { d: fmtDate(e.validTo, lang()) });
}
/** Arabic line that ends in a Latin name ("... Samsung Pay."): keep the final Latin run and its closing period together as one LTR island. */
function bidi(v) {
  // Only a plain Latin word run followed by closing punctuation; a word with a dot, @ or / inside (domain, e-mail, link) is left exactly as written.
  const m = /^([\s\S]*?)((?<![A-Za-z0-9.@\/:_%-])(?:[A-Za-z][A-Za-z0-9&+'-]*\s+)*[A-Za-z][A-Za-z0-9&+'-]*[.!?]+)$/.exec(String(v));
  if (!m || !/[\u0600-\u06FF]/.test(m[1])) return String(v);
  return [m[1], h('span', { class: 'ltr', dir: 'ltr', text: m[2] })];
}
function codeCard(e) {
  const line = (k, v) => v ? h('div', { class: 'cline' }, h('span', { class: 'dim', text: t(k) }), h('span', { dir: 'auto' }, bidi(v))) : null;
  const plain = (v) => (v ? h('div', { class: 'cline' }, h('span', { dir: 'auto' }, bidi(v))) : null);
  const typeKey = { code: 'codes_type_code', cashback: 'codes_type_cashback', discount: 'codes_type_discount', installment: 'codes_type_installment' }[e.type];
  const srcName = e.source === 'store' ? sname(e.at || e.store) : e.sourceName;
  const href = sourceHref(e, S.data && S.data.stores ? S.data.stores.get(e.at || e.store) : null);
  const copyBtn = e.code ? h('button', { class: 'btn sm', type: 'button', onclick: async () => { toast(t((await copyText(e.code)) ? 'codes_copied' : 'codes_copy_fail'), 'ok'); } }, t('codes_copy')) : null;
  return h('article', { class: 'ccard' + (e.isBest ? ' best' : ''), 'data-type': e.type },
    h('div', { class: 'cbadges' }, h('span', { class: 'tag', text: t(typeKey) }), h('span', { class: 'tag bank', text: srcName }), e.isBest && h('span', { class: 'cbest', text: t('codes_best') }),
      h('span', { class: e.verified ? 'cver ok' : 'cver dim', text: t(e.verified ? 'codes_verified' : 'codes_unverified') })),
    pickText(e.value, lang()) && h('div', { class: 'cvalue', dir: 'auto' }, bidi(pickText(e.value, lang()))),
    e.code && h('div', { class: 'crowcode' }, h('code', { class: 'codebox', text: e.code }), copyBtn),
    [plain(t(typeKey)), e.type === 'installment' && plain(t('codes_months', { n: fmtNum(e.months) })), e.type === 'installment' && plain(t(e.interestFree ? 'codes_interest_free' : 'codes_interest')),
      plain(e.minAmount != null ? t('codes_min', { v: money(e.minAmount) }) : t('codes_min_unstated')), e.cap != null && plain(t('codes_cap', { v: money(e.cap) })),
      e.appliesTo && e.appliesTo.length ? h('div', { class: 'cline' }, h('span', { class: 'dim', text: t('codes_applies') }), h('span', {}, e.appliesTo.map((x) => h('div', {}, bidi(pickText(x, lang())))))) : null,
      line('codes_howto', pickText(e.howTo, lang())), line('codes_terms', pickText(e.terms, lang())), line('codes_cards', pickText(e.cards, lang())), line('codes_valid', validText(e))],
    href && h('a', { class: 'btn ghost csource', href, target: '_blank', rel: 'noopener noreferrer', 'aria-label': t('codes_source_aria', { n: srcName }) },
      icon('link', 18), h('span', { text: [...srcName].length <= 20 ? `${t('codes_source')} · ${srcName}` : t('codes_source') })));
}
function codesView() {
  const by = activeByStore(S.codes, S.today);
  const all = [...S.groceries, ...S.clothing]; const counts = new Map();
  for (const o of all) counts.set(o.store, (counts.get(o.store) || 0) + 1);
  // only stores with at least one entry valid today are listed (the keys of activeByStore); a store with no entries does not appear at all
  const mag = magazineStores().map((m) => m.store);
  const rank = (s) => (mag.includes(s) ? mag.indexOf(s) : 1000 - Math.min(counts.get(s) || 0, 999) / 1000);
  // a store is listed only when it is KNOWN (has an offer in the app, or is in stores.json) AND holds an entry valid today; an unknown (misspelled) name is dropped silently
  const known = new Set([...counts.keys(), ...(S.data && S.data.stores ? S.data.stores.keys() : [])]);
  const brands = [...by.keys()].filter((s) => known.has(s)).sort((a, b) => rank(a) - rank(b));
  const TYPE_ORDER = ['code', 'installment', 'discount', 'cashback'];
  const present = new Set(); for (const s of brands) for (const e of by.get(s)) present.add(e.type); // only entries of listed (known) stores count
  const types = TYPE_ORDER.filter((x) => present.has(x));
  let filter = 'all';
  const chipsRow = h('div', { class: 'chips', role: 'group' });
  const box = h('div', { class: 'codes-list cgrid' });
  const draw = () => {
    clear(chipsRow);
    for (const k of ['all', ...types]) chipsRow.append(chip(t('codes_filter_' + k), filter === k, () => { filter = k; draw(); }));
    clear(box);
    const shown = brands.map((s) => [s, by.get(s).filter((e) => filter === 'all' || e.type === filter)]).filter(([, l]) => l.length);
    if (!shown.length) { box.append(h('p', { class: 'empty', text: t('codes_empty_all') })); return; }
    for (const [s, list] of shown) box.append(h('section', { class: 'cbrand' }, h('h2', { text: sname(s) }), list.map(codeCard)));
  };
  const v = h('section', { class: 'view codes' }, h('div', { class: 'codes-top' }, h('h1', { text: t('codes_title') }), chipsRow), S.codesUpdated && h('p', { class: 'dim small', text: `${t('codes_updated')}: ${fmtDate(S.codesUpdated, lang())}` }), box);
  draw();
  return v;
}

// ---------- nearby ----------
function nearbyAreas() {
  const m = new Map();
  for (const info of S.data.stores.values()) for (const b of (info.geo || [])) {
    const c = (b.city || '').trim();
    if (!c || !/[؀-ۿ]/.test(c)) continue;
    const e = m.get(c) || { n: 0, lat: 0, lng: 0 };
    e.n++; e.lat += b.lat; e.lng += b.lng; m.set(c, e);
  }
  return [...m.entries()].map(([name, e]) => ({ name, n: e.n, lat: e.lat / e.n, lng: e.lng / e.n })).sort((a, b) => b.n - a.n);
}

function nearbyView() {
  const v = h('section', { class: 'view' }, h('h1', { text: t('nearby') }));
  const out = h('div', { class: 'results' });
  const pick = h('div', { class: 'areapick', hidden: true });
  let built = false;
  const fillPick = () => {
    if (built) return;
    built = true;
    clear(pick);
    pick.append(h('p', { class: 'dim small', text: t('pick_area_note') }));
    for (const a of nearbyAreas()) pick.append(h('button', { class: 'chip', type: 'button', onclick: () => setArea(a) }, a.name));
  };
  const setArea = (a) => {
    S.nearby = { list: nearestBranches(S.data.stores, { lat: a.lat, lng: a.lng }, { limit: 5000, maxKm: 250 }), src: a.name };
    pick.hidden = true;
    draw();
  };
  const draw = () => {
    clear(out);
    if (S.nearby && S.nearby.error) { out.append(h('p', { class: 'note', text: t(S.nearby.error) })); return; }
    if (S.nearby && S.nearby.busy) { out.append(h('p', { class: 'dim', text: t('loc_finding') })); return; }
    // A direct link (/#/nearby) arrived with nothing chosen yet and drew an empty box under the two buttons: the
    // customer saw a title and white space and no idea what to press (defect #17, 19 Dec 2026). Say it in one line.
    if (!S.nearby || !S.nearby.list) { out.append(h('p', { class: 'dim', text: t('nearby_hint') })); return; }
    if (!S.nearby.list.length) { out.append(h('p', { class: 'empty', text: t('no_nearby') })); return; }
    out.append(h('p', { class: 'dim small', text: S.nearby.src ? t('from_area') + ': ' + S.nearby.src : t('from_device') }));
    // One row per BRANCH, nearest first (owner's decision, 17 Dec 2026: the answer is the nearest branch, not the
    // nearest store). The store stays the row's title and the branch sits under it, so the row looks the same and a
    // customer can tell which branch is 1.2 km away from the one 9 km away. Rows that share a branch name and store
    // are not repeated.
    const seen = new Set();
    const rows = S.nearby.list
      .filter((b) => { const k = b.store + '|' + (b.name || '') + '|' + b.lat.toFixed(3) + ',' + b.lng.toFixed(3); if (seen.has(k)) return false; seen.add(k); return true; })
      .sort((a, b) => a.km - b.km);
    const kmText = (km) => (km < 0.1 ? t('km_here') : fmtNum(Math.round(km * 10) / 10) + ' ' + t('km'));
    const list = h('div', { class: 'nearlist' });
    for (const b of rows) {
      list.append(h('a', { class: 'crow nearrow', href: '#/store/' + encodeURIComponent(b.store) },
        h('span', { class: 'nwrap' },
          h('span', { class: 'nname', text: sname(b.store) }),
          (b.name || b.city) && h('span', { class: 'nlat', text: [b.name, b.city].filter(Boolean).join(' · ') }),
          !b.name && !b.city && sLatin(b.store) && h('span', { class: 'nlat', text: sLatin(b.store) })),
        h('span', { class: 'dim', text: kmText(b.km) })));
    }
    out.append(list);
  };
  const ask = () => {
    if (!navigator.geolocation) { S.nearby = { error: 'loc_unavailable' }; draw(); fillPick(); pick.hidden = false; return; }
    S.nearby = { busy: true }; draw();
    navigator.geolocation.getCurrentPosition(
      (pos) => { S.nearby = { list: nearestBranches(S.data.stores, { lat: pos.coords.latitude, lng: pos.coords.longitude }, { limit: 5000, maxKm: 120 }) }; pick.hidden = true; draw(); },
      (err) => { S.nearby = { error: err && err.code === 1 ? 'loc_denied' : 'loc_unavailable' }; draw(); fillPick(); pick.hidden = false; },
      { enableHighAccuracy: false, timeout: 15000, maximumAge: 300000 });
  };
  v.append(
    h('div', { class: 'nearctl' },
      h('button', { class: 'btn primary', type: 'button', onclick: ask }, icon('pin', 18), t('use_location')),
      h('button', { class: 'btn ghost', type: 'button', onclick: () => { fillPick(); pick.hidden = !pick.hidden; } }, t('choose_area'))),
    pick, out);
  if (S.nearby && S.nearby.error) { fillPick(); pick.hidden = false; }
  queueMicrotask(draw);
  return v;
}

// ---------- cart ----------
// ---------- favorites (device only) ----------
function favView() {
  const list = favOffers();
  const v = h('section', { class: 'view' }, h('h1', { text: list.length ? t('fav_count', { n: fmtNum(list.length) }) : t('fav_title') }));
  if (!list.length) {
    v.append(h('div', { class: 'empty' }, h('p', { text: t('fav_empty') }),
      h('button', { class: 'btn primary', type: 'button', onclick: () => go('#/offers') }, t('fav_browse'))));
    return v;
  }
  v.append(h('div', { class: 'count', text: t('count_offers', { n: fmtNum(list.length) }) }));
  const grid = h('div', { class: 'grid' }, list.slice(0, S.shown).map((o) => offerCard(o)));
  v.append(grid);
  if (list.length > S.shown) v.append(h('button', { class: 'btn more', type: 'button', onclick: () => { S.shown += PAGE; renderView(true); } }, t('show_more')));
  zoomSmallThumbs(grid).catch(() => {});
  return v;
}

/** The number on the cart icon: what the customer can still buy. An ended offer stays in the cart with its own
 *  «انتهى» tag, but it is not a number on the icon - the icon said 3 while the total said 0.00 (owner's survey
 *  report, 17 Dec 2026). An offer that vanished from the data is counted out the same way. */
function cartLiveCount() {
  let n = 0;
  for (const [id, it] of Object.entries((S.cart && S.cart.items) || {})) {
    const o = S.byId.get(id);
    if (!o) continue;
    if (o.endDate && String(o.endDate).slice(0, 10) < String(S.today || '')) continue;
    n += it.qty;
  }
  return n;
}

function cartView() {
  // An offer that ended stays in the cart where the customer left it, on a red card that says so, and it is never
  // counted in the total (owner's decision, 15 Dec 2026: «السلة متفضاش لوحدها… العرض المنتهي يفضل في مكانه»).
  const soon = endingSoon(S.cart, S.today);
  const g = groupCart(S.cart, S.byId, S.today, S.data ? S.data.stores : new Map());
  const v = h('section', { class: 'view' }, h('h1', { text: t('cart_title') }));
  if (!S.auth.user) v.append(h('p', { class: 'note', text: t('cart_local_note') }));
  if (!g.groups.length) { v.append(h('p', { class: 'empty', text: t('cart_empty') })); return v; }
  v.append(h('div', { class: 'summary' },
    h('div', {}, h('span', { class: 'dim', text: t('cart_total') }), h('strong', { text: money(g.total) })),
    h('div', {}, h('span', { class: 'dim', text: t('cart_saving') }), h('strong', { class: 'good', text: `${money(g.saving)}${g.pct ? ' ' + fmtPctParens(g.pct) : ''}` }))));
  // The ended offers are still on the page, so the total has to say what it left out.
  const endedTotal = g.groups.reduce((n, grp) => n + grp.items.reduce((m, it) => m + (it.expired ? Number(it.offer.price || 0) * it.qty : 0), 0), 0);
  // One button clears every ended offer at once: the cart used to ask for a tap per row, and a cart full of ended
  // offers read as a broken page (owner's survey report, 17 Dec 2026).
  if (endedTotal > 0) v.append(h('div', { class: 'ended-row' },
    h('p', { class: 'ended-total', text: t('cart_ended_total', { x: money(endedTotal) }) }),
    h('button', { class: 'btn sm ghost clear-ended', type: 'button', onclick: () => {
      for (const grp of g.groups) for (const it of grp.items) if (it.expired) S.cart = removeItem(S.cart, it.id);
      saveCart(); renderView(true);
    } }, t('cart_remove_ended'))));
  for (const grp of g.groups) {
    const info = grp.info;
    // The stored website goes through new URL(), so it arrives as «https://www.hyperone.com.eg/»: printed in the RTL
    // line that trailing slash jumps to the left edge and the address reads «/www.hyperone.com.eg» (owner's report,
    // 13 Dec 2026). So the address is shown without a trailing slash, and the link itself is isolated LTR.
    const siteUrl = (v) => 'https://' + String(v || '').trim().replace(/^[a-z]+:\/*/i, '').replace(/^\/+/, '').replace(/\/+$/, '');
    const line = (label, val, link) => val ? h('div', { class: 'ln' }, h('span', { class: 'dim', text: label + ': ' }), link ? h('a', { href: siteUrl(val), dir: 'ltr', target: '_blank', rel: 'noopener noreferrer', text: siteUrl(val).replace(/^https?:\/\//, '') }) : h('span', { text: val })) : h('div', { class: 'ln' }, h('span', { class: 'dim', text: label + ': ' }), h('span', { class: 'na', text: t('unavailable') }));
    const pk = info && phoneKindLabel(info.phoneKind, lang());
    v.append(h('section', { class: 'store-box' },
      h('header', {}, h('h2', { text: sname(grp.store) }),
        // A store whose offers have all ended says so in words: a 0.00 beside the name reads as a defect (owner's
        // decision, 15 Dec 2026: «اكتب كله منتهي»).
        h('div', { class: 'st-sum' }, grp.items.every((it) => it.expired)
          ? h('strong', { class: 'ended-total', text: t('cart_all_ended') })
          : h('strong', { text: money(grp.total) }), grp.saving > 0 && h('span', { class: 'good', text: ` ${t('save')} ${money(grp.saving)} ${fmtPctParens(grp.pct)}` }))),
      h('ul', { class: 'items' }, grp.items.map((it) => h('li', { class: it.expired ? 'expired' : '' },
        thumb(it.offer, 'thumb sm'),
        h('div', { class: 'it-main' }, h('span', { text: it.offer.name }),
          h('span', { class: 'pline-line' }, h('span', { text: money(it.offer.price) }),
            it.offer.oldPrice && it.offer.oldPrice > it.offer.price ? h('s', { class: 'old', text: money(it.offer.oldPrice) }) : h('span', { class: 'old none', text: t('old_price_missing_short') })),
          it.expired && h('span', { class: 'tag ended', text: t('cart_ended_card') }),
          !it.expired && soon.has(it.id) && h('span', { class: 'tag warn', text: t('cart_soon') })),
        h('div', { class: 'qty' },
          h('button', { type: 'button', 'aria-label': t('a_dec'), onclick: () => { S.cart = setQty(S.cart, it.id, it.qty - 1); saveCart(); renderView(true); } }, icon('minus', 16)),
          h('span', { text: fmtNum(it.qty) }),
          h('button', { type: 'button', 'aria-label': t('a_inc'), onclick: () => { S.cart = setQty(S.cart, it.id, it.qty + 1); saveCart(); renderView(true); } }, icon('plus', 16)),
          it.expired
            ? h('button', { type: 'button', class: 'btn sm ghost remove-it', onclick: () => { S.cart = removeItem(S.cart, it.id); saveCart(); renderView(true); } }, t('cart_remove_it'))
            : h('button', { type: 'button', class: 'rm', 'aria-label': t('a_remove'), onclick: () => { S.cart = removeItem(S.cart, it.id); saveCart(); renderView(true); } }, icon('trash', 16)))))),
      (() => {
        // nothing to tell the customer about this store: show no block at all rather than three lines of «غير متاح»
        const rows = [];
        if (info && info.website) rows.push(line(t('store_site'), info.website, true));
        if (info && info.phone) rows.push(line(t('store_phone') + (pk ? ` (${pk})` : ''), info.phone));
        const dl = deliveryLabel(info && info.delivery, lang());
        if (dl) rows.push(line(t('store_delivery'), dl));
        return rows.length ? h('div', { class: 'info' }, rows) : null;
      })()));
  }
  return v;
}

/** The cart's clear button asks first, in the owner's own words, then empties or changes nothing at all. */
function openClearCartConfirm() {
  const dlg = $('dlg'); clear(dlg);
  if (activeCap) { activeCap.remove(); activeCap = null; }
  dlg.className = 'dlg gdlg';
  dlg.addEventListener('close', () => { dlg.className = 'dlg'; }, { once: true });
  dlg.append(
    h('div', { class: 'gtop' }, h('div', { class: 'ghead' }, h('div', { class: 'gname' }, h('h2', { text: t('cart_clear_q') })))),
    h('div', { class: 'guide' }, h('div', { class: 'sh-foot' },
      h('button', { class: 'btn ghost', type: 'button', onclick: () => dlg.close() }, t('cancel')),
      h('button', { class: 'btn primary', type: 'button', onclick: () => { dlg.close(); S.cart = emptyCart(); saveCart(); renderView(); } }, t('cart_clear_ok')))));
  showDlg(dlg);
}

// ---------- route + chrome ----------
function listBase() {
  const r = S.route.name;
  if (r === 'cosmetics') return S.cosmetics;
  if (r === 'clothes') return S.clothing;
  return S.groceries;
}
// Loading: grey cards in the real grid, so the screen has the shape of what is coming instead of a blank page.
function skeletonView() {
  const card = () => h('div', { class: 'card skel' },
    h('div', { class: 'sk sk-thumb' }),
    h('div', { class: 'body' },
      h('div', { class: 'sk sk-line sk-price' }),
      h('div', { class: 'sk sk-line' }),
      h('div', { class: 'sk sk-line sk-short' }),
      h('div', { class: 'sk sk-row' })));
  return h('section', { class: 'view', 'aria-busy': 'true', 'aria-label': t('refreshing') },
    h('div', { class: 'sk sk-count' }),
    h('div', { class: 'grid' }, Array.from({ length: 6 }, card)));
}
const LISTY = ['offers', 'cosmetics', 'clothes', 'store'];
function renderView(keepScroll) {
  const main = $('main'); if (!main) return;
  // a background data load must not paint over the maintenance page
  if (MAINT.on && !MAINT.owner) { renderMaintenance(); return; }
  // /stores/ is a page the build wrote and the app has no screen for it: erasing it would replace a list of 20
  // stores with the generic offers list (owner's decision, 17 Dec 2026). Only the first load of that address
  // reaches here with no hash; every in-app link sets one.
  if (S.route.ssrStores && !location.hash) return;
  const y = window.scrollY;
  clear(main);
  // the owner dashboard needs a session, not the offers data, so it renders before the data guard
  if (S.route.name === 'admin') {
    const root = h('div', { id: 'admin-root', class: 'adm-root' });
    main.append(root);
    window.scrollTo(0, 0);
    import('./admin.js?v=i0a9iv').then((m) => m.mountAdmin(root)).catch(() => { root.append(h('p', { class: 'empty err', text: t('load_fail') })); });
    return;
  }
  if (S.loading && !S.data) { main.append(skeletonView()); return; }
  if (!S.data || !S.data.offers) { main.append(h('p', { class: 'empty err', text: t('load_fail') })); return; }
  const { name, arg } = S.route; let v;
  if (name === 'cart') v = cartView();
  else if (name === 'cmpd') v = cmpDetailView(arg);
  else if (name === 'compare') v = compareView(arg);
  else if (name === 'clothes') v = listView(S.clothing, h('h1', { text: t('nav_clothes') }));
  else if (name === 'cosmetics') v = listView(S.cosmetics, h('h1', { text: t('cosm_title') }));
  else if (name === 'magazines') v = magazinesView();
  else if (name === 'store') v = storeMagazineView(arg);
  else if (name === 'offer') v = detailView(arg);
  else if (name === 'nearby') v = nearbyView();
  else if (name === 'codes') v = codesView();
  // A saved or shared link to the sign-in screen has to open the sign-in screen (owner's report, 16 Dec 2026): the
  // hash used to fall through to the offers list with no explanation.
  else if (name === 'login' || name === 'signup') { v = listView(S.groceries, srH1(t('nav_offers'))); queueMicrotask(() => openAuth(name)); }
  else if (name === 'favorites') v = favView();
  else v = listView(S.groceries, srH1(t('nav_offers')));
  main.append(v);
  if (keepScroll) window.scrollTo(0, y); else if (!keepScroll) window.scrollTo(0, 0);
}

function activeFilterCount() { const f = S.f; return [f.store, (f.stores || []).length, (f.cats || []).length, f.category, f.sub, f.minDiscount, f.maxPrice, f.onlyUnit, f.unitBasis].filter(Boolean).length; }

function renderChips() {
  const el = $('chips'); clear(el);
  if (SF_ROWS.includes(S.route.name) && S.data) sfClean();
  sfRenderPanel();
  const n = S.route.name;
  if (n === 'clothes') {
    // الملابس: the row is the type filter, because the section itself is the category
    const counts = new Map();
    for (const o of S.clothing) { const g = genderOf(o); if (g) counts.set(g, (counts.get(g) || 0) + 1); }
    el.append(chip(t('any_gender'), !S.f.gender, () => { S.f.gender = ''; refresh(); }));
    for (const [g] of GENDER_TAGS.filter(([lab]) => counts.has(lab))) el.append(chip(g, S.f.gender === g, () => { S.f.gender = S.f.gender === g ? '' : g; refresh(); }));
    if (S.f.garment) el.append(chip(S.f.garment + ' ✕', true, () => { S.f.garment = ''; refresh(); }));
    requestAnimationFrame(() => { const on = el.querySelector('.chip.on'); if (on && el.scrollWidth > el.clientWidth) on.scrollIntoView({ inline: 'center', block: 'nearest' }); });
    return;
  }
  if (n === 'compare' && S.route.arg) return;
  if (!['offers', 'cosmetics', 'clothes', 'compare', 'stores'].includes(n)) return; // #/stores keeps the same row
  // Categories come from the offers themselves, biggest first, so a section shows only when it has offers.
  const list = sfScoped(listBase()); const counts = new Map();
  for (const o of list) if (o.category) counts.set(o.category, (counts.get(o.category) || 0) + 1);
  // Every section the offers carry gets a chip, biggest first; the row trims to what fits and the whole list
  // is always in the filter sheet. A section picked there still shows as the selected chip.
  const ranked = [...counts.entries()].sort((a, b) => b[1] - a[1]);
  const top = ranked.map(([c]) => c);
  if (S.f.category && !top.includes(S.f.category)) top.unshift(S.f.category);
  // the same row on قارن: a section switch there re-filters the comparison, so the state is shared with العروض
  const pickCat = (c) => { S.f.category = c; if (n === 'compare') { S.shown = PAGE; renderView(); renderChips(); } else refresh(); };
  if (SF_ROWS.includes(n)) { el.append(sfStoreChip(), sfCatChip()); } else el.append(chip(t('all_cats'), !S.f.category, () => pickCat('')));
  // الملابس is its own section, so it is one tap from العروض: the chip right after «كل الأقسام»
  if (!SF_ROWS.includes(n) && n === 'offers' && S.clothing && S.clothing.length) el.append(chip(t('nav_clothes'), false, () => go('#/clothes'), 'shirt'));
  for (const c of (SF_ROWS.includes(n) ? [] : top)) { const b = chip(categoryLabel(c, lang()), S.f.category === c, () => pickCat(S.f.category === c ? '' : c)); b.dataset.cat = '1'; el.append(b); }
  // a section chosen further along the row must stay visible after the list redraws
  requestAnimationFrame(() => { const on = el.querySelector('.chip.on'); if (on && el.scrollWidth > el.clientWidth) on.scrollIntoView({ inline: 'center', block: 'nearest' }); });
  if (innerWidth >= 760) {
    const cats = [...el.querySelectorAll('.chip[data-cat]')];
    for (let i = cats.length - 1; i >= 0 && el.scrollWidth > el.clientWidth + 1; i--) if (!cats[i].classList.contains('on')) cats[i].remove();
  }
}
const chip = (label, on, fn, ic) => h('button', { type: 'button', class: 'chip' + (on ? ' on' : ''), onclick: fn }, ic && icon(ic, 16), label);
function refresh() { S.shown = PAGE; renderChips(); renderFiltersBadge(); renderResults(); }
// a wider or narrower window fits a different number of sections on the one row
let chipsRz; addEventListener('resize', () => { clearTimeout(chipsRz); chipsRz = setTimeout(() => { if (['offers', 'cosmetics', 'clothes'].includes(S.route.name)) renderChips(); }, 150); });
function renderFiltersBadge() { const b = $('filters-btn'); const n = activeFilterCount(); const badge = b.querySelector('.bdg'); if (badge) badge.remove(); if (n) b.append(h('span', { class: 'bdg', text: fmtNum(n) })); }

// The tab icons are drawn on one 24 grid, but each glyph fills a different part of it, which made the row
// look uneven. Every glyph is scaled into the same 18px optical box, with the stroke kept at one weight.
function normalizeTabIcons(root) {
  for (const svg of root.querySelectorAll('svg')) {
    try {
      const bb = svg.getBBox();
      if (!bb.width || !bb.height) continue;
      const k = 18 / Math.max(bb.width, bb.height);
      const cx = bb.x + bb.width / 2; const cy = bb.y + bb.height / 2;
      const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
      while (svg.firstChild) g.append(svg.firstChild);
      g.setAttribute('transform', `translate(12 12) scale(${k.toFixed(3)}) translate(${(-cx).toFixed(2)} ${(-cy).toFixed(2)})`);
      svg.append(g);
      for (const p of g.children) p.setAttribute('vector-effect', 'non-scaling-stroke');
    } catch { /* older engine: keep the icon as drawn */ }
  }
}
function renderChrome() {
  updateBell();
  const secs = sections(); let cur = tabFor(S.route); if (!secs.some((x) => x.id === cur)) cur = 'offers';
  const tabs = $('tabs'); clear(tabs);
  for (const s of secs) {
    tabs.append(h('a', { href: `#/${s.id}`, class: 'tab' + (cur === s.id ? ' on' : ''), 'aria-current': cur === s.id ? 'page' : null,
      onclick: (e) => {
        if (s.id === 'cart' && !guestGate('cart')) { e.preventDefault(); return; }
        // A tap on a nav tab is a fresh visit to that screen: its search word and its filters are cleared, so the
        // visitor always has a way back to everything (owner's report, 17 Dec 2026: typing «زيت» left 240 results
        // with no way out after tapping العروض). Coming back with the back button keeps the filter.
        if (!SF_KEEP.includes(s.id)) return;
        delete sfSaved[s.id];
        try { sessionStorage.setItem('awfar-sf', JSON.stringify({ ts: Date.now(), saved: sfSaved })); } catch { /* private mode */ }
        const here = (location.hash || '#/offers') === `#/${s.id}`;
        if (!here) return;                       // a hash change runs route(), which now finds nothing saved
        e.preventDefault();
        S.f = freshFilters(s.id === 'clothes' ? 'price-asc' : 'ending');
        S.shown = PAGE; sfOpen = '';
        $('q').value = '';
        renderChrome(); renderChips(); renderFiltersBadge(); renderResults();
        window.scrollTo(0, 0);
      } },
      h('span', { class: 'tic' }, icon(s.ic, 22), s.id === 'cart' && cartLiveCount() > 0 && h('span', { class: 'pill', text: fmtNum(cartLiveCount()) })), h('span', { class: 'tl', text: t(s.label) })));
  }
  normalizeTabIcons(tabs);
  const n = S.route.name;
  const searchable = ['offers', 'cosmetics', 'clothes', 'compare', 'magazines', 'store', 'offer'].includes(n) && !(n === 'compare' && S.route.arg);
  $('search-wrap').hidden = !searchable;
  $('filters-btn').hidden = !['offers', 'cosmetics', 'clothes', 'store', 'compare'].includes(n);
  $('nearby-btn').hidden = n === 'cart';
  // «إفراغ السلة» lives in the top bar and shows on the cart page only (owner's instruction, 13 Dec 2026).
  $('cartclear-btn').hidden = n !== 'cart';
  $('q').placeholder = n === 'store' && magazineStores().some((m) => m.store === S.route.arg) ? t('search_in_store') : n === 'magazines' ? t('search_magazines') : t('search'); $('q').setAttribute('aria-label', $('q').placeholder);
  $('filters-btn').setAttribute('aria-label', t('filters')); $('filters-btn').title = t('filters');
  $('nearby-btn').setAttribute('aria-label', t('nearby')); $('nearby-btn').title = t('nearby');
  $('menu-btn').setAttribute('aria-label', t('a_menu')); $('menu-btn').title = t('a_menu');
  $('brand-name').textContent = t('appName');
  const bar = $('status'); clear(bar);
  if (S.data) {
    // The warning is for a copy that is genuinely old. A fresh fallback (the copy that ships with this build) is
    // current data, and a warning banner over it only tells the user the site is broken.
    const ageH = S.data.fetchedAt ? (Date.now() - S.data.fetchedAt) / 36e5 : Infinity;
    if (S.data.source !== 'network' && ageH > 12) {
      if (S.data.source === 'cache') bar.append(h('div', { class: 'banner warn', text: t('from_cache') }));
      if (S.data.source === 'bundled') bar.append(h('div', { class: 'banner warn', text: `${t('from_cache')} (${t('stale_data')})` }));
    }
    if (S.data.fetchedAt && (S.data.source !== 'network')) bar.append(h('div', { class: 'dim small', text: `${t('last_update')}: ${new Date(S.data.fetchedAt).toLocaleString(lang() === 'ar' ? 'ar-EG-u-nu-latn' : 'en-GB')}` }));
  }
  if (S.syncMsg || S.auth.status === 'down') bar.append(h('div', { class: 'banner warn', text: t('auth_down') }));
  renderFiltersBadge();
}

function setupTopIcons() {
  try { new ResizeObserver(() => document.documentElement.style.setProperty('--top-h', $('top').offsetHeight + 'px')).observe($('top')); } catch { /* old browsers */ }
  $('search-ico').append(icon('search', 18)); $('filters-btn').append(icon('filter', 22)); $('nearby-btn').append(icon('pin', 22)); $('notif-btn').append(icon('bell', 22)); $('menu-btn').append(icon('menu', 22));
  // an icon-only button has no text: give each one the same name a screen reader reads out
  const nameBtn = (id, key) => { const b = $(id); if (!b) return; b.setAttribute('aria-label', t(key)); b.title = t(key); };
  window.awfarOpenNotify = openNotify;
  $('cartclear-btn').append(icon('trash', 22));
  $('cartclear-btn').addEventListener('click', openClearCartConfirm);
  nameBtn('nearby-btn', 'nearby'); nameBtn('notif-btn', 'notif_title'); nameBtn('filters-btn', 'filters_title'); nameBtn('menu-btn', 'menu'); nameBtn('cartclear-btn', 'cart_clear'); }

// ---------- filter sheet ----------
function openFilters() {
  const dlg = $('fsheet'); clear(dlg);
  const n = S.route.name; const list = n === 'store' ? currentList : listBase(); const f = S.f;
  // one row = label at the inline start, value at the inline end (native controls, restyled in CSS)
  const sel = (label, opts, val, on) => h('label', { class: 'frow' }, h('span', { class: 'fl', text: label }),
    h('span', { class: 'fsel' }, h('select', { onchange: (e) => { on(e.target.value); S.shown = PAGE; rerender(); } }, opts.map(([v, l, ph]) => h('option', { value: v, selected: String(v) === String(val), disabled: ph === 'ph', hidden: ph === 'ph' }, l))), icon('chevD', 18)));
  const section = (title, rows, extra) => { const r = rows.filter(Boolean); return r.length ? h('section', { class: 'fsec' }, h('h4', { class: 'fsec-t', text: title }), h('div', { class: 'fcard' }, r), extra || null) : null; };
  const stores = uniqueSorted(list.map((o) => o.store));
  const bases = unitBases(list);
  const body = h('div', { class: 'fbody' });
  const rerender = () => { renderChips(); renderFiltersBadge(); renderResults(); build(); };
  const build = () => {
    clear(body);
    const sorts = [['discount', t('sort_discount')], ['price-asc', t('sort_price_asc')], ['price-desc', t('sort_price_desc')], ['name', t('sort_name')]];
    // The default order has no row in the list, so it shows as a placeholder the list never offers and the
    // customer cannot pick: the control tells the truth without adding a sixth choice.
    if (f.sort === 'ending') sorts.unshift(['ending', t('sort_ending'), 'ph']);
    if (f.unitBasis) sorts.splice(3, 0, ['unit-asc', t('sort_unit')]); // unit-price sort only inside ONE unit
    let second;
    if (n === 'cosmetics') {
      const subs = [...new Set(list.map((o) => o.cosmSub).filter(Boolean))];
      second = sel(t('sub_filter'), [['', t('all_subs')], ...subs.map((s) => [s, COSM_SUB[s][lang()]])], f.sub, (v) => (f.sub = v));
    } else {
      const cats = uniqueSorted(sfScoped(list).map((o) => o.category));
      second = SF_ROWS.includes(n) ? sel(t('lbl_cat'), [['', t('all_cats')], ...((f.cats || []).length > 1 ? [['__m', t('sf_cats_n', { n: fmtNum(f.cats.length) })]] : []), ...cats.map((c) => [c, categoryLabel(c, lang())])], (f.cats || []).length > 1 ? '__m' : ((f.cats || [])[0] || ''), (v) => { if (v === '__m') return; f.cats = v ? [v] : []; f.category = ''; }) : sel(t('lbl_cat'), [['', t('all_cats')], ...cats.map((c) => [c, categoryLabel(c, lang())])], f.category, (v) => (f.category = v));
    }
    if (n === 'clothes') {
      const genders = GENDER_TAGS.map(([lab]) => lab).filter((lab) => list.some((o) => genderOf(o) === lab));
      const gcount = new Map();
      for (const o of list) { const g = garmentOf(o); if (g) gcount.set(g, (gcount.get(g) || 0) + 1); }
      const garments = [...gcount.entries()].sort((a, b) => b[1] - a[1]).map(([g]) => g);
      body.append(
        section(t('fs_gender'), [sel(t('fs_gender'), [['', t('any_gender')], ...genders.map((g) => [g, g])], f.gender, (v) => (f.gender = v))]),
        garments.length ? section(t('fs_garment'), [sel(t('fs_garment'), [['', t('any_garment')], ...garments.map((g) => [g, g])], f.garment, (v) => (f.garment = v))]) : null,
        section(t('fs_price'), [sel(t('fs_price'), [['', t('any_price')], ...PRICE_BANDS.map(([k, lo, hi]) => [k, hi === Infinity ? t('band_over', { n: fmtNum(lo) }) : (lo === 0 ? t('band_under', { n: fmtNum(hi) }) : t('band_between', { a: fmtNum(lo), b: fmtNum(hi) }))])], f.priceBand, (v) => (f.priceBand = v))]));
    }
    body.append(
      section(t('fs_filter'), [
        sel(t('lbl_store'), [['', t('all_stores')], ...((f.stores || []).length > 1 ? [['__m', t('sf_stores_n', { n: fmtNum(f.stores.length) })]] : []), ...stores.map((s) => [s, sname(s)])], (f.stores || []).length > 1 ? '__m' : ((f.stores || [])[0] || f.store), (v) => { if (v === '__m') return; f.store = ''; f.stores = v ? [v] : []; sfFixCat(); }),
        second,
        sel(t('lbl_disc'), [[0, t('disc_any')], ...[10, 20, 30, 50].map((x) => [x, t('disc_n', { n: fmtPct(x) })])], f.minDiscount, (v) => (f.minDiscount = Number(v))),
        n === 'clothes' ? null : h('label', { class: 'frow' }, h('span', { class: 'fl', text: t('max_price') }),
          h('span', { class: 'fnum' }, h('input', { type: 'number', min: '0', inputmode: 'decimal', value: f.maxPrice || '', oninput: (e) => { f.maxPrice = Number(e.target.value) || 0; S.shown = PAGE; renderResults(); renderFiltersBadge(); } }), h('span', { class: 'dim', text: t('currency') }))),
      ]),
      section(t('fs_unit'), [
        h('label', { class: 'frow' }, h('span', { class: 'fl', text: t('only_unit') }), h('input', { type: 'checkbox', class: 'fswitch', checked: f.onlyUnit, onchange: (e) => { f.onlyUnit = e.target.checked; S.shown = PAGE; rerender(); } })),
        bases.length ? sel(t('unit_filter'), [['', t('any_unit')], ...bases.map((b) => [b, unitLabel(b, lang())])], f.unitBasis, (v) => { f.unitBasis = v; if (!v && f.sort === 'unit-asc') f.sort = 'ending'; }) : null,
      ], bases.length && !f.unitBasis ? h('p', { class: 'dim small fhint', text: t('unit_sort_hint') }) : null),
      section(t('fs_sort'), [sel(t('sort'), sorts, f.sort, (v) => (f.sort = v))]));
  };
  build();
  dlg.append(h('div', { class: 'sh-head' }, h('strong', { text: t('filters_title') }), iconBtn('close', t('a_close'), () => dlg.close())), body,
    h('div', { class: 'sh-foot' }, h('button', { class: 'btn ghost', type: 'button', onclick: () => { S.f = freshFilters(n === 'clothes' ? 'price-asc' : 'ending'); $('q').value = ''; S.shown = PAGE; renderChips(); renderFiltersBadge(); renderResults(); f.sort = S.f.sort; Object.assign(f, S.f); S.f = f; build(); } }, t('clear_filters')),
      h('button', { class: 'btn primary', type: 'button', onclick: () => dlg.close() }, t('apply'))));
  // bottom sheet: the page behind stays still while it is open
  document.documentElement.classList.add('noscroll'); dlg.addEventListener('close', () => document.documentElement.classList.remove('noscroll'), { once: true });
  dlg.showModal();
  anchorSheet(dlg, $('filters-btn'));
}

/** The bell in the header: how many notifications this device has not read yet. */
async function updateBell() {
  const btn = $('notif-btn');
  if (!btn) return;
  const n = await notifUnread();
  let dot = btn.querySelector('.ndot');
  if (n > 0) {
    if (!dot) { dot = h('span', { class: 'ndot' }); btn.append(dot); }
    dot.textContent = n > 9 ? '+9' : fmtNum(n);
    btn.classList.add('has-unread');
  } else {
    if (dot) dot.remove();
    btn.classList.remove('has-unread');
  }
  notifSetBadge(n);
}

/** The list: only what the service worker actually received, newest first. Opening it counts as reading. */
async function openNotifs() {
  const dlg = $('notifs');
  if (!dlg) return;
  const when = (ts) => {
    const d = new Date(ts); const today = new Date();
    const sameDay = d.toDateString() === today.toDateString();
    return sameDay ? d.toLocaleTimeString(getLang() === 'ar' ? 'ar-EG' : 'en-GB', { hour: '2-digit', minute: '2-digit' })
      : d.toLocaleDateString(getLang() === 'ar' ? 'ar-EG' : 'en-GB', { day: 'numeric', month: 'short' });
  };
  // Paint the panel from a snapshot of rows. A row that was already read when the panel opened is one the
  // reader has seen before, so «مسح المقروءة» deletes exactly those and keeps the new ones.
  const paint = (rows, st) => {
    clear(dlg);
    const seenIds = rows.filter((r) => r.read).map((r) => r.id);
    const head = h('div', { class: 'nhead' },
      h('h3', { text: t('notif_title') }),
      h('div', { class: 'nacts' },
        rows.length ? h('button', { class: 'btn ghost sm', type: 'button', onclick: async () => { await notifClearAll(); dlg.close(); updateBell(); } }, t('notif_clear')) : null,
        seenIds.length ? h('button', { class: 'btn ghost sm', type: 'button', onclick: async () => {
          await notifClearIds(seenIds);
          paint(await notifAll(), null);
          await notifMarkAll();
          updateBell();
        } }, t('notif_clear_read')) : null,
        h('button', { class: 'btn ghost sm nclose', type: 'button', onclick: () => dlg.close() }, '\u2715')));
    // Nothing here yet and notifications are off: offer the one tap that turns them on for every store.
    // A subscriber never has to open the settings sheet, and "all stores" is what they get by default.
    const cta = rows.length ? null
      : st === 'off'
        ? h('button', { class: 'btn primary wide', type: 'button', onclick: async () => {
          // A blocked or dismissed permission prompt used to close the sheet with no word at all, so the button
          // looked dead (owner's report, 15 Dec 2026). Now it always says what happened.
          try { await pushEnable(null); dlg.close(); updateBell(); toast(t('notif_on')); }
          catch (e) {
            if (e && e.code === 'denied') cta.replaceWith(h('p', { class: 'msg bad', role: 'alert', text: t('notif_denied') }));
            else toast(t('err_generic'), 'bad');
          }
        } }, t('notif_enable'))
        : st === 'needs-install'
          ? h('button', { class: 'btn wide', type: 'button', onclick: () => { dlg.close(); openGuide(); } }, t('notif_open_guide'))
          : null;
    const body = rows.length
      ? rows.map((r) => h('button', { class: 'nrow' + (r.read ? '' : ' unread'), type: 'button', onclick: () => {
          dlg.close();
          const m = /#(\/.*)$/.exec(r.url || '');
          const hh = m ? safeHash('#' + m[1]) : null;
          go(hh || '#/offers');
        } },
          h('span', { class: 'nic' }, icon('bell', 18)),
          h('span', { class: 'ntxt' },
            h('strong', { text: r.title || t('notif_title') }),
            r.body ? h('span', { class: 'dim', text: r.body }) : null,
            h('span', { class: 'ntime', text: when(r.ts) }))))
      : h('div', {}, h('p', { class: 'empty', text: t('notif_empty') }), cta);
    dlg.append(h('div', { class: 'nwrap' }, head, ...(Array.isArray(body) ? body : [body])));
  };
  const rows = await notifAll();
  const st = rows.length ? null : await pushState();
  paint(rows, st);
  if (!dlg.open) dlg.showModal();
  anchorSheet(dlg, $('notif-btn'));
  // focus the close button, never «مسح الكل»: a stray Enter must not wipe the list
  const x = dlg.querySelector('.nclose'); if (x) { try { x.focus(); } catch { /* ignore */ } }
  await notifMarkAll();
  updateBell();
}
/** The menu and the filters are bottom sheets on a phone and drop down from their own button on a desktop.
    The notifications list is different: it always drops down from the bell, phone included, because it is a list
    you read from the top and it must never cover the whole screen from below. */
function anchorSheet(dlg, btn) {
  dlg.style.top = ''; dlg.style.left = ''; dlg.style.right = ''; dlg.style.bottom = ''; dlg.style.margin = '';
  if (!btn) return;
  if (innerWidth < 760 && dlg.id !== 'notifs') return;
  const r = btn.getBoundingClientRect();
  dlg.style.top = Math.round(r.bottom + 8) + 'px';
  const w = dlg.offsetWidth || 340;
  let left = Math.round(r.left);
  if (left + w > innerWidth - 8) left = innerWidth - w - 8;
  dlg.style.left = Math.max(8, left) + 'px';
  dlg.style.right = 'auto';
  dlg.style.bottom = 'auto'; dlg.style.margin = '0'; // the sheet's own margin pins it to the bottom edge and would ignore top
}
for (const [sid, bid] of [['menu', 'menu-btn'], ['fsheet', 'filters-btn'], ['notifs', 'notif-btn']]) {
  const d = $(sid); if (!d) continue;
  d.addEventListener('click', (e) => { if (e.target === d) d.close(); });
  addEventListener('resize', () => { if (d.open) anchorSheet(d, $(bid)); });
}

// ---------- menu ----------
function openMenu() {
  const dlg = $('menu'); clear(dlg);
  const item = (ic, label, fn) => h('button', { class: 'mitem', type: 'button', onclick: () => { dlg.close(); fn(); } }, icon(ic, 20), h('span', { text: label }));
  const items = [];
  if (S.auth.user) items.push(h('div', { class: 'who', text: t('hello', { n: S.auth.displayName() }) }), item('user', t('account'), () => openAuth('profile')));
  items.push(
    item('globe', t('lang'), () => { setLang(getLang() === 'ar' ? 'en' : 'ar'); ls.set('awfar-lang', getLang()); applyLang(); renderChrome(); renderChips(); renderView(true); renderInstallBanner(); }),
    item('moon', t('theme'), () => { const cur = document.documentElement.getAttribute('data-theme'); const dark = cur === 'dark'; const nm = dark ? 'light' : 'dark'; ls.set('awfar-theme', nm); applyTheme(nm); }),
    // install and notifications are one item: the guide carries the notification settings inside it
    item('bell', t('guide_menu'), openGuide),
    // the only way into #/favorites: the heart with how many of the saved offers are on the site right now
    item('heart', favOffers().length ? `${t('fav_title')} (${fmtNum(favOffers().length)})` : t('fav_title'), () => go('#/favorites')));
  // the account item is always the last one in the menu, under everything else: «تسجيل الدخول» or «خروج»
  items.push(S.auth.user
    ? item('logout', t('logout'), async () => { await S.auth.signOut(); if (!S.syncMsg) { S.cart = emptyCart(); ls.set('awfar-cart', JSON.stringify(S.cart)); } renderChrome(); renderView(); })
    : item('user', t('login'), () => openAuth('login')));
  const upd = S.data && S.data.fetchedAt ? h('div', { class: 'dim small pad', text: `${t('last_update')}: ${new Date(S.data.fetchedAt).toLocaleString(lang() === 'ar' ? 'ar-EG-u-nu-latn' : 'en-GB')}${S.expired ? ' · ' + t('expired_hidden', { n: fmtNum(S.expired) }) : ''}` }) : null;
  dlg.append(...items, upd);
  dlg.showModal();
  anchorSheet(dlg, $('menu-btn'));
}

// ---------- shared dialog (#dlg) ----------
/** Opens #dlg. A dialog with a field to type in never closes on a backdrop tap (a stray tap must not throw the typing away);
 *  one without any field (the install guide, the "auth unavailable" notice) does. boot() reads dataset.backdrop. */
function showDlg(dlg) {
  dlg.dataset.backdrop = dlg.querySelector('input:not([type=checkbox]):not([type=radio]), textarea, select') ? '0' : '1';
  if (!dlg.open) dlg.showModal();
}

// ---------- notifications dialog ----------
async function openNotify() {
  const dlg = $('dlg'); clear(dlg);
  if (activeCap) { activeCap.remove(); activeCap = null; }
  dlg.className = 'dlg gdlg'; dlg.addEventListener('close', () => { dlg.className = 'dlg'; }, { once: true });
  const close = h('button', { class: 'btn ghost sm close', type: 'button', onclick: () => dlg.close() }, t('close'));
  const all = [...S.groceries, ...S.clothing]; const counts = new Map();
  for (const o of all) counts.set(o.store, (counts.get(o.store) || 0) + 1);
  const groc = new Set(S.groceries.map((o) => o.store)); const clothingOnly = new Set(S.clothing.map((o) => o.store).filter((s) => !groc.has(s)));
  const stores = [...counts.keys()].sort((a, b) => counts.get(b) - counts.get(a));
  const saved = savedStores();
  let mode = saved ? 'choose' : 'all';
  let picked = new Set(saved ? saved.filter((x) => stores.includes(x)) : stores.filter((s) => !clothingOnly.has(s)));
  const body = h('div', { class: 'guide' });
  dlg.append(h('div', { class: 'gtop' }, h('div', { class: 'ghead' }, h('span', { class: 'gplat', 'aria-hidden': 'true' }, icon('bell', 22)), h('div', { class: 'gname' }, h('h2', { text: t('notif_title') }))), close), body);
  const current = () => (mode === 'all' ? null : [...picked].slice(0, MAX_STORES));
  const msg = h('p', { class: 'msg', role: 'alert' });
  const fail = (k) => { msg.className = 'msg bad'; msg.textContent = t(k); };
  const draw = async () => {
    const st = await pushState(); clear(body);
    if (st === 'unsupported') return body.append(h('p', { text: t('notif_unsupported') }));
    if (st === 'needs-install') return body.append(h('p', { text: t('notif_needs_install') }), h('button', { class: 'btn primary', type: 'button', onclick: openGuide }, t('notif_open_guide')));
    if (st === 'denied') return body.append(h('p', { text: t('notif_denied') }));
    const on = st === 'on';
    const resave = async () => { if (!on) return; if (mode === 'choose' && !picked.size) { fail('notif_pick_one'); return; } msg.textContent = ''; msg.className = 'msg'; try { await pushResave(current()); } catch { fail('err_generic'); } };
    const radio = (val, label) => h('label', { class: 'frow nrow' }, h('span', { class: 'fl', text: label }), h('input', { type: 'radio', name: 'nmode', value: val, checked: mode === val, onchange: () => { mode = val; drawStores(); resave(); } }));
    const list = h('div', { class: 'nlist' });
    const drawStores = () => {
      clear(list); if (mode !== 'choose') return;
      for (const s of stores) list.append(h('label', { class: 'frow nrow' }, h('span', { class: 'fl', text: sname(s) }), h('input', { type: 'checkbox', checked: picked.has(s), onchange: (e) => { if (e.target.checked) { if (picked.size >= MAX_STORES) { e.target.checked = false; fail('notif_max'); return; } picked.add(s); } else picked.delete(s); resave(); updateBtn(); } })));
      if (stores.some((s) => clothingOnly.has(s))) list.append(h('p', { class: 'dim small', text: t('notif_clothes_hint') }));
    };
    const btn = on
      ? h('button', { class: 'btn', type: 'button', onclick: async () => { try { await pushDisable(); } catch { /* the browser side is already off */ } draw(); } }, t('notif_disable'))
      : h('button', { class: 'btn primary', type: 'button', onclick: async () => {
        if (mode === 'choose' && !picked.size) { fail('notif_pick_one'); return; }
        try { await pushEnable(current()); draw(); toast(t('notif_on')); } catch (e) { if (e && e.code === 'denied') { draw(); fail('notif_denied'); } else fail('err_generic'); }
      } }, t('notif_enable'));
    const updateBtn = () => { if (!on) btn.disabled = mode === 'choose' && !picked.size; };
    body.append(...(on ? [h('p', { class: 'nstatus good', text: t('notif_on') })] : []), h('p', { class: 'dim', text: t('notif_line') }),
      h('section', { class: 'fsec' }, h('h3', { class: 'fsec-t', text: t('notif_stores') }), h('div', { class: 'fcard' }, radio('all', t('notif_all')), radio('choose', t('notif_choose'))), list), btn, msg);
    drawStores(); updateBtn();
  };
  await draw();
  showDlg(dlg);
}

// ---------- install: one thin strip, one bottom-sheet guide ----------
// The strip is the only prompt a phone visitor sees: one line above the content, once per session, dismissed by
// × for that session. The guide opens as a bottom sheet in the stepper layout, at most once per session on its
// own: if the strip was dismissed the sheet never opens by itself, and a sheet that was closed stays closed.
// An installed app (standalone) and a desktop browser see neither.
const IB_KEY = 'awfar-install-banner';
const IB_CARD_KEY = 'awfar-ib-card-done';
const IB_CARD_SESSION = 'awfar-install-card';
const IB_AUTO_MS = 1500;
let ibAutoTimer = null;
function isStandaloneApp() {
  return (window.matchMedia && matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;
}
function isMobileBrowser() {
  const ua = navigator.userAgent || '';
  return /Android|iPhone|iPad|iPod|Mobile|Opera Mini/i.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
}
function ibSeen(key) {
  try { return sessionStorage.getItem(key) === '1'; } catch { return false; }
}
function ibMark(key) {
  try { sessionStorage.setItem(key, '1'); } catch { /* private mode */ }
}
/** The install card is fixed over the page: while it is up, the page keeps room for it so it never sits on a
 *  card or a price (owner's report, 17 Dec 2026). */
function ibSpace(on) {
  document.body.classList.toggle('ib-space', !!on);
  if (!on) document.documentElement.style.removeProperty('--ib-h');
}
function ibDismissCard() {
  ibMark(IB_CARD_SESSION);            // away for this session
  ls.set(IB_CARD_KEY, '1');           // and from the next session the strip takes over
  const el = $('ibanner'); if (el) el.remove();
  ibSpace(false);
}
function ibDismissStrip() {
  ibMark(IB_KEY);
  const el = $('ibanner'); if (el) el.remove();
  if (ibAutoTimer) { clearTimeout(ibAutoTimer); ibAutoTimer = null; }
  ibSpace(false);
}
function renderInstallBanner() {
  const old = $('ibanner'); if (old) old.remove();
  ibSpace(false);
  if (ibAutoTimer) { clearTimeout(ibAutoTimer); ibAutoTimer = null; }
  if (!isMobileBrowser() || isStandaloneApp()) return;
  // The card is the first thing a phone visitor gets, once. Turning it down is remembered across sessions
  // (localStorage), and from the next session the thin strip is the prompt instead: the two never share a screen.
  const cardDone = ls.get(IB_CARD_KEY) === '1';
  if (!cardDone) {
    if (ibSeen(IB_CARD_SESSION)) return;
    const bar = h('div', { id: 'ibanner', class: 'ibanner ib-card', role: 'region', 'aria-label': t('install_banner_title') },
      h('div', { class: 'ib-card-top' }, h('img', { class: 'ib-app', src: 'icons/icon-192.png', alt: '', width: '44', height: '44' }),
        h('div', { class: 'ib-txt' }, h('strong', { class: 'ib-title', text: t('install_banner_title') }), h('span', { class: 'ib-line', text: t('install_banner_body') }), h('span', { class: 'ib-line-short', text: t('install_banner_body_short') })),
        h('button', { class: 'ib-x', type: 'button', 'aria-label': t('close'), onclick: () => ibDismissCard() }, icon('close', 16))),
      h('button', { class: 'ib-primary wide', type: 'button', onclick: () => openGuide() }, t('install_banner_btn')));
    document.body.append(bar);
    // keep room for the card: its own height plus the gap above the tab bar
    requestAnimationFrame(() => {
      const hgt = bar.offsetHeight;
      if (!hgt) return;                       // hidden by the wide-screen rule: nothing to reserve
      document.documentElement.style.setProperty('--ib-h', (hgt + 16) + 'px');
      document.body.classList.add('ib-space');
    });
    return;
  }
  // the strip belongs to the next session, never to the one where the card was turned down
  if (ibSeen(IB_KEY) || ibSeen(IB_CARD_SESSION)) return;
  const bar = h('div', { id: 'ibanner', class: 'ibanner ib-strip', role: 'region', 'aria-label': t('install_banner_title') },
    h('button', { class: 'ib-strip-main', type: 'button', onclick: () => openGuide() },
      h('span', { class: 'ib-ic', 'aria-hidden': 'true' }, icon('download', 18)),
      h('span', { class: 'ib-one', text: t('install_banner_strip') })),
    h('button', { class: 'ib-link', type: 'button', onclick: () => openGuide() }, t('install_short')),
    h('button', { class: 'ib-x', type: 'button', 'aria-label': t('close'), onclick: () => ibDismissStrip() }, icon('close', 16)));
  const main = $('main');
  if (main && main.parentNode) main.parentNode.insertBefore(bar, main); else document.body.append(bar);
}

// ---------- install guide: the bottom sheet, stepper layout ----------
const GUIDE_STEPS = {
  ios: [['compass', 'g_ios1'], ['share', 'g_ios2'], ['plus', 'g_ios3'], ['phone', 'g_ios4'], ['bell', 'g_ios5']],
  android: [['dots', 'g_and1'], ['download', 'g_and2'], ['check', 'g_and3'], ['bell', 'g_and4']],
};
function guidePlatform() {
  const ua = navigator.userAgent || '';
  const ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
  return ios ? 'ios' : /Android/.test(ua) ? 'android' : 'ios';
}
function openGuide() {
  const dlg = $('dlg'); clear(dlg);
  if (activeCap) { activeCap.remove(); activeCap = null; }
  const plat = guidePlatform();
  const installed = isStandaloneApp();
  let shown = plat;
  const close = h('button', { class: 'btn ghost sm close', type: 'button', onclick: () => dlg.close() }, t('close'));
  const nativeNote = S.installEvt && h('div', { class: 'gnote' }, h('span', { class: 'gnic', 'aria-hidden': 'true' }, icon('download', 20)),
    h('div', { class: 'gnbody' }, h('p', { text: t('guide_install_now') }),
      h('button', { class: 'btn primary sm', type: 'button', onclick: () => { const ev = S.installEvt; S.installEvt = null; if (ev) ev.prompt(); } }, icon('download', 16), h('span', { text: t('install') }))));
  const pushNote = h('div', { class: 'gnote' }, h('span', { class: 'gnic', 'aria-hidden': 'true' }, icon('bell', 20)),
    h('div', { class: 'gnbody' }, h('p', { text: t('guide_push_note') }), h('button', { class: 'btn ghost sm', type: 'button', onclick: openNotify }, t('notif_settings'))));
  const list = h('ol', { class: 'stp-list', role: 'list' });
  const seg = h('div', { class: 'stp-seg', role: 'tablist' });
  const draw = () => {
    clear(list); clear(seg);
    for (const key of ['ios', 'android']) {
      seg.append(h('button', { class: 'stp-seg-btn' + (shown === key ? ' on' : ''), type: 'button', role: 'tab', 'aria-selected': String(shown === key), onclick: () => { shown = key; draw(); } }, t(key === 'ios' ? 'guide_ios' : 'guide_android')));
    }
    GUIDE_STEPS[shown].forEach(([ic, key], i) => list.append(h('li', { class: 'stp-row' },
      h('span', { class: 'stp-dot' }, icon(ic, 26), h('span', { class: 'stp-n', text: fmtNum(i + 1) })),
      h('span', { class: 'stp-text', text: t(key) }))));
  };
  draw();
  dlg.className = 'dlg gdlg stp-dlg ib-sheetdlg';
  dlg.addEventListener('close', () => { dlg.className = 'dlg'; }, { once: true });
  dlg.append(
    h('div', { class: 'gtop' }, h('span', { class: 'ib-grip', 'aria-hidden': 'true' }),
      h('div', { class: 'ghead' }, h('img', { class: 'gicon', src: 'icons/icon-192.png', alt: '', width: '56', height: '56' }),
        h('div', { class: 'gname' }, h('h2', { text: t(plat === 'ios' ? 'guide_title_ios' : 'guide_title_android') }), h('p', { class: 'dim', text: t('guide_intro') }))), close),
    h('div', { class: 'guide stp-body' },
      installed && h('div', { class: 'gbanner' }, h('span', { class: 'gok', 'aria-hidden': 'true' }, icon('check', 16)), h('span', { text: t('guide_installed') })),
      nativeNote, seg, list, pushNote,
      h('div', { class: 'sh-foot' }, h('button', { class: 'btn primary', type: 'button', onclick: () => dlg.close() }, t('done')))));
  showDlg(dlg);
}

// ---------- auth dialog ----------
let activeCap = null;
function openAuth(mode) {
  if (!S.auth.loading) { S.auth.init().finally(() => openAuth(mode)); return; }
  const dlg = $('dlg'); clear(dlg);
  if (activeCap) { activeCap.remove(); activeCap = null; }
  const msg = h('p', { class: 'msg', role: 'alert' });
  const field = (id, label, type, extra) => h('label', { class: 'fld' }, h('span', { text: label }), h('input', { id, type, required: !(extra && extra.optional), autocomplete: (extra && extra.ac) || 'off', inputmode: extra && extra.im, value: (extra && extra.value) || null }));
  const close = h('button', { class: 'btn ghost sm close', type: 'button', onclick: () => dlg.close() }, t('close'));
  const bad = (k) => { msg.className = 'msg bad'; msg.textContent = t(k); };
  const err = (e) => bad(e && e.code === 'exists' ? 'err_exists' : e && e.code === 'login' ? 'err_login' : e && e.code === 'down' ? 'auth_down' : e && e.code === 'disabled' ? 'auth_disabled' : e && e.code === 'phone' ? 'err_phone' : e && e.code === 'captcha' ? 'err_captcha' : e && e.code === 'rate' ? 'err_rate_limit' : 'err_generic');
  const ok = (m) => { msg.className = 'msg good'; msg.textContent = t(m); };
  const val = (id) => dlg.querySelector('#' + id).value;
  let form; let cap = null;
  /** Adds the Turnstile widget to a form (only if a site key exists) and keeps its submit button disabled until solved. */
  const withCaptcha = (formEl) => {
    if (!captchaEnabled()) return formEl;
    const submit = formEl.querySelector('button[type=submit]'); const box = h('div', { class: 'captcha' });
    const hint = h('p', { class: 'dim small', text: t('captcha_needed') });
    const note = h('p', { class: 'dim small', text: t('captcha_skipped'), hidden: true });
    submit.disabled = true; submit.before(box, hint, note);
    // The widget lives on challenges.cloudflare.com: an ad-blocker, a school network or a bad line can stop it.
    // A form that cannot load it must still open (owner's report, 15 Dec 2026: a real customer on a weak line was
    // locked out). But the widget is never torn down while the form is open: a token that arrives after the wait
    // still counts. Removing it early turned every late token into a dead end that only showed the captcha error
    // (live test, 15 Dec 2026: the reset form opened without a token and the submit could only fail).
    let tries = 0; let solved = false; let opened = false;
    const open = () => {
      if (opened || solved) return;
      // The widget is on the page and waiting: the check IS required, so nothing may say otherwise and the button
      // stays disabled until the token arrives (owner's report, 16 Dec 2026: the dialog showed the Turnstile box
      // and «مش محتاج تحقق أمني» at the same time). This fallback exists only for a widget that never rendered.
      if (box.childElementCount) return;
      opened = true;
      hint.hidden = true; note.hidden = false; submit.disabled = false;
    };
    const mount = () => {
      tries += 1;
      cap = mountCaptcha(box, {
        onChange: (tk) => {
          solved = !!tk; submit.disabled = !tk && !opened;
          hint.hidden = !!tk; note.hidden = !!tk || !opened; box.hidden = !!tk;
        },
        onFail: () => { if (!opened && tries < 2) mount(); else open(); },
      });
      activeCap = cap;
    };
    mount();
    // Turnstile draws its iframe inside a closed shadow root, so box.querySelector('iframe') is always null even
    // when the widget is working; only a missing token after the wait counts as a failure. 20s is the window a
    // slow phone needs to finish the invisible check.
    setTimeout(() => { if (!solved) open(); }, 20000);
    return formEl;
  };
  const tk = () => (cap ? cap.token() : undefined);
  const afterTry = () => { if (cap) cap.reset(); }; // a CAPTCHA token works once, so every attempt needs a fresh one
  if (S.auth.status === 'disabled' || S.auth.status === 'down') form = h('div', {}, h('p', { text: t(S.auth.status === 'disabled' ? 'auth_disabled' : 'auth_down') }));
  else if (mode === 'recovery') {
    form = h('form', { onsubmit: async (e) => { e.preventDefault(); if (!validatePassword(val('np'))) return bad('err_password'); try { await S.auth.setNewPassword(val('np')); dlg.close(); clear(dlg); cleanRecoveryUrl(); toast(t('password_updated')); } catch (x) { err(x); } } },
      h('h2', { text: t('new_password') }), field('np', t('new_password'), 'password', { ac: 'new-password' }), h('button', { class: 'btn primary', type: 'submit' }, t('save_password')));
  } else if (mode === 'profile') {
    form = h('form', { onsubmit: async (e) => { e.preventDefault(); if (!val('nm').trim()) return bad('err_name'); if (normalizePhone(val('ph')) === false) return bad('err_phone'); try { await S.auth.updateProfile({ name: val('nm'), phone: val('ph') }); ok('phone_saved'); renderChrome(); } catch (x) { err(x); } } },
      h('h2', { text: t('account') }), h('p', { class: 'dim', text: S.auth.user ? S.auth.user.email : '' }),
      field('nm', t('name'), 'text', { ac: 'name', value: S.auth.displayName() }), field('ph', t('phone_opt'), 'tel', { optional: true, ac: 'tel', im: 'tel' }), h('button', { class: 'btn primary', type: 'submit' }, t('profile_save')));
    S.auth.getProfile().then((p) => { const i = dlg.querySelector('#ph'); const n = dlg.querySelector('#nm'); if (p && i && !i.value && p.phone) i.value = p.phone; if (p && n && p.display_name) n.value = p.display_name; }).catch(() => {});
  } else if (mode === 'forgot') {
    form = h('form', { onsubmit: async (e) => { e.preventDefault(); if (!validateEmail(val('em'))) return bad('err_email'); try { await S.auth.sendReset(val('em'), tk()); ok('reset_sent'); afterTry(); } catch (x) { err(x); afterTry(); } } },
      h('h2', { text: t('forgot') }), field('em', t('email'), 'email', { ac: 'email' }), h('button', { class: 'btn primary', type: 'submit' }, t('send_reset')), h('button', { class: 'link', type: 'button', onclick: () => openAuth('login') }, t('have_account')));
  } else if (mode === 'signup') {
    form = h('form', { onsubmit: async (e) => {
      e.preventDefault();
      const name = val('nm').trim(); const phone = normalizePhone(val('ph'));
      if (!name) return bad('err_name'); if (!validateEmail(val('em'))) return bad('err_email'); if (!validatePassword(val('pw'))) return bad('err_password'); if (phone === false) return bad('err_phone');
      try { const r = await S.auth.signUp({ name, email: val('em'), password: val('pw'), phone: val('ph'), captchaToken: tk() }); if (r.needsConfirm) { ok('check_email'); afterTry(); } else { dlg.close(); toast(t('account_created')); } } catch (x) { err(x); afterTry(); }
    } }, h('h2', { text: t('signup') }), field('nm', t('name'), 'text', { ac: 'name' }), field('em', t('email'), 'email', { ac: 'email' }),
      field('pw', t('password'), 'password', { ac: 'new-password' }), field('ph', t('phone_opt'), 'tel', { optional: true, ac: 'tel', im: 'tel' }),
      h('button', { class: 'btn primary', type: 'submit' }, t('signup')), h('button', { class: 'link', type: 'button', onclick: () => openAuth('login') }, t('have_account')));
  } else {
    form = h('form', { onsubmit: async (e) => {
      e.preventDefault(); if (!validateEmail(val('em'))) return bad('err_email');
      try { await S.auth.signIn({ email: val('em'), password: val('pw'), captchaToken: tk() }); dlg.close(); toast(t('logged_in')); }
      // a wrong password used to stay typed in the box after the error (owner's report, 15 Dec 2026): clear it,
      // keep the email so one retry costs a single field
      catch (x) { const p = dlg.querySelector('#pw'); if (p) p.value = ''; err(x); afterTry(); if (p) setTimeout(() => { try { p.focus(); } catch { /* ignore */ } }, 50); }
    } },
      h('h2', { text: t('login') }), field('em', t('email'), 'email', { ac: 'email' }), field('pw', t('password'), 'password', { ac: 'current-password' }), h('button', { class: 'btn primary', type: 'submit' }, t('login')),
      h('div', { class: 'links' }, h('button', { class: 'link', type: 'button', onclick: () => openAuth('forgot') }, t('forgot')), h('button', { class: 'link', type: 'button', onclick: () => openAuth('signup') }, t('no_account'))));
  }
  // A typed domain that can never receive mail is the one address mistake the app can see («gmail.con»), and a reset
  // mail to it vanishes without a word: say it under the field, as a hint, never a block (owner's request, 15 Dec 2026).
  const TYPO_DOMAIN = { 'gmail.con': 'gmail.com', 'gmail.cmo': 'gmail.com', 'gmail.comm': 'gmail.com', 'gmail.co': 'gmail.com', 'gmail.cim': 'gmail.com', 'hotmail.con': 'hotmail.com', 'hotmail.co': 'hotmail.com', 'yahoo.con': 'yahoo.com', 'outlook.con': 'outlook.com', 'icloud.con': 'icloud.com', 'live.con': 'live.com' };
  const mailHint = (input) => {
    if (!input) return;
    const tip = h('p', { class: 'dim small', hidden: true });
    const wrap = input.closest('label');
    if (wrap) wrap.after(tip); else input.after(tip);
    const check = () => {
      const v = String(input.value || '').trim().toLowerCase();
      const at = v.lastIndexOf('@');
      const dom = at > 0 ? v.slice(at + 1) : '';
      const fix = TYPO_DOMAIN[dom] || '';
      tip.textContent = fix ? t('email_typo', { d: fix }) : '';
      tip.hidden = !fix;
    };
    input.addEventListener('input', check);
    input.addEventListener('blur', check);
    check();
  };
  if (['forgot', 'signup'].includes(mode) && form.tagName === 'FORM') mailHint(form.querySelector('#em'));
  if (cap === null && ['login', 'signup', 'forgot'].includes(mode) && form.tagName === 'FORM') withCaptcha(form);
  dlg.append(close, form, msg);
  showDlg(dlg);
  dlg.addEventListener('close', () => { if (activeCap) { activeCap.remove(); activeCap = null; } }, { once: true });
}

// ---------- boot ----------
/** Removes the recovery token (and any auth params) from the address bar after the password was saved. */
function cleanRecoveryUrl() {
  try { history.replaceState(null, '', location.pathname + '#/offers'); } catch { /* ignore */ }
  route();
}
function parseRoute() {
  // A visitor who lands on a page the build wrote (/stores/<slug>/, /offer/<id>/, /magazines/, /plus/) arrives with
  // no hash in the address bar, and the app used to draw the generic offers list over the page the server sent
  // (owner's report, 17 Dec 2026): a store link opened the site home, an offer link opened the site home, and the
  // visitor never saw the store or the product the link named. The path names the screen for that first load only;
  // every in-app link sets a hash, so navigation inside the app is untouched.
  if (!location.hash) {
    const p = location.pathname.replace(/\/+$/, '');
    const sm = /^\/stores\/([a-z0-9-]+)$/.exec(p);
    if (sm) return { name: 'store', arg: storeBySlug(sm[1]) || sm[1] };
    const om = /^\/offer\/([^/]+)$/.exec(p);
    if (om) { let id = om[1]; try { id = decodeURIComponent(id); } catch { /* keep the raw id */ } return { name: 'offer', arg: id }; }
    // /stores/ is the one page the app has no screen for: its own store list is the build's page. Flag it so
    // renderView() leaves the server's list in place (owner's decision, 17 Dec 2026).
    if (p === '/stores') return { name: 'offers', arg: '', ssrStores: true };
    if (p === '/magazines') return { name: 'magazines', arg: '' };
    if (p === '/plus') return { name: 'codes', arg: '' };
  }
  const m = /^#\/([a-z]+)(?:\/(.+))?$/.exec(location.hash) || [];
  const name = ['offers', 'cosmetics', 'magazines', 'store', 'compare', 'cmpd', 'clothes', 'cart', 'offer', 'nearby', 'codes', 'admin', 'login', 'signup', 'favorites', 'stores'].includes(m[1]) ? m[1] : 'offers';
  let arg = ''; try { arg = m[2] ? decodeURIComponent(m[2]) : ''; } catch { arg = ''; }
  // A store page opens from its Latin slug too (#/store/royal-house), not only from the Arabic name the offers
  // carry; without this the page rendered empty (owner's report, 12 Dec 2026).
  if (name === 'store' && arg && !STORE_SLUGS[arg]) arg = storeBySlug(arg) || arg;
  return { name, arg };
}
function route() {
  // maintenance stops every route for visitors; the owner is let through by checkMaint()
  if (MAINT.on && !MAINT.owner) { renderMaintenance(); return; }
  // opening another screen closes any sheet still open from the previous one
  // the sign-in dialog is part of the screen it was opened from: navigating away closes it too, so #/login and
  // #/signup always open in their own mode instead of showing whatever form was left behind (16 Dec 2026)
  for (const id of ['menu', 'fsheet', 'notifs', 'dlg']) { const d = $(id); if (d && d.open) d.close(); }
  // A shared /catalog/<store>/<flyer>?page=N link IS the screen: open the edition here instead of falling through to
  // the offers list. Without this the boot opened the viewer and then a later route() closed it again, so every shared
  // magazine link landed on the general offers page with the right title and no catalogue (found live 18 Dec 2026).
  // only once the magazine index is loaded: before the first load() there is no edition to open, and the handler
  // would send the visitor to the store page instead of waiting for the second route() after the data arrives
  if (S.data && S.data.magazines && /^\/catalog\//.test(location.pathname) && openCatalogFromUrl()) return;
  const prev = S.route.name;
  S.route = parseRoute();
  if (S.route.name === 'compare' && prev !== 'compare') { S.cmpMode = 'products'; S.cmpCat = ''; }
  // a Filters button on the offers list may have prepared a store filter (nearby "see all"); keep it, otherwise reset
  sfOpen = '';
  // #/stores is a real address for the stores list: it opens the stores strip (owner's decision, 16 Dec 2026).
  // It is not a separate page: the list the visitor wants is the same offers list, filtered by store.
  if (S.route.name === 'stores') sfOpen = 'store';
  if (S.route.name === 'offers' && S.f.store && prev === 'nearby') { S.f.stores = [S.f.store]; S.f.store = ''; } else S.f = sfRestore(S.route.name === 'stores' ? 'offers' : S.route.name); // #/stores shares the offers filters
  // A search belongs to the screen it was typed on. Opening العروض or المتاجر or a store page from anywhere else
  // starts from every offer again, so the counter never stays on «زيت · 240» while the page shows the whole site
  // (defect #2 in the owner's list, 18 Dec 2026).
  if (prev !== S.route.name && ['offers', 'stores', 'store'].includes(S.route.name) && S.f.q) {
    S.f.q = ''; delete sfSaved.offers; delete sfSaved.stores;
  }
  if (!['offer', 'compare', 'store'].includes(prev) || !['offer', 'compare', 'store'].includes(S.route.name)) $('q').value = S.f.q;
  S.shown = PAGE;
  if (S.data && S.data.offers && !sections().some((s) => s.id === S.route.name) && ['cosmetics', 'clothes', 'magazines'].includes(S.route.name)) { location.replace('#/offers'); return; }
  const mainEl = $('main');
  if (mainEl && mainEl.dataset.maint === '1') mainEl.dataset.maint = '';
  renderChrome(); renderChips(); renderView(); renderTitle();
  autoRefresh();
}

/** The tab title follows the screen. A single-page app never changes it on its own, so opening BIM in a tab
 *  that held Carrefour kept the Carrefour title - and the title is what a shared link and a search result
 *  show (supervisor's report, 17 Dec 2026). Every screen names itself; the list keeps the site title. */
// The title the server sent, kept so a page the app does not re-render keeps its own title (see renderTitle).
const SSR_TITLE = document.title;
function renderTitle() {
  // the build's /stores/ page carries its own title; applyLang() may have reset it, so put it back
  if (S.route.ssrStores && !location.hash) { if (SSR_TITLE) document.title = SSR_TITLE; return; }
  const { name, arg } = S.route;
  const brand = t('appName');
  const withBrand = (s) => (s ? `${s} | ${brand}` : t('site_title'));
  let title = t('site_title');
  if (name === 'offer') { const o = S.byId.get(arg); if (o) title = `${o.name} · ${sname(o.store)} | ${brand}`; }
  else if (name === 'store') { if (arg) title = withBrand(sname(arg)); }
  else if (name === 'magazines') title = withBrand(t('nav_magazines'));
  else if (name === 'compare' || name === 'cmpd') title = withBrand(t('nav_compare'));
  else if (name === 'cart') title = withBrand(t('nav_cart'));
  else if (name === 'nearby') title = withBrand(t('nearby'));
  else if (name === 'cosmetics') title = withBrand(t('nav_cosmetics'));
  else if (name === 'clothes') title = withBrand(t('nav_clothes'));
  else if (name === 'favorites') title = withBrand(t('fav_title'));
  else if (name === 'codes') title = withBrand(t('codes_title'));
  else if (name === 'login' || name === 'signup') title = withBrand(t('login_title'));
  document.title = title;
}

/** Moving between screens refreshes the data in the background, so the «تحديث» button is gone.
 *  Quiet and throttled: only when the copy on screen is more than a minute old, never over a load in flight. */
let lastAuto = 0;
function autoRefresh() {
  const now = Date.now();
  const age = S.data && S.data.fetchedAt ? now - new Date(S.data.fetchedAt).getTime() : Infinity;
  if (S.loading || now - lastAuto < 60000 || age < 60000) return;
  lastAuto = now;
  load(false).catch(() => {});
}

/** Maintenance mode: the switch lives in the database, so every device sees the same answer within a
 *  minute. The owner (is_admin) keeps the whole site; everyone else gets the maintenance page on
 *  every route. Nothing is cached locally, so flipping it back restores the site immediately. */
const MAINT = { on: false, message: '', until: null, owner: false, checked: 0 };
function storedToken() {
  try {
    const raw = localStorage.getItem('sb-twqcpjykhdgchjgemzvq-auth-token');
    const sess = raw ? JSON.parse(raw) : null;
    return (sess && sess.access_token) || '';
  } catch { return ''; }
}
async function checkMaint(force) {
  if (!CONFIG.supabaseUrl) return;
  const now = Date.now();
  if (!force && now - MAINT.checked < 45000) return;
  MAINT.checked = now;
  const base = String(CONFIG.supabaseUrl).replace(/\/$/, '');
  try {
    const res = await fetch(base + '/rest/v1/rpc/maintenance_state', {
      method: 'POST',
      headers: { apikey: CONFIG.supabaseAnonKey, Authorization: 'Bearer ' + CONFIG.supabaseAnonKey, 'Content-Type': 'application/json' },
      body: '{}',
    });
    const st = (await res.json().catch(() => null)) || {};
    MAINT.on = !!st.on;
    MAINT.message = typeof st.message === 'string' ? st.message : '';
    MAINT.until = st.until || null;
    MAINT.owner = false;
    if (MAINT.on) {
      const tok = storedToken();
      if (tok) {
        const r = await fetch(base + '/rest/v1/rpc/is_admin', {
          method: 'POST',
          headers: { apikey: CONFIG.supabaseAnonKey, Authorization: 'Bearer ' + tok, 'Content-Type': 'application/json' },
          body: '{}',
        });
        MAINT.owner = (await r.json().catch(() => false)) === true;
      }
    }
  } catch { /* offline: keep whatever we had */ }
}
function renderMaintenance() {
  const main = $('main');
  if (!main) return;
  main.dataset.maint = '1';
  main.textContent = '';
  const until = MAINT.until ? new Date(MAINT.until) : null;
  const card = document.createElement('div');
  card.className = 'maint';
  const h1 = document.createElement('h1');
  h1.textContent = 'الموقع تحت الصيانة الآن';
  const p = document.createElement('p');
  p.textContent = MAINT.message || 'بنعمل تحديث سريع وهنرجع حالًا. شكرًا لصبرك.';
  card.append(h1, p);
  if (until && !isNaN(until)) {
    const u = document.createElement('p');
    u.className = 'maint-until';
    u.textContent = 'الرجوع المتوقع: ' + until.toLocaleString('ar-EG', { day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit' });
    card.append(u);
  }
  const b = document.createElement('button');
  b.className = 'btn primary';
  b.type = 'button';
  b.textContent = 'جرّب تاني';
  b.addEventListener('click', async () => {
    await checkMaint(true);
    if (!MAINT.on || MAINT.owner) { main.dataset.maint = ''; route(); } else renderMaintenance();
  });
  card.append(b);
  main.append(card);
}

async function boot() {
  const l = ls.get('awfar-lang'); setLang(l === 'en' ? 'en' : 'ar'); applyLang();
  applyTheme(ls.get('awfar-theme') || '');
  loadCart(); loadFavs(); setupTopIcons();
  $('menu-btn').addEventListener('click', openMenu);
  $('filters-btn').addEventListener('click', openFilters);
  $('nearby-btn').addEventListener('click', () => go('#/nearby'));
  $('notif-btn').addEventListener('click', openNotifs);
  let qt = null; let lt = null;
  // one line per finished search, never per keystroke: it waits for the typing to stop and sends the word
  // with how many offers it found, so the dashboard can show what people look for and what we are missing
  let lastLoggedQ = '';
  const searchUserId = () => {
    try {
      const ref = (String(CONFIG.supabaseUrl || '').match(/\/\/([a-z0-9]+)\./) || [])[1];
      const raw = ref ? ls.get('sb-' + ref + '-auth-token') : null;
      if (!raw) return null;
      const j = JSON.parse(raw);
      const u = (j && (j.user || (j.currentSession && j.currentSession.user))) || null;
      return u && u.id ? u.id : null;
    } catch { return null; }
  };
  logSuggestionChoice = (q, hits) => {
    try {
      const body = JSON.stringify({ q, results: hits, path: (location.hash || '/') + ' · اقتراح', userId: searchUserId() });
      const url = String(CONFIG.pushApi || '').replace(/\/$/, '') + '/api/search-log';
      fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body, keepalive: true }).catch(() => {});
    } catch { /* a failed log never blocks a search */ }
  };
  const logSearch = () => {
    const q = String(S.f.q || '').trim();
    if (q.length < 2 || q === lastLoggedQ) return;
    if (!['offers', 'cosmetics', 'clothes', 'store', 'magazines', 'compare'].includes(S.route.name)) return;
    lastLoggedQ = q;
    try {
      const hits = currentList && currentList.length ? applyFilters(currentList, baseFilters()).length : null;
      const body = JSON.stringify({ q, results: hits, path: location.hash || '/', userId: searchUserId() });
      const url = String(CONFIG.pushApi || '').replace(/\/$/, '') + '/api/search-log';
      fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body, keepalive: true }).catch(() => {});
    } catch { /* a failed log never blocks a search */ }
  };
  $('q').addEventListener('input', (e) => {
    S.f.q = e.target.value; S.shown = PAGE;
    clearTimeout(qt);
    // Typing in the magazine tab is a product search: the offers tab is where a product can be answered
    // (owner's spec, 12 Dec 2026). The comparison tab keeps its own results.
    qt = setTimeout(() => {
      const n = S.route.name;
      // A product search belongs on the list: from the magazines tab and from one offer's page, typing takes the
      // reader to the offers list instead of trying to filter a page that has no list on it.
      if ((n === 'magazines' || n === 'offer') && String(S.f.q || '').trim()) { go('#/offers'); return; }
      if (n === 'compare') renderView(true); else renderResults();
    }, 120);
    clearTimeout(lt);
    lt = setTimeout(logSearch, 900);
  });
  // The Android keyboard's search key must close the keyboard and show the results at once: with no <form> around
  // the input, Enter did nothing and the keyboard stayed over the list (owner's spec, 12 Dec 2026).
  $('q').addEventListener('keydown', (e) => {
    if (e.key !== 'Enter') return;
    e.preventDefault();
    S.f.q = e.target.value; S.shown = PAGE;
    clearTimeout(qt); clearTimeout(lt);
    e.target.blur();
    const n = S.route.name;
    if ((n === 'magazines' || n === 'offer') && String(S.f.q || '').trim()) go('#/offers');
    else if (n === 'compare') renderView(true);
    else renderResults();
    logSearch();
  });
  // clear the previous message whenever a dialog form is submitted again
  $('dlg').addEventListener('submit', () => { const m = $('dlg').querySelector('.msg'); if (m) { m.textContent = ''; m.className = 'msg'; } }, true);
  // Tap on the dimmed background closes the sheets. pointerdown + click both listened (iOS Safari/Chrome are unreliable with click alone).
  for (const id of ['menu', 'fsheet']) {
    const dlg = $(id);
    const outside = (e) => { if (!dlg.open) return; const r = dlg.getBoundingClientRect(); return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom; };
    dlg.addEventListener('pointerdown', (e) => {
      if (!outside(e)) return;
      dlg.close();
      // swallow the click that follows this tap so it cannot hit whatever is under the backdrop
      const eat = (ev) => { ev.stopPropagation(); ev.preventDefault(); };
      document.addEventListener('click', eat, { capture: true, once: true }); setTimeout(() => document.removeEventListener('click', eat, true), 350);
    });
    dlg.addEventListener('click', (e) => { if (outside(e)) dlg.close(); });
  }
  // Backdrop tap on #dlg: only when showDlg() allowed it, and only if the press AND the release are both outside the box (a drag that ends there does not close it).
  { const dlg = $('dlg'); let downOutside = false;
    const outside = (e) => { const r = dlg.getBoundingClientRect(); return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom; };
    dlg.addEventListener('pointerdown', (e) => { downOutside = dlg.open && outside(e); });
    dlg.addEventListener('click', (e) => { const was = downOutside; downOutside = false; if (dlg.open && dlg.dataset.backdrop === '1' && was && outside(e)) dlg.close(); });
  }
  window.addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); S.installEvt = e; });
  window.addEventListener('hashchange', route);
  if ('serviceWorker' in navigator) {
    // a tap on a notification while the app is open: the service worker asks the page to go to one of the two allowed places
    navigator.serviceWorker.addEventListener('message', (e) => {
      const d = e.data || {};
      if (d.type === 'goto') { const hh = safeHash(d.hash); if (hh) location.hash = hh; else location.hash = '#/offers'; }
      else if (d.type === 'push-resync') pushResync().catch(() => {});
      // a push that arrives while the app is open: the bell and the icon badge move without a reload
      else if (d.type === 'notif') updateBell().catch(() => {});
    });
    takeResyncFlag().then((f) => { if (f) pushResync().catch(() => {}); });
  }
  if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});
  // offers.json is ~0.5 MB over the wire: start it now, in parallel with the maintenance check, so the
  // first cards never wait for a cross-origin round trip to Supabase (measured 14 Dec 2026: the fetch
  // used to start only after that check finished).
  const dataReady = loadAll({ exact: false });
  await checkMaint(true);
  route();
  setInterval(() => { checkMaint().then(() => { if (MAINT.on && !MAINT.owner) renderMaintenance(); }).catch(() => {}); }, 60000);
  document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible') checkMaint(true).then(() => { if (MAINT.on && !MAINT.owner) renderMaintenance(); }).catch(() => {}); });
  await load(false, dataReady); // offers never wait for accounts
  route(); // a shared /catalog/<store>/<flyer>?page=N link opens the magazine from inside route()
  renderInstallBanner();
  S.auth.on(async () => {
    renderChrome();
    if (S.auth.recovery) { if (!$('dlg').querySelector('#np')) openAuth('recovery'); return; }
    const uid = S.auth.user ? S.auth.user.id : null;
    if (uid && uid !== S.syncedFor) { S.syncedFor = uid; const d = $('dlg'); if (d.open && !d.querySelector('#np')) d.close(); await syncOnLogin(); }
    if (uid) runGatePending();
    if (!uid) S.syncedFor = null;
  });
  // The accounts library is not downloaded for a visitor who only wants offers: it loads for a stored
  // session, or the first time the account dialog opens (see openAuth).
  // A password-recovery link carries its token in the address bar and arrives with no stored session, so the
  // library has to load for that visitor too; without this the link landed on the home page (owner's report,
  // 15 Dec 2026: the reset email arrived but the link showed no place to choose a new password).
  const recoveryInUrl = /(access_token=|type=recovery|[?&]code=|error_description=)/.test(location.hash + location.search);
  if (hasStoredSession() || recoveryInUrl) S.auth.init();
}
boot();
