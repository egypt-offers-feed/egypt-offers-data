// Sends one web push per store with new offers, at most one per store per hour.
// Runs in GitHub Actions after offers.json changes (and every 30 min to flush merged offers).
import { execSync } from 'node:child_process';
import { readFileSync, existsSync } from 'node:fs';
import { mayNotify, EMPTY } from './notify-policy.mjs';

// Notification policy: nothing is announced unless the store is named in notify-allow.json.
// Missing or unreadable file means nothing is allowed (fail closed).
let policy = EMPTY;
try { policy = { ...EMPTY, ...JSON.parse(readFileSync(new URL('./notify-allow.json', import.meta.url), 'utf8')) }; }
catch { console.log('notify-allow.json missing or unreadable: no store is allowed to notify.'); }
const webpush = process.env.DRY_RUN === '1' ? null : (await import('web-push')).default;

const E = process.env;
const DRY = E.DRY_RUN === '1';
const HOUR = 60 * 60 * 1000;
const SITE = (E.SITE_URL || 'https://awfar.pages.dev/').replace(/\/?$/, '/');

const cairoToday = () => new Intl.DateTimeFormat('en-CA', { timeZone: 'Africa/Cairo' }).format(new Date());
const load = (s) => { const a = JSON.parse(s); return Array.isArray(a) ? a : []; };

function previousOffers() {
  if (E.OLD_FILE && existsSync(E.OLD_FILE)) return load(readFileSync(E.OLD_FILE, 'utf8'));
  const before = E.BEFORE_SHA;
  if (!before || /^0+$/.test(before)) return null;          // first run: baseline only
  const show = (sha) => load(execSync(`git show ${sha}:offers.json`, { maxBuffer: 1 << 28 }).toString());
  try { return show(before); }
  catch {
    // The checkout is shallow (fetch-depth 2), so a push that carries more than one commit leaves
    // the commit the push started from out of the clone. Fetch just that one commit and read its
    // offers.json: fetching the whole history instead would be ~600 MB on every run.
    console.log(`offers.json at ${before} is not in the shallow clone: fetching that commit`);
    execSync(`git fetch --no-tags --depth=1 origin ${before}`, { stdio: 'inherit' });
    return show(before);
  }
}

const rest = async (path, init = {}) => {
  const r = await fetch(`${E.SUPABASE_URL}/rest/v1/${path}`, { ...init, headers: { apikey: E.SUPABASE_SERVICE_KEY, ...(E.SUPABASE_SERVICE_KEY.startsWith('sb_secret_') ? {} : { Authorization: `Bearer ${E.SUPABASE_SERVICE_KEY}` }), 'Content-Type': 'application/json', Prefer: 'return=minimal,resolution=merge-duplicates', ...(init.headers || {}) } });
  if (!r.ok) throw new Error(`${init.method || 'GET'} ${path} -> ${r.status} ${await r.text()}`);
  return r.status === 204 ? null : r.json().catch(() => null);
};

// Manual test mode (workflow_dispatch input test_push=true). Sends ONE test push to every stored
// subscription and exits. Reads push_subscriptions only: no offer state, no push_state, no deletes.
if (E.TEST_PUSH === '1') {
  webpush.setVapidDetails(E.VAPID_SUBJECT || 'mailto:Moatazmuse@gmail.com', E.VAPID_PUBLIC, E.VAPID_PRIVATE);
  const subs = await rest('push_subscriptions?select=id,endpoint,p256dh,auth');
  console.log(`TEST PUSH: subscriptions found: ${subs.length}`);
  const msg = { title: 'أوفر | تجربة', body: 'ده إشعار تجريبي للتأكد إن الإشعارات شغالة. تجاهله.', url: SITE + '#/offers', tag: 'awfar-test-push' };
  let n = 0;
  for (const s of subs) {
    const host = new URL(s.endpoint).host;
    try {
      const r = await webpush.sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, JSON.stringify(msg), { TTL: 600, urgency: 'normal' });
      console.log(`TEST PUSH #${++n} host=${host} -> HTTP ${r.statusCode}`);
    } catch (e) {
      console.log(`TEST PUSH #${++n} host=${host} -> FAILED HTTP ${e.statusCode || 'none'} ${String(e.body || e.message).slice(0, 200)}`);
    }
  }
  console.log('TEST PUSH done; nothing changed in the database.');
  process.exit(0);
}

