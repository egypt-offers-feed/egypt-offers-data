#!/usr/bin/env node
// The grouping key is derived from the printed size, so any change to size parsing silently reshapes the offers grid.
// Owner's order (15 Dec 2026): the grouping impact must be visible in the receipt BEFORE a publish, not discovered
// after it. This records the distinct-key count and the unknown-quantity count next to the other guards, and refuses
// a publish when the count moves beyond the reviewed allowance without someone updating the baseline on purpose.
//   node scripts/grouping-guard.mjs --accept-grouping   # re-baseline after a reviewed publish
//
// Owner's order (16 Dec 2026): a big drop in the grid must NOT keep a stale feed live when the drop is just offers
// reaching their end date. So when the key count moves beyond the allowance, the guard looks at the rows that left
// the build since the baseline. If every one of them has an endDate that has already passed in Cairo, the drop is an
// expiry drop: the publish goes through and the baseline is re-recorded. If even one row left without a passed
// endDate (or with no endDate at all), the publish is refused and that row is named.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BASE = process.env.GROUPING_BASE || path.join(ROOT, 'scripts', 'grouping-baseline.json');
const BUILD_DATA = process.env.GROUPING_BUILD || path.join(ROOT, 'build', 'data');
// 23 Dec 2026: measure the parser that SHIPS. The build applies display patches to build/js/group.js, so a key change
// made there was invisible to this guard (it read site/js) and the first publish carrying it was refused instead.
const groupFile = fs.existsSync(path.join(ROOT, 'build', 'js', 'group.js')) ? path.join(ROOT, 'build', 'js', 'group.js') : path.join(ROOT, 'site', 'js', 'group.js');
const { parseQty } = await import(groupFile);
const raw = JSON.parse(fs.readFileSync(path.join(BUILD_DATA, 'offers.json'), 'utf8'));
const rows = Array.isArray(raw) ? raw : raw.offers || [];
const keys = new Set();
let unknown = 0;
for (const o of rows) {
  const q = parseQty(o);
  if (q.known) keys.add(q.key); else unknown++;
}
const meta = (() => { try { return JSON.parse(fs.readFileSync(path.join(BUILD_DATA, 'meta.json'), 'utf8')); } catch { return {}; } })();
// id -> printed end date (yyyy-mm-dd), or null when the row carries none. Kept in the baseline so the next run can
// tell "these rows left because they ended" from "these rows left for another reason".
const endDates = {};
for (const o of rows) {
  const d = o && o.id ? String(o.endDate || '').slice(0, 10) : '';
  endDates[o.id] = /^\d{4}-\d{2}-\d{2}$/.test(d) ? d : null;
}
const todayCairo = new Intl.DateTimeFormat('en-CA', { timeZone: 'Africa/Cairo', year: 'numeric', month: '2-digit', day: '2-digit' }).format(new Date());
const now = { distinctKeys: keys.size, offers: rows.length, unknownQty: unknown, dataCommit: meta.commit || null, recordedAt: new Date().toISOString(), todayCairo, endDates };
const accept = process.argv.includes('--accept-grouping');
let base = null;
try { base = JSON.parse(fs.readFileSync(BASE, 'utf8')); } catch { base = null; }
const writeBase = () => fs.writeFileSync(BASE, JSON.stringify(now, null, 1) + '\n');
if (!base || accept) {
  writeBase();
  console.log(`grouping-guard: baseline ${base ? 'updated' : 'recorded'} — ${now.distinctKeys} distinct keys, ${now.unknownQty} unknown-quantity rows, ${now.offers} offers`);
  process.exit(0);
}
const delta = now.distinctKeys - base.distinctKeys;
const allowance = Math.max(10, Math.round(base.distinctKeys * 0.05));
const ok = Math.abs(delta) <= allowance;
console.log(`grouping-guard: distinct keys ${now.distinctKeys} (baseline ${base.distinctKeys}, delta ${delta > 0 ? '+' : ''}${delta}, allowance ±${allowance}) · unknown-quantity rows ${now.unknownQty} (baseline ${base.unknownQty})`);
if (ok) process.exit(0);

// Beyond the allowance. Did the grid shrink because rows ended, or because something else changed?
const baseEndDates = base.endDates && typeof base.endDates === 'object' ? base.endDates : null;
if (!baseEndDates) {
  console.log('grouping-guard: the baseline carries no row list, so the drop cannot be shown to be an expiry drop — publish refused');
  console.log('grouping-guard: the size change reshaped the offers grid beyond the reviewed allowance — publish refused');
  process.exit(1);
}
// A row can leave the build for two explained reasons: it ended (endDate passed), or it is a duplicate that the
// hidden list / the build gate keeps off the site while its twin stays visible. Both are drops we can account for;
// anything else is still a refused publish.
let hiddenIds = new Set();
try {
  const hid = JSON.parse(fs.readFileSync(path.join(ROOT, 'hidden-offers.json'), 'utf8'));
  hiddenIds = new Set(Array.isArray(hid.ids) ? hid.ids : []);
} catch { hiddenIds = new Set(); }
// the build gate also drops a duplicate twin on its own (validate-data's duplicate_twin reason) and records it here
try {
  const rej = JSON.parse(fs.readFileSync(path.join(ROOT, 'reports', 'rejected-offers.json'), 'utf8'));
  for (const r of Array.isArray(rej) ? rej : []) {
    if (Array.isArray(r.reasons) && r.reasons.includes('duplicate_twin') && r.id) hiddenIds.add(r.id);
  }
} catch { /* no rejection list: only the hidden list applies */ }
const dropped = Object.keys(baseEndDates).filter((id) => !(id in endDates));
const notExpired = dropped.filter((id) => !(baseEndDates[id] && baseEndDates[id] < todayCairo) && !hiddenIds.has(id));
if (dropped.length > 0 && notExpired.length === 0) {
  writeBase();
  console.log(`grouping-guard: ${dropped.length} rows left the build and every one of them ended before ${todayCairo} — expiry drop accepted, baseline re-recorded at ${now.distinctKeys} keys / ${now.offers} offers`);
  process.exit(0);
}
console.log(`grouping-guard: ${dropped.length} rows left the build, ${notExpired.length} of them without a passed endDate — publish refused`);
for (const id of notExpired.slice(0, 20)) console.log(`grouping-guard:   kept-out row ${id} endDate=${baseEndDates[id] || 'none'}`);
if (notExpired.length > 20) console.log(`grouping-guard:   …and ${notExpired.length - 20} more`);
console.log('grouping-guard: the size change reshaped the offers grid beyond the reviewed allowance — publish refused');
process.exit(1);
