#!/usr/bin/env node
// Unit-price anomaly gate (owner's order, 16 Dec 2026). Two rules, both read-only over the built feed:
//
//  (a) the same product sold in two different stores with unit prices more than 3x apart - one of the two figures
//      cannot be right for the same product;
//  (b) a per-piece figure that equals the price itself on a row that states 2 or more pieces - a per-piece price
//      can never be the whole pack's price.
//
// A per-kilo / per-litre figure that equals the price is NOT a violation: a 1 kg pack at 100 EGP really is 100/kg,
// and 2 x 500 ml at 106.95 really is 106.95/litre. Only a per-piece figure is checked against the price.
//
//   node scripts/unit-anomaly-guard.mjs            # gate: exit 1 and list the rows when a rule fires
//   node scripts/unit-anomaly-guard.mjs --report   # same scan, always exit 0 (weekly report use)
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const DATA = process.env.UNIT_GUARD_BUILD || path.join(ROOT, 'build', 'data', 'offers.json');
const REPORT = path.join(ROOT, 'reports', 'unit-anomaly.json');
const reportOnly = process.argv.includes('--report');
const { normalizeAr, cleanOffer } = await import(path.join(ROOT, 'site', 'js', 'model.js'));

const raw = JSON.parse(fs.readFileSync(DATA, 'utf8'));
const rows = Array.isArray(raw) ? raw : raw.offers || [];
const num = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);
const MASS = new Set(['كجم', 'لتر']);
const violations = [];

// (a) same product, two stores, unit prices more than 3x apart
{
  const key = (o) => (o.productKey ? 'pk:' + o.productKey
    : 'nm:' + normalizeAr(String(o.name || '')).replace(/[^a-z0-9\u0621-\u064a ]/g, ' ').replace(/\s+/g, ' ').trim());
  const groups = new Map();
  for (const o of rows) {
    const up = num(o.unitPrice);
    if (!(up > 0) || !o.unitBasis) continue;
    const k = key(o) + '|' + o.unitBasis;
    if (!groups.has(k)) groups.set(k, []);
    groups.get(k).push(o);
  }
  for (const [k, group] of groups) {
    if (group.length < 2) continue;
    if (new Set(group.map((o) => o.store)).size < 2) continue;
    const vals = group.map((o) => num(o.unitPrice));
    const lo = Math.min(...vals), hi = Math.max(...vals);
    if (!(lo > 0) || hi / lo <= 3) continue;
    violations.push({
      rule: 'unit_price_across_stores',
      key: k,
      ratio: Math.round((hi / lo) * 100) / 100,
      rows: group.map((o) => ({ id: o.id, store: o.store, name: o.name, price: o.price, unitPrice: o.unitPrice, unitBasis: o.unitBasis, size: o.size })),
    });
  }
}

// (b) a per-piece figure equal to the price on a row that states 2 or more pieces
for (const o of rows) {
  const up = num(o.unitPrice), price = num(o.price), pack = num(o.packCount);
  if (!(up > 0) || !(price > 0) || !(pack >= 2)) continue;
  if (!o.unitBasis || MASS.has(o.unitBasis)) continue;
  if (Math.abs(up - price) > 0.011) continue;
  violations.push({
    rule: 'piece_price_equals_price',
    key: o.productKey || o.id,
    rows: [{ id: o.id, store: o.store, name: o.name, price: o.price, unitPrice: o.unitPrice, unitBasis: o.unitBasis, packCount: pack, size: o.size }],
  });
}

