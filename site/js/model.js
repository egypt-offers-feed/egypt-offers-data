// Pure data logic (no DOM). Never assumes a field exists.

import { branchesOf } from './geo.js';

const AR_DIACRITICS = /[ؐ-ًؚ-ٰٟۖ-ۭـ]/g;

export function normalizeAr(s) {
  return String(s ?? '')
    .toLowerCase()
    .replace(AR_DIACRITICS, '')
    .replace(/[أإآٱ]/g, 'ا')
    .replace(/ى/g, 'ي')
    .replace(/ة/g, 'ه')
    .replace(/[٠-٩]/g, (d) => String('٠١٢٣٤٥٦٧٨٩'.indexOf(d)))
    // The Arabic decimal separator «٫» (U+066B) must become a dot too: without this «١٦٫٥ جم» normalised to
    // "16٫5 جم" and the compare table's number reader took the last group (5) as the size, printing 1590 ج/كجم
    // next to the card's 481.82 for kazyon-sw-p03-03 (owner's order, 22 Dec 2026: a printed number must be right).
    .replace(/٫/g, '.')
    .replace(/\s+/g, ' ')
    .trim();
}

const AR_INDIC = /[٠-٩٫٬]/;
/** Store sheets sometimes print Arabic-Indic digits inside a name or a date («٢٥٠ مل», «حتى ٧ ديسمبر»).
 *  On screen they read the same way as every price: Latin digits, dot decimal, comma thousands. */
export function latn(s) {
  const t = String(s ?? '');
  if (!AR_INDIC.test(t)) return t;
  return t.replace(/[٠-٩]/g, (d) => String('٠١٢٣٤٥٦٧٨٩'.indexOf(d))).replace(/٫/g, '.').replace(/٬/g, ',');
}

/** Today's date (YYYY-MM-DD) in Cairo time. */
export function todayCairo(now = new Date()) {
  const parts = new Intl.DateTimeFormat('en-CA', {
    timeZone: 'Africa/Cairo', year: 'numeric', month: '2-digit', day: '2-digit',
  }).formatToParts(now);
  const g = (t) => parts.find((p) => p.type === t).value;
  return `${g('year')}-${g('month')}-${g('day')}`;
}

/** The per-unit price as it will be printed: derived from the record's own pack and price when the pack is known,
 *  and dropped entirely when it is not. The data's own unitPrice is only kept when no pack can be read at all. */
/** «34+6 قطعة» is ONE pack of 40 pieces, not a pack of 6: a bonus pack states its total as a sum, so the two numbers
 *  are added before the price is divided (owner's rule, 14 Dec 2026: divide by the whole pack, not by the bonus part).
 *  Only a pack with no weight or volume of its own: «8+2 قطع 80 جم» is a weight row and keeps its per-kilo reading. */
function pieceSum(size, name) {
  const norm = (v) => String(v || '').replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
  // «منشر + ترابيزة مكواة» is two different products in one price, not a pack of identical pieces: no per-piece price.
  if (/[\p{L}]\s*\+\s*[\p{L}]/u.test(String(name || ''))) return null;
  const U = '(?:قطعة|قطعه|قطع|ق|حبة|حبه|علبة|علبه|عبوة|عبوه|كيس|اكياس|لفة|لفه|رول|فتلة|فتله|قرص|كبسولة|كبسوله|شريحة|شريحه|pc|pcs|piece|pieces)';
  const SUM = new RegExp('(\\d+)\\s*\\+\\s*(\\d+)\\s*' + U + '(?![\\p{L}\\p{N}])', 'iu');
  for (const t of [norm(size), norm(name)]) {
    const m = SUM.exec(t);
    if (m) return +m[1] + +m[2];
  }
  return null;
}
// A printed range («٤٨ - ٥٨ جم», «١١٠٠ - ١٢٠٠ جم») is not one size. Owner's rule, 15 Dec 2026: the smallest number
// is the size, and a spread wider than 10% carries no unit price at all, so the page never prints a per-kilo figure
// built from the top of the range (the Crunchy bag read 137.93/kg off 58 g while the card said 48 - 58 g).
const SIZE_RANGE_RE = /(\d+(?:[.,]\d+)?)\s*(?:-|–|—|\/|الي|إلى|الى)\s*(\d+(?:[.,]\d+)?)/;
function rangeReading(text) {
  // The flyer prints Arabic-Indic digits («٤٨ - ٥٨»), so they are read as Latin before the range is measured.
  const raw = String(text || '')
    .replace(/[٠-٩]/g, (d) => String(d.charCodeAt(0) - 0x0660))
    .replace(/[۰-۹]/g, (d) => String(d.charCodeAt(0) - 0x06f0))
    // «٫» (U+066B) is the decimal point on these flyers: left in place, «٢٫٣٥ لتر» reached packUnit as «2٫35 لتر»
    // and the reader took the digits after it (35) as the whole size, so the card printed 4.23 ج/لتر for a 2.35 L
    // bottle (owner's order, 22 Dec 2026).
    .replace(/٫/g, '.');
  // Three or more capacities is a list of variants («40 - 90 - 100 جم»), not a range: no single size, no unit price.
  const CHAIN3 = /\d+(?:[.,]\d+)?(?:\s*(?:-|–|—|\/|الي|إلى|الى)\s*\d+(?:[.,]\d+)?){2,}\s*(?:كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])/;
  if (CHAIN3.test(raw)) return { text: raw, wide: true };
  const m = SIZE_RANGE_RE.exec(raw);
  if (!m) return { text: raw, wide: false };
  const lo = parseFloat(m[1].replace(',', '.'));
  const hi = parseFloat(m[2].replace(',', '.'));
  if (!(lo > 0) || !(hi >= lo)) return { text: raw, wide: false };
  if ((hi - lo) / lo > 0.10) return { text: raw, wide: true };
  return { text: raw.replace(m[0], String(lo)), wide: false };
}

