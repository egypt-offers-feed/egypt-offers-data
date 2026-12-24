#!/usr/bin/env node
// Quantity guard: the fourth publish guard (owner's order, 14 Dec 2026).
//
// Four confirmed defects in one day came from one family — quantity, weight, or a printed discount: «مولبد»
// (pieces vs pack), «لايف بوي» (a 4-bar pack priced as one bar), «بيم» (400 جم against a printed 1 كجم, and
// 500 جم against a printed 450 جم), «كلوز أب» (a 40% printed on the pack became the offer's badge). This guard
// stops that family before it publishes:
//
//   1. badge   a printed discount that disagrees with the discount the two prices give (> 1 point)
//   2. unit    a per-kg / per-litre price that matches neither reading of the recorded size, or a unit price with
//              no size at all
//   3. pack    a piece count the row prints with certainty that packCount contradicts
//   4. review  a food row with no recorded quantity, and every softer quantity doubt — listed, never guessed
//
// Rules 1-3 refuse the publish. Rule 4 writes cache/quantity-review.json and does not block: the owner's standing
// decision is that rows with no size stay as they are («متلمسهاش»), so the list is evidence for him, not a gate.
// A row that was already flagged when the guard was introduced sits in cache/quantity-guard-baseline.json and is
// reported rather than blocked, so the first run cannot freeze every deploy over pre-existing data.
//
//   node scripts/quantity-guard.mjs                  # check
//   node scripts/quantity-guard.mjs --init-baseline  # record today's blocking flags as known (reviewed first)
//   node scripts/quantity-guard.mjs --json           # one-line machine-readable summary
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const BUILD = path.join(ROOT, 'build');
const CACHE = path.join(ROOT, 'cache');
const BASELINE = path.join(CACHE, 'quantity-guard-baseline.json');
const FLAGS_OUT = path.join(CACHE, 'quantity-flags.json');
const REVIEW_OUT = path.join(CACHE, 'quantity-review.json');

const read = (p, f) => { try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch { return f; } };
const raw = read(path.join(BUILD, 'data', 'offers.json'), []);
const offers = Array.isArray(raw) ? raw : (raw.offers || []);

// Categories whose product is eaten. «عروض متنوعة» is a mixed bucket (food and non-food together) so it is never
// treated as food: a wrong food call would put a plate or a hat in the review list.
const FOOD = new Set([
  'لحوم ودواجن وأسماك', 'مشروبات', 'ألبان وأجبان', 'سكر وحلويات', 'معلبات وعطارة', 'بقالة', 'لحوم باردة',
  'مجمدات', 'مكرونة وأرز ودقيق', 'خضار وفاكهة', 'زيوت وسمن', 'مأكولات طازجة', 'مخبوزات',
]);

const norm = (v) => String(v || '')
  .replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d))
  .replace(/٪/g, '%');

// Plurals are read too, but only with a digit in front (every regex below starts with the number), so a product word
// is never a count: «3 عبوات» is three packs, «مان رول اكياس قمامة» is not (owner's decision, 19 Dec 2026). Longer
// forms come first so «علبة» is not read as «علب» + a letter.
const PIECE = '(?:عبوات|أكياس|اكياس|أظرف|اظرف|شرائط|كراتين|صفائح|برطمانات|علب|قطعة|قطعه|قطع|ق|حبة|حبه|علبة|علبه|عبوة|عبوه|كيس|لفة|لفه|رول|فتلة|فتله|قرص|كبسولة|كبسوله|شريحة|شريحه|منديل|pc|pcs|piece|pieces)';
const WEIGHT = '(?:جم|جرام|كجم|كيلو|مل|ملل|مللي|لتر|ملي|g|ml|kg|gm)';
const RE_SUM = new RegExp(`(\\d+)\\s*\\+\\s*(\\d+)\\s*${PIECE}(?![\\p{L}\\p{N}])`, 'iu');
const RE_SUM2 = new RegExp(`(\\d+)\\s*${PIECE}(?![\\p{L}\\p{N}])\\s*\\+\\s*(\\d+)`, 'iu');
const RE_FIRST = new RegExp(`(\\d+)\\s*[x×*]\\s*(\\d+(?:[.,]\\d+)?)\\s*${PIECE}(?![\\p{L}\\p{N}])`, 'iu');
const RE_LAST = new RegExp(`\\d+(?:[.,]\\d+)?\\s*${PIECE}\\s*[x×*]\\s*(\\d+(?:[.,]\\d+)?)(?![\\d.,])(?!\\s*${WEIGHT})`, 'iu');
const RE_ANY = new RegExp(`(\\d+)\\s*${PIECE}(?![\\p{L}\\p{N}])`, 'iu');
const RE_DUAL = /(?:قطعتين|قطعتان|حبتين|حبتان|علبتين|علبتان|عبوتين|عبوتان|كيسين)(?![\p{L}\p{N}])/u;