// (c) a free-item pack whose stated free amount or piece count cannot be right (owner's order, 16 Dec 2026)
//     The «٤٠ → 4» family reads a printed «٥» as «٠», so a 5+1 pack reaches the feed as «1+0» with packCount 1 and a
//     per-piece figure equal to the pack price. Rules (a) and (b) guard the RESULT; this one guards the CAUSE:
//       - a free amount of zero («1+0 مجانا», «6+0 مجانا») is not a thing on any flyer, or
//       - the name claims N+M free pieces but packCount is smaller and the per-unit figure was never divided.
//     A name whose N+M is a size («900+900 جم», «150+150 ml», «30+35 cm») is skipped: that is a quantity, not pieces.
{
  const SUM = /(\d+)\s*\+\s*(\d+)/;
  const SIZE_AFTER = /^\s*(جم|جرام|كجم|كيلو|مل|ملل|لتر|سم|ml|kg|g|cm|gb|بوصة)/i;
  const FREE = /مجان|هدي|هدية|free/i;
  for (const o of rows) {
    const nm = String(o.name || '');
    const m = SUM.exec(nm);
    if (!m || !FREE.test(nm)) continue;
    if (SIZE_AFTER.test(nm.slice(m.index + m[0].length))) continue;
    const n = Number(m[1]), mm = Number(m[2]);
    const pack = num(o.packCount), up = num(o.unitPrice), price = num(o.price);
    const zeroFree = mm === 0;
    const undivided = pack !== null && pack > 0 && pack < n + mm && up !== null && price !== null && Math.abs(up - price) <= 0.011;
    if (!zeroFree && !undivided) continue;
    violations.push({
      rule: 'free_pack_count',
      key: o.id,
      rows: [{ id: o.id, store: o.store, name: o.name, price: o.price, unitPrice: o.unitPrice, unitBasis: o.unitBasis, packCount: pack, size: o.size, why: zeroFree ? 'free amount of zero in the name' : 'packCount ' + pack + ' against a ' + n + '+' + mm + ' pack' }],
    });
  }
}

// (d) a free-item name whose stated size is not the pack the name claims (owner's order, 16 Dec 2026): «5+1 مجانا»
//     next to a size of «5 لفة» says two different things about the same pack, and one of them is wrong.
{
  const SUM = /(\d+)\s*\+\s*(\d+)/;
  const FREE = /مجان|هدي|هدية|free/i;
  for (const o of rows) {
    const nm = String(o.name || '');
    const m = SUM.exec(nm);
    if (!m || !FREE.test(nm)) continue;
    // «30 قرص × 2 + 14 قرص هدية»: the part before the + is already a multiplication («30 قرص × 2»), so the + part is
    // a gift counted in tablets, not the «N+M packs» shape this rule was built for («5+1 مجانا»). The pack reading
    // belongs to the quantity guard, which strips the gift itself (owner's decision, 23 Dec 2026).
    if (/[x×*]\s*$/.test(nm.slice(0, m.index))) continue;
    const n = Number(m[1]), mm = Number(m[2]);
    const sum = n + mm;
    const size = String(o.size || '');
    if (!size.trim()) continue;
    // Only a size that counts PIECES can contradict a piece claim: «8+2 مجانا» next to «80 جم» is a biscuit count
    // and a weight, not two statements about the same pack.
    if (!/(لفة|لفات|قطعة|قطع|كيس|أكياس|اكياس|علبة|عبوة|رول|قرص|كوب|ظرف|شريط|فوطة|فوط|منديل|مناديل|حفاضة)/.test(size)) continue;
    if (/(جم|جرام|كجم|كيلو|مل|ملل|لتر|سم|ml|kg)/i.test(size)) continue;
    if (new RegExp(m[1] + '\\s*\\+\\s*' + m[2]).test(size)) continue; // the size repeats the same N+M
    const nums = [...size.matchAll(/\d+(?:[.,]\d+)?/g)].map((x) => Number(x[0].replace(',', '.')));
    if (!nums.length) continue;
    if (nums.includes(sum)) continue;
    violations.push({
      rule: 'free_pack_size',
      key: o.id,
      rows: [{ id: o.id, store: o.store, name: o.name, price: o.price, size, packCount: num(o.packCount), why: 'name says ' + n + '+' + mm + ' (' + sum + ') but the size states ' + size }],
    });
  }
}

// (d) a one-kilo / one-litre pack with no unit price (owner's order, 16 Dec 2026: «الأميرة رول سفرة ١ كجم» showed
//     «—» although 1 kg at 124.95 is 124.95/kg). When the printed size is exactly one kilo or one litre, the unit
//     price IS the price, so a missing figure is a defect in the row, not a decision.
{
  const AR2LAT = (t) => String(t || '').replace(/[\u0660-\u0669]/g, (d) => String(d.charCodeAt(0) - 0x0660)).replace(/[\u06f0-\u06f9]/g, (d) => String(d.charCodeAt(0) - 0x06f0));
  const ONE = /^\s*1\s*(كجم|كيلو|كيلوجرام|كج|لتر|ل)\s*$/i;
  const THOU = /^\s*1[.,]?0{3}\s*(جم|جرام|جرامات|مل|ملل|مليلتر)\s*$/i;
  // A once-bought item's size is a specification, not a price: after the owner's 18 Dec 2026 decision
  // (docs/unit-price-rule.md) a pot, mug, thermos or basket keeps its «1 لتر» with no unit price on purpose.
  const DURABLE = new Set(['منزل وأجهزة', 'أدوات منزلية', 'ملابس', 'مستلزمات الكريسماس']);
  for (const o of rows) {
    const size = AR2LAT(o.size).replace(/\u066b/g, '.').trim();
    if (!(ONE.test(size) || THOU.test(size))) continue;
    if (DURABLE.has(o.category)) continue;
    const up = num(o.unitPrice);
    if (up > 0 && o.unitBasis) continue;
    violations.push({
      rule: 'one_unit_without_unit_price',
      key: o.id,
      rows: [{ id: o.id, store: o.store, name: o.name, price: o.price, size: o.size, unitPrice: o.unitPrice, unitBasis: o.unitBasis, why: 'size is one kilo/litre but the unit price is empty' }],
    });
  }
}