function unitOf(price, size, name, recorded = null, recordedPack = null) {
  const range = rangeReading(size);
  if (range.wide) return { unitPrice: null, unitBasis: '', piecePrice: null };
  const sizeText = range.text;
  // «500 ورقة» is a ream: the 80 g in the name is the paper's g/m2, not the pack's weight, so a per-kilo figure for it
  // is arithmetic on two different things. No unit price (owner's rule: a number that misleads is worse than none).
  if (/\d+\s*(?:ورقة|ورقه|ورق|sheets?)(?![\p{L}\p{N}])/iu.test(`${sizeText} ${String(size || '')}`)) return { unitPrice: null, unitBasis: '', piecePrice: null, estimated: false };
  // «2×300 مل» / «105*12 جم»: the size field is a product, so the total is the multiplication, not one factor of it.
  // The stripped size text keeps only the last number («12 جم»), which priced a 12-pack of 105 g cups as 144 g.
  const prodM = /^\s*(\d+(?:[.,]\d+)?)\s*[x×*]\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\u0621-\u064a])/i.exec(String(size))
    // …but «105 جم × 9+3» is a sum of packs, not a product: a number followed by «+» is not a multiplier.
    || (() => { const m = /^\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)\s*[x×*]\s*(\d+(?:[.,]\d+)?)(?!\s*\+)/i.exec(String(size)); return m ? [m[0], m[3], m[1], m[2]] : null; })();
  const prodTotal = prodM
    ? (parseFloat(String(prodM[1]).replace(',', '.')) * parseFloat(String(prodM[2]).replace(',', '.'))
      * (/^(كجم|كيلو|لتر|kg|l)$/i.test(prodM[3]) ? 1000 : 1))
    : 0;
  // «900+900 جم» / «٨+١ كجم» / «350+200 مل»: both parts carry the same unit, so the pack total is their sum. The card
  // used to price one part only (199.95 for 1.8 kg read as 222.17/kg).
  const twoU = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\p{L}\p{N}])\s*\+\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\p{L}\p{N}])/iu.exec(sizeText);
  // Only two units of the SAME kind add up: «1 كجم + 750 مل» is a mixed bundle, and one per-kilo figure for it is
  // arithmetic on two different things, so it keeps no sum.
  const kindOf = (u) => (/^(كجم|كيلو|جرام|جم|kg|gm|g)$/i.test(u) ? 'kg' : /^(لتر|مل|ملي|l|ml)$/i.test(u) ? 'litre' : '');
  const sameKind = twoU && kindOf(twoU[2]) && kindOf(twoU[2]) === kindOf(twoU[4]);
  // A mixed bundle has no unit price at all, on the card as in the table: «1 كجم + 750 مل» is a powder plus a liquid.
  if (twoU && !sameKind) return { unitPrice: null, unitBasis: '', piecePrice: null, estimated: false };
  const twoUTotal = sameKind
    ? (parseFloat(String(twoU[1]).replace(',', '.')) * (/^(كجم|كيلو|لتر|kg|l)$/i.test(twoU[2]) ? 1000 : 1))
      + (parseFloat(String(twoU[3]).replace(',', '.')) * (/^(كجم|كيلو|لتر|kg|l)$/i.test(twoU[4]) ? 1000 : 1))
    : 0;
  // «900+900 جم» / «٨+١ كجم» / «350+200 مل»: one unit written once at the end covers both numbers, so the total is
  // their sum. The card priced the first number only (199.95 for 1.8 kg read as 222.17/kg).
  const oneU = twoU ? null : /(\d+(?:[.,]\d+)?)\s*\+\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\p{L}\p{N}])/iu.exec(sizeText);
  const oneUTotal = oneU
    ? (parseFloat(String(oneU[1]).replace(',', '.')) + parseFloat(String(oneU[2]).replace(',', '.')))
      * (/^(كجم|كيلو|لتر|kg|l)$/i.test(oneU[3]) ? 1000 : 1)
    : 0;
  const pack = oneUTotal > 0
    ? { kind: /^(لتر|مل|ملي|l|ml)$/i.test(oneU[3]) ? 'litre' : 'kg', total: oneUTotal }
    : twoUTotal > 0
    ? { kind: /^(لتر|مل|ملي|l|ml)$/i.test(twoU[2]) ? 'litre' : 'kg', total: twoUTotal }
    : prodTotal > 0
    ? { kind: /^(لتر|مل|ملي|l|ml)$/i.test(prodM[3]) ? 'litre' : 'kg', total: prodTotal }
    : packUnit(sizeText, name);
  let count = (prodTotal > 0 || twoUTotal > 0 || oneUTotal > 0) ? 1 : packCount(sizeText, name);
  // A caption that adds an A+B pack («8 + 2», «5 + 1») does not state a piece count, and a «N × M قطع» figure inside
  // it is not one either: Oreo «8 + 2 قطع - 8 × 6 قطع» was read as 8 pieces and priced 68.99 / 8. Unless the data
  // records the pack count itself, the row carries no per-piece price (owner's decision, 15 Dec 2026).
  // …and only when the size itself states no count: «6 قطع» beside «1+1 مجانا» is a real six-pack, while the Oreo
  // caption has no size at all and its count came from the A+B line.
  const abCaption = /\d+\s*\+\s*\d+/.test(`${sizeText} ${name}`);
  if (abCaption && !(Number(recordedPack) >= 2) && !(packCount(sizeText, '') > 1)) count = 1;
  // The sum only wins when the figure the record already carries does not contradict it: where the data states a
  // different per-piece price, the row keeps what it had and goes to review instead of publishing a guess.
  // «٥ + ١» with no counter word after it is still a pack sum when the size field states one capacity («500 مل 1+1»,
  // «١٠٥ جم ٣+٩ قطعة»): the number before «+» is a pack, not a gift line.
  // The sum is read even when the size states a weight: «بسكوبت اوريو ٥ + ١ قطع ٤٨ جرام» is six 48 g packs, and the
  // 48 g is one pack's size (owner's decision, 16 Dec 2026: «9+3 يعني 12 عبوة»).
  // A size field that already states a product («105*12 جم», «2×300 مل») carries its own pack count: a sum in the name
  // is not a second multiplier on top of it.
  const sizeIsProduct = /\d+(?:[.,]\d+)?\s*[x×*]\s*\d+(?:[.,]\d+)?\s*(?:كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)/i.test(sizeText)
    || /\d+(?:[.,]\d+)?\s*(?:كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)\s*[x×*]\s*\d+(?!\s*\+)/i.test(sizeText);
  // …and a size field that counts its own pieces («١٢ قطعة», «٢٠ ظرف») is the pack count: the name's sum is not added.
  // The piece word that belongs to the sum itself («٣+٩ قطعة») is not the size's own count, so it is removed first.
  const sizeNoSum = sizeText.replace(/(\d+)\s*\+\s*(\d+)\s*(?:قطعة|قطعه|قطع|ق|ظرف|اظرف|ظروف|علبة|علبه|عبوة|عبوه|كيس|اكياس|حبة|حبه|فتلة|كبسولة|قرص|شريحة|لفة)?/, ' ');
  const sizeCounts = /(\d+)\s*(?:قطعة|قطعه|قطع|ق|ظرف|اظرف|ظروف|علبة|علبه|عبوة|عبوه|كيس|حبة|حبه|فتلة|كبسولة|قرص|شريحة|لفة)(?![\u0621-\u064a])/.test(sizeNoSum);
  const sum = (sizeIsProduct || sizeCounts) ? null : (pieceSum(sizeText, name) || (() => {
    const m = /(\d+)\s*\+\s*(\d+)/.exec(sizeText);
    if (m) {
      const after = sizeText.slice(m.index + m[0].length).trim();
      if (/^[\u0621-\u064a]/.test(after) && !/^(?:قطعة|قطعه|قطع|ق|عبوة|عبوه|كيس|اكياس|زجاجة|زجاجه|علبة|علبه)/.test(after)) return null;
      return +m[1] + +m[2];
    }
    // «٥ + ٥ هدية» / «٤+١ فري»: a bonus written in the name is the same sum, and the gift word is what marks it.
    const lname = String(name || '').replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
    const g = /(\d+)\s*\+\s*(\d+)\s*(?:هدية|هديه|هدايا|مجان|مجانا|مجانية|فري|free)/i.exec(lname);
    return g ? +g[1] + +g[2] : null;
  })());
  // An A+B pack («1 + 2») states no single size: the total is worked out by adding the parts, so the unit price that
  // follows is an estimate and the card marks it «تقديري» (owner's rule, 13 Dec 2026). A printed size is never marked.
  let estimated = false;
  if (sum && sum > 1) {
    // Which reading is right is decided by the figure the record already carries: the sum reading (price over the whole
    // sum x size) or the single reading (price over one size). The old guard compared a piece price with a per-kilo
    // price, so it rejected the sum on every row that carried a recorded figure and 4 of the 13 approved rows kept the
    // old number on the card (owner's report, 16 Dec 2026).
    // The sum wins unless the size field already IS the whole pack: «600 مل» beside «200 ml - 2 + 1 Pieces» is
    // 3 x 200 = 600, so the size is the total and is not multiplied again. The figure the record carries is NOT the
    // arbiter here: on the Oreo rows the recorded figure is the wrong single-pack reading (owner, 16 Dec 2026).
    const partSrc = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\p{L}\p{N}])/iu.exec(name);
    const partVal = partSrc
      ? parseFloat(String(partSrc[1]).replace(',', '.')) * (/^(كجم|كيلو|لتر|kg|l)$/i.test(partSrc[2]) ? 1000 : 1)
      : (pack && pack.total > 0 ? pack.total : 0);
    const wholeBySum = partVal > 0 && pack && pack.total > 0 && Math.abs(pack.total - sum * partVal) / Math.max(1, pack.total) <= 0.02;
    if (!wholeBySum) {
      count = sum;
      // …unless the card prints the whole total too («90 قرص» for 57 + 33): then the figure is read, not estimated.
      estimated = !new RegExp(`(?:^|\\D)${sum}(?:\\D|$)`).test(String(size));
    }
  }
  // The per-piece price is the only unit price the site prints, and only for a pack of more than one piece: the total
  // divided by the number of pieces (owner's rule, 13 Dec 2026). A single piece has no unit price at all.
  // A count that came from adding an A+B caption is a reading, and that reading has been wrong: it states no per-piece
  // price until a printed total confirms it (owner's decision, 15 Dec 2026). A count the row prints outright is used.
  // 18 Dec 2026 (owner's approval): two caption shapes the count reader got wrong, fixed where the count is settled.
  //  (1) «3*1 علبة 24 ظرف» - the box multiplier is not the piece count; the printed inner count is (134.90 / 24 = 5.62,
  //      not / 3 = 44.97).  (2) «٨ قطع + ٢ مجانا» - the free pieces are part of what the price buys (104 / 10 = 10.40,
  //      not / 8 = 13). Both fire only when the caption carries the shape, so no other row moves.
  {
    const lat = (v) => String(v || '').replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
    const t = `${lat(sizeText)} ${lat(name)}`;
    const inner = /(\d+)\s*[*x×]\s*1(?!\d)[^\d]{0,14}(\d+)\s*(?:ظرف|اظرف|ظروف|كيس|اكياس|قطعة|قطعه|قطع|ق|علبة|علبه|عبوة|عبوه|حبة|حبه|كبسولة|قرص)(?![\u0621-\u064a])/.exec(t);
    const free = /(\d+)\s*(?:قطعة|قطعه|قطع|ق|علبة|علبه|عبوة|عبوه|كيس)?\s*\+\s*(\d+)\s*(?:قطعة|قطعه|قطع|ق)?\s*(?:هدية|هديه|هدايا|مجان|مجانا|مجاناً|مجانية|فري|free)/i.exec(t);
    if (inner && +inner[2] > 1) { count = +inner[2]; estimated = false; }
    // the free pieces are added only when the count is still the BASE of that caption: where the existing sum logic
    // already counted them (5+1 read as 6) adding again would double the gift, and that would move 43 healthy rows.
    else if (free && count > 1 && +free[1] === count) { count += +free[2]; estimated = false; }
  }
  const piecePrice = count > 1 && price > 0 && !estimated ? Math.round((price / count) * 100) / 100 : null;
  if (!pack || !(price > 0)) return { unitPrice: null, unitBasis: '', piecePrice, estimated };
  // A size field that states one weight or volume while the NAME adds the piece count («١ كجم … ٢٠ قطعة») is the
  // whole pack, not that weight per piece: the record's own unit price decides, and only when it names the whole-pack
  // reading (within 2%) does the count drop to one. No recorded figure means no change, so this can only correct a row
  // the data already contradicts (owner's report, 16 Dec 2026: 124.95 for 1 kg read as 6.25/kg).
  {
    const rec = Number(recorded);
    const statesOne = /\d+(?:[.,]\d+)?\s*(?:كجم|كيلو|جرام|جم|لتر|مل|ملي)(?![\u0621-\u064a])/.test(sizeText);
    if (rec > 0 && count > 1 && statesOne && !sum) {
      const perWhole = price / (pack.total / 1000);
      const perEach = price / ((pack.total * count) / 1000);
      const dWhole = Math.abs(perWhole - rec) / rec, dEach = Math.abs(perEach - rec) / rec;
      if (dWhole < 0.02 && dWhole < dEach) count = 1;
    }
  }
  const total = pack.total * (Number.isFinite(count) && count > 0 ? count : 1);
  if (!(total > 0)) return { unitPrice: null, unitBasis: '', piecePrice, estimated };
  // A pack under 10 g/ml carries no per-unit price (owner's rule, 13 Dec 2026): 4 g of mastic at 23 500/kg is
  // arithmetic, not information, and the compare table would rank it against real packs.
  if (total < 10) return { unitPrice: null, unitBasis: '', piecePrice, estimated };
  // the basis is written the way the feed writes it («كجم» / «لتر»), so every label that reads unitBasis keeps working
  return { unitPrice: Math.round((price / (total / 1000)) * 100) / 100, unitBasis: pack.kind === 'kg' ? 'كجم' : 'لتر', piecePrice, estimated };
}
/** The unit a per-unit price is quoted in, and the value that goes with it.
 *  The pack is the truth: when the record's own size states one pack ("480 جم", "12 × 600 مل") the price per unit is
 *  price / total, and the unit is that pack's unit. When the size field is empty the name is read instead. A size that
 *  lists two different quantities («1.5 لتر / 600 مل») or carries no weight/volume at all gives no basis: the figure is
 *  then dropped rather than printed bare (owner's rule, 12 Dec 2026: never show a computed figure without what it is). */