/** The piece count the row prints, and whether the reading is beyond doubt.
 *  sure = «A + B قطع» / «N × …» / «… × N» (with no weight behind the last number).
 *  unsure = a bare «N قطعة» next to other numbers, or a dual («قطعتين»): review, never a block. */
// «2*1» / «3*1» in a coffee or tea name is the BLEND («٢ × ١»), not two pieces: a shape rule, so a row added tomorrow
// is covered too (owner's instruction, 15 Dec 2026). A number followed by a unit («2*1 كجم») is not a blend and stays.
// Written tight («3*1»), never «2 * 3 قطع»: a spaced × with a unit is a real pack and keeps its count.
const FORMULATION = /(^|[^\d])\d+\*\d+(?![\d])/g;
// «30 قرص × 2 + 14 قرص هدية»: the part after the + is a GIFT, not a second pack (owner's decision, 23 Dec 2026).
// It is taken out of the text before any count is read, so «A + B هدية» never adds up to A+B packs. The paid pack is
// the one that stays, and that is the one packCount is compared with.
const GIFT = /\s*\+\s*\d+(?:[.,]\d+)?\s*[\p{L}\p{N}]*\s*(?:هدية|هديه|هدايا|مجانا|مجانًا|مجاناً|فري|free)/giu;
function printedCount(o) {
  for (const field of [o.size, o.name]) {
    const raw = norm(field);
    if (!raw) continue;
    const t = raw.replace(GIFT, ' ').replace(FORMULATION, '$1');
    const s1 = RE_SUM.exec(t);
    if (s1) return { n: +s1[1] + +s1[2], sure: true };
    const s2 = RE_SUM2.exec(t);
    if (s2) return { n: +s2[1] + +s2[2], sure: true };
    // «٥٠٠ × ٣ ق» is 500 tissues IN a pack × 3 packs. The first number is what one pack holds and the second is how
    // many packs the row prints, so the second is what packCount is compared with (owner's decision, 23 Dec 2026 —
    // beitelgomla-w15-p32-04 was refused as «prints 500 pieces, packCount 3»).
    const f = RE_FIRST.exec(t);
    if (f) return { n: +f[1], sure: true, packsPrinted: +f[2] };
    const l = RE_LAST.exec(t);
    if (l) return { n: +l[1], sure: true };
    if (RE_DUAL.test(t)) return { n: 2, sure: false };
    const a = RE_ANY.exec(t);
    if (a && +a[1] >= 2) return { n: +a[1], sure: false };
  }
  return null;
}

/** The discount the two prices give, in points, or null when there is no old price to compare with. */
function computedPct(o) {
  const p = Number(o.price); const op = Number(o.oldPrice);
  if (!(p > 0) || !(op > 0) || op <= p) return null;
  return Math.round(((op - p) / op) * 10000) / 100;
}

const flags = [];
const review = [];
const add = (o, rule, detail) => flags.push({ id: o.id, store: o.store, name: String(o.name || '').slice(0, 70), rule, detail });