function body(store, n) {
  const what = n === 1 ? 'عرض جديد' : n === 2 ? 'عرضان جديدان' : n <= 10 ? `${n} عروض جديدة` : `${n} عرضًا جديدًا`;
  return { title: `أوفر | ${store}`, body: n === 1 ? `نزل ${what} من ${store}` : `نزل ${what} من ${store}`, url: `#/store/${encodeURIComponent(store)}`, tag: `store-${store}` };
}

const now = new Date();
const today = cairoToday();
const current = load(readFileSync('offers.json', 'utf8'));
const prev = previousOffers();

// 1. New offers per store (only ones still valid today).
const added = {};
if (prev) {
  const seen = new Set(prev.map((o) => o.id));
  for (const o of current) if (!seen.has(o.id) && (!o.endDate || o.endDate >= today)) added[o.store] = (added[o.store] || 0) + 1;
} else console.log('No previous offers.json: baseline run, nothing to send.');
console.log('new per store:', JSON.stringify(added));

if (DRY) {
  for (const [s, n] of Object.entries(added)) console.log('DRY would notify', JSON.stringify(body(s, n)));
  process.exit(0);
}

// 2. Merge into pending counts.
const state = Object.fromEntries((await rest('push_state?select=store,last_sent_at,pending')).map((r) => [r.store, r]));
// Only stores that may notify keep a pending count: a blocked store must never build up a
// backlog that fires as a "new offers" batch the moment it is allowed.
for (const [s, n] of Object.entries(added)) {
  if (!mayNotify(policy, s)) continue;
  state[s] = { store: s, last_sent_at: state[s]?.last_sent_at ?? null, pending: (state[s]?.pending || 0) + n };
}
const held = Object.keys(added).filter((s) => !mayNotify(policy, s));
if (held.length) console.log('held, not approved to notify:', held.join(', '));
const touched = Object.values(state).filter((r) => added[r.store]);
if (touched.length) await rest('push_state?on_conflict=store', { method: 'POST', body: JSON.stringify(touched) });

// 3. Flush stores that have pending offers and were not notified in the last hour.
const due = Object.values(state).filter((r) => r.pending > 0 && mayNotify(policy, r.store) && (!r.last_sent_at || now - new Date(r.last_sent_at) >= HOUR));
if (!due.length) { console.log('nothing due'); process.exit(0); }

webpush.setVapidDetails(E.VAPID_SUBJECT || 'mailto:Moatazmuse@gmail.com', E.VAPID_PUBLIC, E.VAPID_PRIVATE);
const subs = await rest('push_subscriptions?select=id,endpoint,p256dh,auth,stores');
console.log(`subscriptions: ${subs.length}; due stores: ${due.map((d) => d.store).join(', ')}`);

for (const r of due) {
  const msg = body(r.store, r.pending);
  const targets = subs.filter((s) => !s.stores || s.stores.includes(r.store));
  const gone = []; let ok = 0;
  for (const s of targets) {
    try {
      await webpush.sendNotification({ endpoint: s.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } }, JSON.stringify({ ...msg, url: SITE + msg.url }), { TTL: 6 * 3600, urgency: 'normal', topic: undefined });
      ok++;
    } catch (e) { if (e.statusCode === 404 || e.statusCode === 410) gone.push(s.id); else console.log('send failed', e.statusCode || e.message); }
  }
  if (gone.length) await rest(`push_subscriptions?id=in.(${gone.join(',')})`, { method: 'DELETE' });
  await rest('push_state?on_conflict=store', { method: 'POST', body: JSON.stringify([{ store: r.store, last_sent_at: now.toISOString(), pending: 0 }]) });
  console.log(`${r.store}: ${r.pending} new -> sent ${ok}/${targets.length}, removed ${gone.length}`);
}