function packUnit(size, name) {
  const clean = (v) => String(v || '').replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
  const UNIT = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي)(?![\u0621-\u064a])/g;
  const tokens = (t) => [...t.matchAll(UNIT)];
  let hits = tokens(clean(size));
  if (!hits.length) hits = tokens(clean(name));
  if (!hits.length) return null;
  const kinds = new Set(hits.map((h) => (/^(كجم|كيلو|جرام|جم)$/.test(h[2]) ? 'kg' : 'litre')));
  if (kinds.size !== 1) return null; // a weight and a volume together: no single basis
  const distinct = new Set(hits.map((h) => parseFloat(String(h[1]).replace(',', '.')) + h[2]));
  if (distinct.size > 1) return null; // two different quantities: a variant or a carton, not one pack
  const kind = kinds.has('kg') ? 'kg' : 'litre';
  const n = parseFloat(String(hits[0][1]).replace(',', '.'));
  const per = /^(كجم|كيلو|جرام|جم)$/.test(hits[0][2]) ? (n * (/^(كجم|كيلو)$/.test(hits[0][2]) ? 1000 : 1)) : (n * (/^لتر$/.test(hits[0][2]) ? 1000 : 1));
  return { kind, total: per }; // total in g or ml
}
/** The pack count when the size field states "N × ..." (12 × 600 مل): the count is the first number. */
function packCount(size, name) {
  const norm = (v) => String(v || '').replace(/[٠-٩]/g, (d) => '٠١٢٣٤٥٦٧٨٩'.indexOf(d));
  // "4 × 1.4 لتر" (count first) and "1 لتر × 4" (count last) are both a carton; the name carries it when the size does not.
  const U = '(?:كجم|كيلو|جرام|جم|لتر|مل|ملي|قطعة|قطعه|قطع|ق|حبة|حبه|علبة|عبوة|كيس|منديل|مكعب|مكعبات)';
  const W = '(?:كجم|كيلو|جرام|جم|لتر|مل|ملي)';
  const AHEAD = new RegExp(`(\\d+)\\s*[x×*]\\s*\\d+(?:[.,]\\d+)?\\s*${U}`);
  // «١٢ كوب × ٨٥ جم», «٢٤ ظرف × ١٠ جم»: a counter word sits between the pack count and the ×. The number after the ×
  // has to carry a weight or a volume, so «٥٠٠ منديل × ٦ قطع» (a size, then a pack count) keeps its own reading, and
  // «٨٢ جم × ١٢ ق» (size first) is left to BEHIND. Without this the count read 1 and the page printed
  // «سعر الكيلو: 999.4» for 12 cups of 85 g at 84.95 (supervisor's report, 16 Dec 2026).
  const AHEAD_CNT = new RegExp(`(\\d+)\\s*(?!\\s*${W}(?![\\u0621-\\u064a]))(?:[\\u0621-\\u064a]+\\s*)?[x×*]\\s*\\d+(?:[.,]\\d+)?\\s*${W}`);
  // The number after the × is a count only when no weight or volume follows it: «4 قطع × 100 جرام» is four packs of
  // 100 g (BEHIND read the 100 and priced 67 / 10 kg = 6.7), while «٨٢ جم × ١٢ ق» is twelve pieces.
  const BEHIND = new RegExp(`\\d+(?:[.,]\\d+)?\\s*${U}\\s*[x×*]\\s*(\\d+)(?!\\d)(?!\\s*(?:${W})(?![\\u0621-\\u064a]))`);
  // "٢ قطعة" / "3 قطع" (no ×) is a piece count too, and the dual "قطعتين" means two.
  const PIECES = /(\d+)\s*(?:قطعة|قطعه|قطع|حبة|حبه|علبة|علبه|عبوة|كيس|ظرف|اظرف|ظروف|فتلة|كبسولة|كبسوله|قرص|شريحة|شريحه|لفة|لفه|اكياس|زجاجة|زجاجه)(?![\u0621-\u064A])/g;
  // «8 + 2 قطع» is an A+B offer, not a count of two: the number right after the plus belongs to the offer, so the
  // scan skips it and keeps looking (Oreo «8+2 قطع 80جم» was priced 139.95 / 2 = 69.97 instead of 14.0).
  const piecesCount = (text) => {
    PIECES.lastIndex = 0;
    let m;
    while ((m = PIECES.exec(text))) {
      if (/\+\s*$/.test(text.slice(Math.max(0, m.index - 3), m.index))) continue;
      if (+m[1] > 1) return +m[1];
    }
    return 0;
  };

  const DUAL = /(?:قطعتين|قطعتان|حبتين|حبتان|علبتين|علبتان|عبوتين|كيسين)(?![\u0621-\u064A])/;
  // English pack wording from a store catalogue («Pack of 6», «6 Pack»): the same rule as «٦ قطع».
  // «Pack of 9» is read before «105 - Pack»: the second form matched the weight and priced 97.95 / 105 = 0.93.
  const PACK_OF = /pack\s+of\s*(\d+)/i;
  const PACK_N = /(\d+)\s*-?\s*pack\b/i;
  const SUM = /(\d+)\s*\+\s*(\d+)/;
  const MEASURE = 'cm|mm|gb|tb|mb|kb|ml|kg|w|v|a|mah|hz|watt|volt|amp|inch|in|سم|مم|متر|مل|لتر|جم|جرام|كجم|كيلو|كيلوجرام|جيجا|ميجا|تيرا|واط|كيلوواط|فولت|امبير|أمبير|مللي|بوصة|بوصه|إنش|انش|هرتز|لومن|مقاس';
  const MEASURE_RE = new RegExp('^\\s*(?:' + MEASURE + ')(?=\\s|$|[^\\p{L}\\p{N}])', 'iu');
  const sizeText = norm(size);
  // «3 × 80 قطعة» / «٢ عبوة × ٥٦ حفاضة» / «16*3 قطعة»: two counts multiplied are the piece total (240, 112, 48). The word
  // between the number and the × has to be a PACK word, never a measure, or «105 جم × 12 قطعة» would read 1260 pieces.
  const PP_U = 'قطعة|قطعه|قطع|ق|حفاضة|حفاضه|منديل|كيس|اكياس|عبوة|عبوه|pc|pcs|piece|pieces';
  const PP_P = 'عبوة|عبوه|كيس|اكياس|علبة|علبه|رول|لفة|لفه|باكدج|pack|packs';
  const ppM = new RegExp(`(\\d+)\\s*(?:${PP_P})\\s*[x×*]\\s*(\\d+)\\s*(?:${PP_U})(?![\\u0621-\\u064a])`).exec(sizeText)
    || new RegExp(`(\\d+)\\s*[x×*]\\s*(\\d+)\\s*(?:${PP_U})(?![\\u0621-\\u064a])`).exec(sizeText);
  if (ppM) {
    const tot = +ppM[1] * +ppM[2];
    if (tot > 1 && tot <= 10000) return tot;
  }
  for (const t of [sizeText, norm(name)]) {
    // The counter-word form is read from the size field only: a caption in the name («بيف برجر ٨ قطع × ٥٠ جم») beside
    // a size that already states the total («400 جم») would multiply the total by the pack count a second time.
    const a = AHEAD.exec(t) || (t === sizeText ? AHEAD_CNT.exec(t) : null);
    if (a) return +a[1];
    // «٩ + ٣» / «٣+٩» is one pack of twelve: a bonus pack states its total as a sum, and group.js has always read it
    // that way (owner's decision, 16 Dec 2026: «9+3 يعني 12 عبوة»). A sum whose unit is a measure («٣٠ + ٣٥ سم»,
    // «٦٥ + ٢٠ واط») is not a pack count, so the token after the sum decides.
    const sm = SUM.exec(t);
    if (sm && !MEASURE_RE.test(t.slice(sm.index + sm[0].length)) && (+sm[1] + +sm[2]) > 1) {
      // The size field sometimes states the WHOLE pack already («600 مل» beside «200 ml - 2 + 1 Pieces»): the sum is
      // the count of what the size describes, not a second multiplier. When the size equals sum x one part (within
      // 2%), the size stays one pack (owner's report, 16 Dec 2026: two Dettol rows went from 541.4 to 180.5).
      const parts = sizeText.match(/(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي)(?![\u0621-\u064a])/);
      const sizeNum = parts ? parseFloat(String(parts[1]).replace(',', '.')) : null;
      const partM = /(\d+(?:[.,]\d+)?)\s*(ml|كجم|كيلو|جرام|جم|لتر|مل|ملي)(?![\u0621-\u064a])/i.exec(String(name || ''));
      const partNum = partM ? parseFloat(String(partM[1]).replace(',', '.')) * (/^(كجم|كيلو|لتر)$/.test(partM[2]) ? 1000 : 1) : null;
      const whole = sizeNum !== null && partNum !== null && Math.abs(sizeNum - (+sm[1] + +sm[2]) * (partNum / (/^(كجم|كيلو|جرام|جم)$/.test(parts[2]) ? 1 : 1))) / Math.max(1, sizeNum) <= 0.02;
      if (!whole) return +sm[1] + +sm[2];
    }
    const b = BEHIND.exec(t);
    if (b) return +b[1];
    const c = piecesCount(t);
    if (c > 1) return c;
    const po = PACK_OF.exec(t);
    if (po) {
      let k = +po[1];
      // «Pack of 9+3» is twelve packs, not nine: the figure after the plus belongs to the offer.
      const plus = /^\s*\+\s*(\d+)/.exec(t.slice(po.index + po[0].length));
      if (plus) k += +plus[1];
      if (k > 1) return k;
    }
    const pn = PACK_N.exec(t);
    if (pn && +pn[1] > 1) return +pn[1];
    if (DUAL.test(t)) return 2;
  }
  return 1;
}
/** A pack of more than one piece is the only place a unit price is shown (owner's rule, 13 Dec 2026): one bottle of
 *  perfume or oil is its own unit, and a per-litre figure for it is a number nobody asked for. */
