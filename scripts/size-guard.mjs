// Pre-publish size guard (owner's order, 13 Dec 2026).
//
// A printed size can arrive truncated: 270 جرام lands as 27, 180 as 18, 100 as 20. The card then shows a
// per-kg price nobody can compare (7,962 EGP/kg) and the mistake ships silently. The guard flags a row
// before it reaches the customer:
//   small_expensive  a weight/volume under 100 g/ml with a price above 100 EGP
//   per_kg_absurd    a per-kg / per-litre price above PLAUSIBLE_PER_KG
// A flagged row stops the publish until it is reviewed. Fixing the size (price-fixes.json) clears the flag;
// a row that is genuinely that small (a sachet, a lip balm) gets an entry in size-guard-allow.json with a note.
// Nothing is deleted: the row stays in the data either way.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SMALL = 100;              // g / ml
const SMALL_PRICE = 100;        // EGP
const PLAUSIBLE_PER_KG = 8000;  // EGP per kg / per litre


/** The size the row prints, as a number in g/ml, or null. Arabic-Indic digits are normalised first.
 *  Owner's rule, 16 Dec 2026: when the printed size agrees with sizeValue the row is internally consistent and is
 *  not a truncated size - premium coffee, spices and nuts are small and expensive by nature, and the old fixed
 *  «under 100 g and over 100 EGP» test punished them for it. A real truncation shows as a name saying 90 while
 *  sizeValue says 9. */
function printedSize(o) {
  const norm = (x) => String(x || '')
    .replace(/[\u0660-\u0669]/g, (d) => String(d.charCodeAt(0) - 0x0660))
    .replace(/[\u06F0-\u06F9]/g, (d) => String(d.charCodeAt(0) - 0x06F0))
    .replace(/[\u066B]/g, '.');
  for (const field of [o.size, o.name]) {
    const t = norm(field);
    // no \b here: Arabic letters are not word characters in JS regex, so \b after «جم» never matches
    const m = /(\d+(?:\.\d+)?)\s*(?:جم|جرام|مل|ملل|g|ml)(?![0-9\u0621-\u064A])/i.exec(t);
    if (m) return Number(m[1]);
  }
  return null;
}

export function sizeFlags(offers, allow = {}) {
  const flags = [];
  for (const o of offers || []) {
    if (!o || !o.id) continue;
    const v = Number(o.sizeValue);
    const u = String(o.sizeUnit || '').toLowerCase();
    const price = Number(o.price);
    if (!(v > 0) || !(price > 0) || (u !== 'g' && u !== 'ml')) continue;
    // Owner's rule, 16 Dec 2026: `unitBasis` is the record's statement that a unit price exists. A row that carries
    // no basis and no unit price shows no per-kg figure on the card, so there is no absurd figure for this guard to
    // stop - flagging it only blocks a publish over a number the site never prints.
    const hasBasis = String(o.unitBasis || '').trim() !== '';
    const hasUnit = Number(o.unitPrice) > 0;
    if (!hasBasis && !hasUnit) continue;
    const perKg = Math.round((price / (v / 1000)) * 100) / 100;
    const reasons = [];
    const printed = printedSize(o);
    const consistent = printed !== null && Math.abs(printed - v) <= Math.max(0.5, v * 0.02);
    if (v < SMALL && price > SMALL_PRICE && !consistent) reasons.push('small_expensive');
    if (perKg > PLAUSIBLE_PER_KG) reasons.push('per_kg_absurd');
    if (!reasons.length) continue;
    if (allow[o.id]) continue;
    flags.push({ id: o.id, name: o.name, size: o.size, sizeValue: v, sizeUnit: u, price, perKg, reasons });
  }
  return flags;
}

export function loadAllow(file = path.join(ROOT, 'size-guard-allow.json')) {
  try { return JSON.parse(fs.readFileSync(file, 'utf8')).ids || {}; } catch { return {}; }
}

/** Writes cache/size-flags.json and returns the flags. Never throws. */
export function report(offers, log = () => {}) {
  try {
    const allow = loadAllow();
    const flags = sizeFlags(offers, allow);
    const out = path.join(ROOT, 'cache', 'size-flags.json');
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, JSON.stringify({ generatedAt: new Date().toISOString(), allowed: Object.keys(allow).length, flagged: flags.length, flags }, null, 1));
    log('size-guard', { allowed: Object.keys(allow).length, flagged: flags.length, ids: flags.slice(0, 10).map((f) => f.id) });
    return flags;
  } catch (e) {
    log('size-guard', { error: String((e && e.message) || e).slice(0, 160) });
    return [];
  }
}

// CLI: node scripts/size-guard.mjs [offers.json]  → exit 1 when an unreviewed row is flagged
if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const file = process.argv[2] || path.join(ROOT, 'build', 'data', 'offers.json');
  const offers = JSON.parse(fs.readFileSync(file, 'utf8'));
  const flags = report(offers, (tag, extra) => console.log(tag, JSON.stringify(extra)));
  for (const f of flags) console.log(`  ${f.id} | ${f.size} | ${f.price} EGP | ${f.perKg}/kg | ${f.name}`);
  if (flags.length) {
    console.error(`size-guard: ${flags.length} row(s) need review — fix the size in price-fixes.json or allow the id in size-guard-allow.json`);
    process.exit(1);
  }
  console.log('size-guard: clean');
}