for (const o of offers) {
  if (!o || !o.id) continue;
  const real = computedPct(o);

  // 1. badge — a printed discount must be the one the prices give
  const printed = o.printedDiscount == null || o.printedDiscount === '' ? null : Number(o.printedDiscount);
  if (printed !== null && real !== null && Math.abs(printed - real) > 1) {
    add(o, 'badge', `printedDiscount ${printed}% vs prices ${real}%`);
  }
  const claim = /(?:خصم|وفر)\s*(\d+(?:\.\d+)?)\s*%|(\d+(?:\.\d+)?)\s*%\s*(?:خصم|وفر)/u.exec(norm(o.name));
  if (claim && real !== null) {
    const c = Number(claim[1] || claim[2]);
    if (Math.abs(c - real) > 1) add(o, 'badge_name', `name claims ${c}% vs prices ${real}%`);
  }

  // 2. unit — a per-kg / per-litre price must match price ÷ size, under either reading of sizeValue
  const up = Number(o.unitPrice);
  const sv = Number(o.sizeValue);
  const su = String(o.sizeUnit || '').toLowerCase();
  const grams = ['g', 'جم', 'جرام', 'ml', 'مل', 'ملل'].includes(su) ? sv : null;
  const pack = Number(o.packCount);
  if (up > 0 && grams > 0 && (o.unitBasis === 'كجم' || o.unitBasis === 'لتر') && Number(o.price) > 0) {
    const one = Number(o.price) / (grams / 1000);
    const whole = pack > 0 ? Number(o.price) / ((grams * pack) / 1000) : null;
    const ok = (v) => v !== null && v > 0 && Math.abs(v - up) / v <= 0.01;
    if (!ok(one) && !ok(whole)) {
      add(o, 'unit_math', `unitPrice ${up} vs price÷size ${Math.round(one * 100) / 100}${whole ? ` / ÷pack ${Math.round(whole * 100) / 100}` : ''}`);
    }
  }
  if (up > 0 && !(grams > 0) && !(pack > 0)) add(o, 'unit_without_size', `unitPrice ${up} with no sizeValue/packCount`);

  // 3. pack — a count the row prints with certainty must not contradict packCount
  // 23 Dec 2026 (owner's decision): an offer that prints more than one pack size at one price carries a sizeNote
  // from the data («صف مقاسات متعددة...»), and there is no single pack count to check. The data's own note is the
  // key, not a reading of the text: a row with sizeNote states that its quantity is deliberately unknown, so the
  // pack rule steps aside. Every row without the note is checked exactly as before - that is how raneen-kwr-p20/p30
  // were caught on 22 Dec, and the same two rows are still caught after this change.
  const multiSizeNote = typeof o.sizeNote === 'string' && o.sizeNote.includes('مقاسات متعددة');
  const pieces = multiSizeNote ? null : printedCount(o);
  if (pieces) {
    // 16 Dec 2026: a row can print the count INSIDE one pack («٢ عبوة × ٥٦ حفاضة», packCount 2, sizeValue 112).
    // There the printed number is per pack, not the number of packs, and the row's own sizeValue proves it:
    // pieces × packCount must equal sizeValue on a count unit. Without this the guard read panda-p32-3 as
    // «56 pieces vs packCount 2» although 2 × 56 = 112 = sizeValue and 389.95 ÷ 112 = 3.48 = unitPrice.
    // It stays narrow on purpose: a row whose sizeValue is NOT pieces × packCount still fails below.
    const countUnit = ['pcs', 'قطعة', 'قطع', 'حبة', 'عبوة', 'علبة'].includes(su);
    const perPack = pack > 0 && countUnit && sv > 0 && Math.abs(sv - pieces.n * pack) <= 0.01;
    // «N × M ق» prints the pack count itself: when that M is the record's packCount the row says the same thing twice.
    const printedPacks = Number(pieces.packsPrinted) > 0 && Number(pieces.packsPrinted) === pack;
    if (pack > 0 && !perPack && !printedPacks && pieces.n !== pack && pack % pieces.n !== 0) {
      add(o, pieces.sure ? 'pack_mismatch' : 'pack_mismatch_review', `prints ${pieces.n} pieces, packCount ${pack}`);
    }
    if (!(pack > 0)) add(o, pieces.sure ? 'pack_missing' : 'pack_missing_review', `prints ${pieces.n} pieces, packCount empty`);
  }

  // 4. review — a food row with no quantity at all
  if (FOOD.has(o.category) && !(grams > 0) && !(pack > 0) && !String(o.size || '').trim()) {
    review.push({ id: o.id, store: o.store, category: o.category, name: String(o.name || '').slice(0, 80), price: o.price });
  }
}

// What refuses a publish: a printed discount or a per-kg price the row's own numbers contradict, and a certain
// piece count against a packCount that disagrees. Everything else is evidence for the review list.
const BLOCKING = new Set(['badge', 'badge_name', 'unit_math', 'pack_mismatch', 'pack_missing']);
const blocking = flags.filter((f) => BLOCKING.has(f.rule));
const soft = flags.filter((f) => !BLOCKING.has(f.rule));

fs.mkdirSync(CACHE, { recursive: true });
fs.writeFileSync(FLAGS_OUT, JSON.stringify({ generatedAt: new Date().toISOString(), offers: offers.length, blocking, soft }, null, 1));
fs.writeFileSync(REVIEW_OUT, JSON.stringify({
  generatedAt: new Date().toISOString(),
  count: review.length + soft.length,
  foodWithoutQuantity: review.length,
  softFlags: soft.length,
  rows: review,
  flags: soft,
}, null, 1));

if (process.argv.includes('--init-baseline')) {
  const ids = [...new Set(blocking.map((f) => f.id))].sort();
  fs.writeFileSync(BASELINE, JSON.stringify({
    generatedAt: new Date().toISOString(),
    note: 'blocking flags that existed when the guard was introduced; reviewed by the agent and reported to the owner',
    ids,
  }, null, 1));
  console.log('quantity-guard baseline ' + JSON.stringify({ ids: ids.length, blocking: blocking.length, review: review.length + soft.length }));
  process.exit(0);
}

const known = new Set((read(BASELINE, {}) || {}).ids || []);
const fresh = blocking.filter((f) => !known.has(f.id));
const byRule = flags.reduce((acc, f) => { acc[f.rule] = (acc[f.rule] || 0) + 1; return acc; }, {});
const summary = {
  offers: offers.length,
  blocking: blocking.length,
  fresh: fresh.length,
  known: blocking.length - fresh.length,
  byRule,
  review: review.length + soft.length,
};
if (process.argv.includes('--json')) console.log(JSON.stringify(summary));
else {
  console.log('quantity-guard ' + JSON.stringify(summary));
  for (const f of fresh.slice(0, 6)) console.log(`  ${f.id} ${f.rule}: ${f.detail}`);
}
if (fresh.length) {
  console.error(`quantity-guard: publish refused — ${fresh.length} row(s) with a quantity/unit/discount defect (see cache/quantity-flags.json)`);
  process.exit(1);
}