export function isMultipack(size, name) {
  if (packCount(size, name) > 1) return true;
  // a bonus pack written as a sum («10+2 رول») is a pack of 12: it carries a per-piece price like any other multipack
  return !packUnit(size, name) && (pieceSum(size, name) || 0) > 1;
}
const isDate = (s) => typeof s === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(s);
const num = (v) => (typeof v === 'number' && Number.isFinite(v) ? v : null);
const str = (v) => (typeof v === 'string' ? v : '');

export function isExpired(offer, today) {
  return isDate(offer.endDate) && offer.endDate < today;
}

/** An offer whose start date is still ahead is not live yet: its price is not valid today, so it is not shown.
 *  (Owner's report, 12 Dec: a 13 Dec offer was on the site on the 12th.) */
export function isUpcoming(offer, today) {
  return isDate(offer.startDate) && offer.startDate > today;
}

export function isClothing(raw) {
  return raw.section === 'clothes' || raw.category === 'ملابس';
}

// Cosmetics / personal care ("الصحة والجمال"). Sub-section is decided from the product words, so the
// section's own filter only lists sub-sections that really have offers.
const w = (...a) => new Set(a.map(normalizeAr));
const SUBS = [
  ['hair', w('شامبو', 'بلسم', 'صانسيلك', 'سانسيلك', 'بانتين', 'كلير', 'ماسك')],
  ['oral', w('معجون', 'فرشاه', 'كولجيت', 'سيجنال', 'كلوزاب')],
  ['deo', w('ديودورانت', 'مزيل', 'كولونيا', 'عطر', 'ريكسونا', 'اكس', 'سبراي')],
  ['shave', w('شفرات', 'جيليت', 'حلاقه')],
  ['feminine', w('الويز', 'اولويز', 'مولبد', 'كوتيكس', 'فوط', 'فوطه', 'نسائيه')],
  ['skin', w('غسول', 'لوشن', 'كريم', 'مرطب', 'صابون', 'فازلين', 'نيفيا', 'دوف', 'لوكس', 'جارنييه', 'جل')],
];
const COSM_BLOCK_CATS = new Set(['مشروبات', 'لحوم ودواجن وأسماك', 'معلبات وعطارة', 'زيوت وسمن', 'الألبان والأجبان', 'مكرونة وأرز ودقيق', 'المجمدات والخضار']);
const COSM_BLOCK_WORDS = w('مطبخ', 'اطباق', 'غسيل', 'ويفر', 'بسكويت', 'كيك', 'شوكولاته', 'ايس', 'محشو', 'بيتزا', 'سفره', 'رول', 'ملابس', 'معطر', 'مسحوق', 'تواليت', 'مناديل', 'بقع', 'شيبس', 'ليمون', 'كلوركس', 'فيري', 'جلاسير');
const WEAK = new Set(['كريم', 'جل', 'سبراي', 'اكس', 'كلير', 'ماسك'].map(normalizeAr));

