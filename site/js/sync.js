// Cart <-> Supabase. `client` is a supabase-js client (or a fake in tests).
// Row Level Security guarantees a user only touches their own rows; we also always filter by user id.
import { sanitizeCart } from './cart.js';

export async function pullCart(client, userId) {
  const { data, error } = await client.from('cart_items').select('offer_id, qty, snap, added_at').eq('user_id', userId);
  if (error) throw error;
  const items = {};
  for (const r of data || []) {
    items[r.offer_id] = { id: r.offer_id, qty: r.qty, snap: r.snap, addedAt: Date.parse(r.added_at) || Date.now() };
  }
  return sanitizeCart({ items });
}

export async function pushCart(client, userId, cart) {
  const rows = Object.values(cart.items).map((i) => ({
    user_id: userId, offer_id: i.id, qty: i.qty, snap: i.snap, added_at: new Date(i.addedAt).toISOString(),
  }));
  if (rows.length) {
    const { error } = await client.from('cart_items').upsert(rows, { onConflict: 'user_id,offer_id' });
    if (error) throw error;
  }
  // Remove rows that are no longer in the local cart.
  const keep = Object.keys(cart.items);
  let q = client.from('cart_items').delete().eq('user_id', userId);
  if (keep.length) q = q.not('offer_id', 'in', `(${keep.map((k) => `"${k.replace(/"/g, '')}"`).join(',')})`);
  const { error } = await q;
  if (error) throw error;
}
