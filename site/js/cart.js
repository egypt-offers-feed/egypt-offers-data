// Cart state (pure). items: { [offerId]: {id, qty, snap, addedAt} }
const MAX_QTY = 99;

export function emptyCart() { return { items: {} }; }

export function snapshot(o) {
  return {
    store: o.store, name: o.name, price: o.price, oldPrice: o.oldPrice,
    endDate: o.endDate, unitPrice: o.unitPrice, unitBasis: o.unitBasis, size: o.size,
    imgSheet: o.imgSheet, imgCol: o.imgCol, imgRow: o.imgRow, category: o.category,
  };
}

export function addToCart(cart, offer, qty = 1, now = Date.now()) {
  const cur = cart.items[offer.id];
  const q = Math.min(MAX_QTY, (cur ? cur.qty : 0) + qty);
  return { items: { ...cart.items, [offer.id]: { id: offer.id, qty: q, snap: cur ? cur.snap : snapshot(offer), addedAt: cur ? cur.addedAt : now } } };
}

export function setQty(cart, id, qty) {
  if (!cart.items[id]) return cart;
  if (!(qty > 0)) return removeItem(cart, id);
  return { items: { ...cart.items, [id]: { ...cart.items[id], qty: Math.min(MAX_QTY, Math.floor(qty)) } } };
}

export function removeItem(cart, id) {
  const items = { ...cart.items };
  delete items[id];
  return { items };
}

/** Items whose offer ended before `today` (YYYY-MM-DD): removed when the cart is opened, with a short note, instead of
 *  sitting in the total as a zero (owner's report, 15 Dec 2026: an offer that ended on 5 Dec stayed 10 days and the
 *  total read 0.00 with no warning). Pure: returns the new cart plus the removed ids so the view can say how many. */
export function dropExpired(cart, today) {
  const t = String(today || '');
  if (!t) return { cart, dropped: [] };
  const items = { ...cart.items };
  const dropped = [];
  for (const [id, it] of Object.entries(cart.items)) {
    const end = String((it.snap && it.snap.endDate) || '');
    if (end && end < t) { delete items[id]; dropped.push(id); }
  }
  return { cart: dropped.length ? { items } : cart, dropped };
}

/** Items ending within the next `hours` (default 24): shown as a quiet note on the line, never removed. */
export function endingSoon(cart, today, hours = 24) {
  const t = String(today || '');
  if (!t) return new Set();
  const end = new Date(t + 'T00:00:00Z').getTime() + hours * 3600 * 1000;
  const limit = new Date(end).toISOString().slice(0, 10);
  const ids = new Set();
  for (const [id, it] of Object.entries(cart.items)) {
    const e = String((it.snap && it.snap.endDate) || '');
    if (e && e >= t && e <= limit) ids.add(id);
  }
  return ids;
}

export function cartCount(cart) {
  return Object.values(cart.items).reduce((n, i) => n + i.qty, 0);
}

/** Merge a local and a remote cart on login: union, larger qty wins. Loses nothing. */
export function mergeCarts(a, b) {
  const items = { ...a.items };
  for (const [id, it] of Object.entries(b.items)) {
    const mine = items[id];
    items[id] = mine ? { ...mine, qty: Math.max(mine.qty, it.qty), addedAt: Math.min(mine.addedAt, it.addedAt) } : it;
  }
  return { items };
}

const r2 = (n) => Math.round(n * 100) / 100;

/**
 * Group per store. Uses the live offer when it still exists (fresh price), else the snapshot.
 * Items whose offer expired/disappeared are flagged and EXCLUDED from totals.
 */
export function groupCart(cart, offersById, today, storesMap) {
  const groups = new Map();
  for (const it of Object.values(cart.items)) {
    const live = offersById.get(it.id);
    const src = live || it.snap;
    const expired = !live || (live.endDate && live.endDate < today);
    const store = src.store || '—';
    if (!groups.has(store)) groups.set(store, { store, items: [], total: 0, oldTotal: 0, saving: 0, pct: 0, info: storesMap ? storesMap.get(store) || null : null });
    const g = groups.get(store);
    g.items.push({ id: it.id, qty: it.qty, offer: src, expired: !!expired, missing: !live });
    if (!expired) {
      const old = src.oldPrice && src.oldPrice > src.price ? src.oldPrice : src.price;
      g.total += src.price * it.qty;
      g.oldTotal += old * it.qty;
    }
  }
  const list = [...groups.values()];
  let total = 0, saving = 0, oldTotal = 0;
  for (const g of list) {
    g.total = r2(g.total); g.oldTotal = r2(g.oldTotal);
    g.saving = r2(g.oldTotal - g.total);
    g.pct = g.oldTotal > 0 ? Math.round((g.saving / g.oldTotal) * 100) : 0;
    total += g.total; saving += g.saving; oldTotal += g.oldTotal;
  }
  list.sort((a, b) => b.total - a.total);
  return { groups: list, total: r2(total), saving: r2(saving), pct: oldTotal > 0 ? Math.round((saving / oldTotal) * 100) : 0 };
}

/** Defensive parse of a stored/remote cart. */
export function sanitizeCart(raw) {
  const items = {};
  const src = raw && typeof raw === 'object' && raw.items && typeof raw.items === 'object' ? raw.items : {};
  for (const [id, it] of Object.entries(src)) {
    if (!it || typeof it !== 'object' || !it.snap || typeof it.snap !== 'object') continue;
    const qty = Number.isInteger(it.qty) ? Math.min(MAX_QTY, Math.max(1, it.qty)) : 1;
    const s = it.snap;
    if (typeof s.name !== 'string' || typeof s.store !== 'string' || typeof s.price !== 'number' || !(s.price > 0)) continue;
    items[id] = { id, qty, snap: s, addedAt: Number.isFinite(it.addedAt) ? it.addedAt : Date.now() };
  }
  return { items };
}