/** Returns a cosmetics sub-section key, or null if the offer is not cosmetics. */
export function cosmeticSub(offer) {
  if (offer.isClothing) return null;
  const words = normalizeAr(offer.name).split(' ');
  const inCare = offer.category === 'العناية الشخصية';
  if (words.some((x) => ['شيبس', 'بقع', 'كلوركس'].map(normalizeAr).includes(x))) return null;
  if (!inCare) {
    if (COSM_BLOCK_CATS.has(offer.category)) return null;
    if (words.some((x) => COSM_BLOCK_WORDS.has(x))) {
      // pads/feminine care live in the "tissues" category and mention فوط: keep those only
      if (!words.some((x) => ['الويز', 'اولويز', 'مولبد', 'كوتيكس'].map(normalizeAr).includes(x))) return null;
    }
  }
  for (const [key, set] of SUBS) {
    let hit = words.filter((x) => set.has(x));
    if (key === 'deo' && !words.some((x) => x === 'عرق' || x === 'رايحه' || x === 'رائحه' || x === 'رائحة')) hit = hit.filter((x) => x !== 'مزيل');
    if (!hit.length) continue;
    if (!inCare && hit.every((x) => WEAK.has(x))) {
      if (!/(نيفيا|ديتول|فازلين|لوكس|دوف|بانتين|جارنييه|ريكسونا)/.test(normalizeAr(offer.name))) continue;
    }
    return key;
  }
  return inCare ? 'other' : null;
}
export function isCosmetic(offer) { return cosmeticSub(offer) !== null; }