// (e) a size that states a pack count in front of its weight («١٢ كوب × ٨٥ جم», «٢٤ ظرف × ١٠ جم») but a unit price
// worked out from ONE of them. The card printed «سعر الكيلو: 999.4» for 12 cups of 85 g at 84.95 instead of 83.28
// (supervisor's report, 16 Dec 2026). The figure is the one the browser computes, not the feed's own unitPrice, so
// this reads cleanOffer: the feed was right and the page was wrong.
{
  const AR2LAT = (t) => String(t || '').replace(/[\u0660-\u0669]/g, (d) => String(d.charCodeAt(0) - 0x0660)).replace(/[\u06f0-\u06f9]/g, (d) => String(d.charCodeAt(0) - 0x06f0));
  const W = '(?:كجم|كيلو|جرام|جم|لتر|مل|ملي)';
  const CNT = new RegExp(`(\\d+)\\s*(?!\\s*${W}(?![\\u0621-\\u064a]))(?:[\\u0621-\\u064a]+\\s*)?[x×*]\\s*(\\d+(?:[.,]\\d+)?)\\s*${W}`);
  const MUL = { 'كجم': 1000, 'كيلو': 1000, 'جرام': 1, 'جم': 1, 'لتر': 1000, 'مل': 1, 'ملي': 1 };
  for (const o of rows) {
    const m = CNT.exec(AR2LAT(o.size).replace(/\u066b/g, '.'));
    if (!m || !(+m[1] > 1)) continue;
    const price = num(o.price); if (!(price > 0)) continue;
    const c = cleanOffer(o);
    const up = c && num(c.unitPrice);
    if (!(up > 0) || !MASS.has(c.unitBasis)) continue;
    const per = parseFloat(String(m[2]).replace(',', '.')) * (MUL[m[3]] || 1);
    if (!(per > 0)) continue;
    const oneOnly = price / (per / 1000);
    if (Math.abs(up - oneOnly) / oneOnly <= 0.02) {
      violations.push({
        rule: 'pack_count_ignored',
        key: o.id,
        rows: [{ id: o.id, store: o.store, name: o.name, price: o.price, size: o.size, unitPrice: up, unitBasis: c.unitBasis, pack: +m[1], why: `size states ${m[1]} x ${m[2]}${m[3]} but the unit price is price / one pack` }],
      });
    }
  }
}

fs.mkdirSync(path.dirname(REPORT), { recursive: true });
fs.writeFileSync(REPORT, JSON.stringify({ checkedAt: new Date().toISOString(), offers: rows.length, violations: violations.length, rows: violations }, null, 1));

if (!violations.length) {
  console.log(`unit-anomaly-guard: clean (${rows.length} offers, 0 anomalies)`);
  process.exit(0);
}
console.log(`unit-anomaly-guard: ${violations.length} anomaly(ies) in ${rows.length} offers — publish refused`);
for (const v of violations.slice(0, 12)) {
  const list = v.rows.map((r) => `${r.id} ${r.store} price=${r.price} unit=${r.unitPrice}/${r.unitBasis}${r.packCount ? ' pack=' + r.packCount : ''}`).join(' || ');
  console.log(`unit-anomaly-guard:   ${v.rule}${v.ratio ? ' ratio=' + v.ratio : ''}: ${list}`);
}
if (violations.length > 12) console.log(`unit-anomaly-guard:   …and ${violations.length - 12} more (see reports/unit-anomaly.json)`);
process.exit(reportOnly ? 0 : 1);