/** Returns a safe normalized offer, or null if unusable. */
/** Owner's rule, 16 Dec 2026: `unitBasis` is the record's own statement that a unit price exists. When it is empty
 *  the record says «no unit price» and no view may invent one from the size. This one test is the rule; every view
 *  imports it, so the card, the offer page and the comparison cannot drift apart again (16 Dec 2026: the gate lived
 *  in cleanOffer only, and the offer page kept printing «2,986/كجم» for a 72 g popcorn row). */
export function canShowUnit(raw) {
  return !!String((raw && raw.unitBasis) || '').trim();
}

export function cleanOffer(raw) {
  if (!raw || typeof raw !== 'object') return null;
  const price = num(raw.price);
  const id = str(raw.id);
  const name = latn(str(raw.name)).trim();
  if (!id || !name || price === null || price <= 0) return null;
  const oldPrice = num(raw.oldPrice);
  // A printed old price is shown even when it is lower than the price: some flyers print the two numbers the
  // other way round (a price that went up), and the card has to match the paper. A discount, though, is only a
  // discount when the old price is higher, so saving and discount stay at zero otherwise.
  const hasOld = oldPrice !== null && oldPrice > 0;
  const isDiscount = hasOld && oldPrice > price;
  const unitPrice = num(raw.unitPrice);
  // 15 Dec 2026: the flyer prints some sizes with a bare «ك» («1 ك», «٢ ك») and the size parser cannot read a weight
  // from it, so the card printed «سعر الكيلو: —» while the offer page printed the feed's own per-kg figure. When the
  // record carries a machine size, that is the same number in both places.
  // Owner's rule, 16 Dec 2026: `unitBasis` is the record's own statement that a unit price exists. When it is empty
  // the record says «no unit price», and the card must not invent one from the size - a null in the data is a
  // decision, not a gap to fill. This is what kept recomputing «24995/لتر» for a 10 ml cosmetic and «47.5/لتر» for
  // an agenda whose size read «2 لون».
  const hasUnitBasis = canShowUnit(raw);
  const computedUnit = hasUnitBasis ? unitOf(price, str(raw.size), str(raw.name), unitPrice, raw.packCount) : { unitPrice: null, unitBasis: '', piecePrice: null };
  // Only when the printed text carries no weight or volume at all: a size that does state one keeps its own reading,
  // so this never overrides a figure the page already worked out.
  const sizeRange = rangeReading(str(raw.size));
  // A wide range states no unit price, and the machine size must not fill the gap with a figure off one end of it.
  const printedUnit = sizeRange.wide || /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي)/.test(str(raw.size) + ' ' + str(raw.name));
  const machineUnit = (() => {
    const v = num(raw.sizeValue);
    const u = String(raw.sizeUnit || '').toLowerCase();
    if (!hasUnitBasis) return null;
    if (printedUnit) return null;
    if (!(v > 0) || !(price > 0) || v < 10 || (u !== 'g' && u !== 'ml')) return null;
    return { unitPrice: Math.round((price / (v / 1000)) * 100) / 100, unitBasis: u === 'g' ? 'كجم' : 'لتر' };
  })();
  const unitOut = computedUnit.unitPrice > 0 ? computedUnit : (machineUnit ? { ...computedUnit, ...machineUnit } : computedUnit);
  // Owner's rule, 17 Dec 2026: with no machine size (sizeValue empty) there is nothing to divide by, so the card shows
  // «—» instead of a figure read out of the size text. That reading is what printed «1» where the pack held «2»
  // (the honey row). The per-piece figure below is a different sum and keeps its own path.
  const noMachineSize = !(num(raw.sizeValue) > 0);
  if (noMachineSize) { unitOut.unitPrice = null; unitOut.unitBasis = ''; }
  // A pack count recorded in the data is a printed fact: the per-piece price is the price divided by it (owner's rule,
  // 13 Dec 2026), even when the caption's wording («6 لفة + 3 لفة») is not one the parser knows.
  const recordedPack = Number(raw.packCount);
  // A pack count the data states is the store's own fact and is used. One WE read out of an A+B caption is a reading,
  // and the reader has been wrong («6 rolls» + «5+1» read as 6+5): it states no per-piece price until a printed total
  // confirms it (owner's decision, 15 Dec 2026, temporary until he rules on the estimate).
  const packTrusted = recordedPack >= 2 && raw.packCountEst !== true;
  // Per-piece on a multi-pack with a gram/ml size (was an open defect 15 Dec 2026, verified FIXED 18 Dec 2026):
  // the per-piece line used to come out wrong by ~100x on a row whose size is a volume/weight total («700*3 جم»,
  // «2 Pack 150 + 150 ml») - cfx-p07-1-2 printed «0.1 ج.م» instead of 9.7. Measured again on the live data: of the 97
  // rows that carry a gram/ml size and packCount>1, 95 print exactly price/packCount (cfx-p07-1-2 now prints 9.75 =
  // 38.99/4), and the 2 that differ come from a printed per-piece figure, not from this maths. Do not reopen this from
  // the old note: re-measure first. The remaining known case is a caption that adds free pieces («8 قطع + 2 مجانا»)
  // where the divisor stays the printed 8; on 18 Dec 2026 that was 1 row of 56 free/gift captions (fathalla-c44f0892).
  // 18 Dec 2026 (owner's approval): the record's OWN per-piece figure is shown when it VERIFIES - stored x pieces must
  // return the price within 2%. A blanket "stored wins" would break 10 rows whose stored figure is the wrong one, so
  // the figure is checked before it is shown; when the check fails the reading computed above is used, and when
  // neither side verifies the row goes to reports/piece-price-review.json for a person (7 rows on 18 Dec 2026).
  const storedPiece = Number(raw.unitPrice);
  const piecesFor = Number(raw.packCount) > 1 ? Number(raw.packCount)
    : (String(raw.sizeUnit || '').toLowerCase() === 'pcs' && Number(raw.sizeValue) > 0 ? Number(raw.sizeValue) : null);
  // Scope, owner's approval 18 Dec 2026: this replaces a figure the card ALREADY prints, it does not start printing new
  // ones. Letting it fill empty rows too would add a per-piece figure to 196 more rows (all of which verify), and that
  // is a visible change the owner has not asked for - it is measured and reported instead.
  const computedPiece = unitOut.piecePrice !== null && unitOut.piecePrice !== undefined ? Number(unitOut.piecePrice) : null;
  const verifiedStored = computedPiece !== null && String(raw.unitBasis || '') === 'قطعة' && storedPiece > 0 && piecesFor > 1 && price > 0
    && Math.abs(storedPiece * piecesFor - price) / price <= 0.02
    ? Math.round(storedPiece * 100) / 100 : null;
  // A row the piece-price guard quarantined prints no per-piece figure: the count and the card disagreed and the row
  // goes to review instead of publishing a number nobody verified (same pattern as unitQuarantined).
  const pieceOut = raw.pieceQuarantined ? null : verifiedStored !== null
    ? verifiedStored
    : (unitOut.piecePrice !== null && unitOut.piecePrice !== undefined
      ? unitOut.piecePrice
      : (packTrusted && price > 0 ? Math.round((price / recordedPack) * 100) / 100 : null));
  const o = {
    id,
    store: str(raw.store),
    name,
    nameNorm: normalizeAr(name),
    keywords: str(raw.keywords),
    price,
    oldPrice: hasOld ? oldPrice : null,
    // the discount the magazine itself prints on the cell, when it is known and differs from the two prices
    printedDiscount: Number.isFinite(num(raw.printedDiscount)) ? Math.round(num(raw.printedDiscount)) : null,
    // the offer's own note from the flyer (e.g. 'available only in these branches'), shown as text, never guessed
    promoNote: str(raw.promoNote),
    // The flyer's own condition («حتى نفاد الكمية») and its branch note («فروع القاهرة وشبين الكوم») travel with the
    // date on the offer page (owner's decision, 19 Dec 2026). Both are printed as the data has them, and an empty one
    // stays empty: royal house's 572 rows print no condition, so the site invents none.
    availabilityNote: str(raw.availabilityNote),
    branchNote: str(raw.branchNote),
    saving: isDiscount ? round2(oldPrice - price) : 0,
    discount: isDiscount ? Math.round(((oldPrice - price) / oldPrice) * 100) : 0,
    startDate: isDate(raw.startDate) ? raw.startDate : '',
    endDate: isDate(raw.endDate) ? raw.endDate : '',
    dateText: latn(str(raw.dateText)),
    endType: str(raw.endType),
    // A typo in a category name is fixed here, not in the data (owner's order, 17 Dec 2026: «منطفات» تتصلح آليًا):
    // the app reads every spelling the shops print and shows the one approved name.
    category: fixCategory(str(raw.category)) || 'عروض متنوعة',
    size: latn(str(raw.size)),
    ...unitOut,
    // The figure the record itself carries wins over the one recomputed here: the recompute multiplies the pack
    // size by the piece count, which is wrong when the size field already states the WHOLE pack («1 كجم 25 قطعة»
    // came out as 11.60/kg instead of 289.95/kg, owner's report 14 Dec 2026). Only when the record has no unit
    // price is the computed one used.
    // One source for the unit price (owner's rule, 15 Dec 2026): the figure worked out from the size and the price.
    // The feed's own unitPrice is a fallback only when the row has no size to compute from - it contradicted the pack
    // in 3 of 296 compare rows (a «12 × 600 مل» carton carried the price itself as its per-litre figure).
    unitPrice: (hasUnitBasis && !noMachineSize) ? (unitOut.unitPrice > 0 ? unitOut.unitPrice : (Number.isFinite(unitPrice) && unitPrice > 0 ? unitPrice : unitOut.unitPrice)) : null,
    unitBasis: (hasUnitBasis && !noMachineSize) ? (unitOut.unitPrice > 0 ? unitOut.unitBasis : (str(raw.unitBasis) || unitOut.unitBasis)) : '',
    // Whether a unit price may be printed at all: only for a carton or a multi-piece pack.
    unitShown: raw.unitShown === true || isMultipack(str(raw.size), str(raw.name)) || recordedPack >= 2,
    // «تقديري»: the unit price was worked out from an A+B pack, not printed on the card (owner's choice, 13 Dec 2026)
    unitEst: raw.unitEst === true || unitOut.estimated === true,
    // The printed size is a range wider than 10%: no unit price exists for this row, and the page says so in words
    // instead of a dash (owner's wording, 15 Dec 2026).
    unitRangeWide: sizeRange.wide === true,
    piecePrice: pieceOut,
    pricePerPiece: num(raw.pricePerPiece),
    // 'pack' when the figure the card prints is the price of a pack, not of one piece (owner's decision 18 Dec 2026:
    // the tissue rows print a correct number under the wrong label). Set by piece-price-guard.mjs.
    pieceLabel: raw.pieceLabel === 'pack' ? 'pack' : 'piece',
    productKey: str(raw.productKey),
    unitType: str(raw.unitType),
    sizeValue: num(raw.sizeValue),
    sizeUnit: str(raw.sizeUnit),
    alsoAt: Array.isArray(raw.alsoAt)
      ? raw.alsoAt.filter((a) => a && typeof a === 'object' && str(a.store) && num(a.price) !== null)
          .map((a) => ({ store: str(a.store), price: a.price, size: latn(str(a.size)), id: str(a.id) }))
      : [],
    srcUrl: str(raw.srcUrl),
    srcWeb: str(raw.srcWeb),
    srcKind: str(raw.srcKind),
    srcBox: Array.isArray(raw.srcBox) && raw.srcBox.length === 4 && raw.srcBox.every((n) => typeof n === 'number' && n >= 0 && n <= 100) ? raw.srcBox : null,
    printedPct: printedPct(raw),
    srcPage: str(raw.srcPage),
    flyerFile: str(raw.flyerFile),
    // the edition slug (lulu-seasonal, kz-smash, kheir-zaman/year-end-savings-december) names the catalog page a card links to
    flyer: str(raw.flyer) || str(raw.editionSlug),
    pageNo: Number.isInteger(raw.pageNo) && raw.pageNo > 0 ? raw.pageNo : null,
    url: str(raw.url),
    imgSheet: str(raw.imgSheet),
    imgCol: Number.isInteger(raw.imgCol) ? raw.imgCol : null,
    imgRow: Number.isInteger(raw.imgRow) ? raw.imgRow : null,
    isClothing: isClothing(raw),
  };
  // A discount needs a previous price to be a discount. With no usable old price nothing is shown, even when the
  // flyer prints a percent: the card then says the previous price is unavailable instead.
  o.discountShown = hasOld ? (o.printedPct !== null ? o.printedPct : o.discount) : 0;
  o.dated = o.endDate !== '';
  o.hasSource = !!(o.srcUrl || o.srcWeb || o.flyerFile || o.srcPage || o.url);
  o.isCosmetic = false; o.cosmSub = cosmeticSub(o);
  o.isCosmetic = o.cosmSub !== null;
  return o;
}

// The data side may print the flyer's own percent; field name is not final, so accept likely names.
const PCT_KEYS = ['printedPct', 'pctPrinted', 'printedPercent', 'discountPct', 'percent', 'pct'];
function printedPct(raw) {
  for (const k of PCT_KEYS) { const v = raw[k]; if (typeof v === 'number' && v > 0 && v < 100) return Math.round(v); }
  return null;
}
const round2 = (n) => Math.round(n * 100) / 100;

/** Validate a whole feed. Throws if it does not look like the offers feed. */
export function parseFeed(json) {
  if (!Array.isArray(json) || json.length === 0) throw new Error('feed-not-array');
  const offers = [];
  for (const r of json) {
    const c = cleanOffer(r);
    if (c) offers.push(c);
  }
  if (offers.length < json.length * 0.5) throw new Error('feed-mostly-invalid');
  return offers;
}

/** Split into live groceries / clothing / expired count. */
// Category spellings the shops print that are not the approved name. One list, one place: the card, the filter strip
// and the compare page all read the category from here, so a fix cannot land on one view only.
const CATEGORY_FIX = {
  'منطفات': 'منظفات', 'منطفات المنزل': 'منظفات المنزل', 'منطفات منزلية': 'منظفات المنزل',
  'منظفات منزلية': 'منظفات المنزل', 'الألبان والأجبان': 'ألبان وأجبان', 'ألبان والجبان': 'ألبان وأجبان',
  'البان واجبان': 'ألبان وأجبان',
};
// Two names for one shelf split the same products across two filters: a customer browsing «منظفات» (106 rows) never
// saw the 357 in «منظفات المنزل» (owner's decision, 19 Dec 2026: merge the small name into the big one). The data keeps
// its own names; the site shows one shelf, so every view, the filter and the counts agree.
const CATEGORY_MERGE = {
  'منظفات': 'منظفات المنزل',
  'لحوم': 'لحوم ودواجن وأسماك',
  'لحوم ودواجن': 'لحوم ودواجن وأسماك',
  'زيوت': 'زيوت وسمن',
  'خضروات وفواكه': 'خضار وفاكهة',
};
export function fixCategory(cat) {
  const c = String(cat || '').trim();
  const fixed = CATEGORY_FIX[c] || c;
  return CATEGORY_MERGE[fixed] || fixed;
}

export function splitOffers(offers, today) {
  const live = []; const clothing = []; let expired = 0; let upcoming = 0;
  for (const o of offers) {
    if (isExpired(o, today)) { expired++; continue; }
    if (isUpcoming(o, today)) { upcoming++; continue; }
    (o.isClothing ? clothing : live).push(o);
  }
  return { groceries: live, clothing, expired, upcoming };
}

export function expiryLabel(o) {
  if (o.endType === 'until_stock') return o.endDate ? `until-stock:${o.endDate}` : 'until-stock';
  if (o.endType === 'daily') return 'daily';
  if (o.endDate) return `until:${o.endDate}`;
  return 'unknown';
}

export function uniqueSorted(values) {
  return [...new Set(values.filter(Boolean))].sort((a, b) => a.localeCompare(b, 'ar'));
}

export function indexById(offers) {
  const m = new Map();
  for (const o of offers) m.set(o.id, o);
  return m;
}

/** stores.json -> Map(name -> info). Missing/null stay null. Never guesses. */
/** Branch details for the store info block: only fields present are kept; a branch with nothing to show is dropped. */
function branchInfo(s) {
  const txt = (v) => (typeof v === 'string' && v.trim() ? v.trim() : null);
  if (!Array.isArray(s.branchList)) return [];
  const out = [];
  for (const b of s.branchList) {
    if (!b || typeof b !== 'object') continue;
    // lat/lng are carried through as well: the branch card builds a map link from them when the store prints no maps
    // URL of its own (26 branches carry coordinates today). The nearby feature never read this list - it reads the raw
    // branchList through geo.branchesOf - so this changes no distance and no ordering.
    const lat = Number(b.lat ?? b.latitude);
    const lng = Number(b.lng ?? b.lon ?? b.longitude);
    const r = { name: txt(b.name), address: txt(b.address), mapsUrl: safeHttpUrl(b.mapsUrl), phone: txt(b.phone), deliveryPhone: txt(b.deliveryPhone),
      // city is carried through: branchCity() reads it first and only guesses from the address when the data has
      // none. Dropping it here made «محرم بك / شارع المنشية» (Alexandria) print under Giza, because «Mansha»
      // matched the Giza pattern (data agent's diagnosis, 17 Dec 2026)
      city: txt(b.city),
      lat: Number.isFinite(lat) ? lat : null, lng: Number.isFinite(lng) ? lng : null };
    if (r.name || r.address || r.mapsUrl || r.phone || r.deliveryPhone) out.push(r);
  }
  return out;
}

export function parseStores(json) {
  const map = new Map();
  const list = json && Array.isArray(json.stores) ? json.stores : [];
  for (const s of list) {
    if (!s || typeof s.store !== 'string') continue;
    map.set(s.store, {
      website: safeHttpUrl(s.website),
      phone: typeof s.phone === 'string' && s.phone.trim() ? s.phone.trim() : null,
      phoneKind: typeof s.phoneKind === 'string' ? s.phoneKind : null,
      delivery: typeof s.delivery === 'string' && s.delivery.trim() ? s.delivery.trim() : null,
      branches: safeHttpUrl(s.branches),
      facebook: safeHttpUrl(s.facebook),
      nameEn: typeof (s.nameEn || s.displayName) === 'string' ? (s.nameEn || s.displayName).trim() : null,
      geo: branchesOf(s),
      branchList: branchInfo(s),
    });
  }
  return map;
}

export function safeHttpUrl(u) {
  if (typeof u !== 'string') return null;
  try {
    const x = new URL(u.trim());
    return x.protocol === 'https:' || x.protocol === 'http:' ? x.href : null;
  } catch { return null; }
}

/**
 * Last-resort store websites for stores that stores.json does not list yet (official root domains only,
 * never a product link). Used ONLY when the data has no website for that store. Replace by data when available.
 */
export const FALLBACK_SITES = [
  [/ديكاتلون|decathlon/i, 'https://www.decathlon.eg'],
];
export function withStoreFallbacks(storesMap, offers) {
  const map = new Map(storesMap || []);
  for (const name of new Set((offers || []).map((o) => o.store))) {
    const cur = map.get(name);
    if (cur && cur.website) continue;
    const hit = FALLBACK_SITES.find(([re]) => re.test(name));
    if (!hit) continue;
    map.set(name, { website: hit[1], phone: null, phoneKind: null, delivery: null, branches: null, facebook: null, nameEn: null, geo: [], ...(cur || {}), website: hit[1], siteFallback: true });
  }
  return map;
}
