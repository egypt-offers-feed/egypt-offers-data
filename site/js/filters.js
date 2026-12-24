import { normalizeAr } from './model.js';
import { expandTerm } from './brands.js';
import { storeName } from './brands.js';

/**
 * opts: { q, store, category, minDiscount, maxPrice, onlyUnit, unitBasis, sub, sort }
 * sort: 'ending' | 'discount' | 'price-asc' | 'price-desc' | 'unit-asc' | 'name'
 */
// Clothing carries no gender, brand or size field: the type is a word in the name and the size is a letter range.
export const GENDER_TAGS = [['رجالي', /رجال/], ['حريمي', /حريم/], ['أولادي', /ولاد/], ['بناتي', /بنات/], ['شبابي', /شباب/]];
export function genderOf(o) { const n = o.nameNorm || normalizeAr(o.name || ''); for (const [lab, re] of GENDER_TAGS) if (re.test(n)) return lab; return ''; }
// The garment type is the first real word of the name; gender words and qualifiers are skipped, so a
// type the feed starts using tomorrow shows up on its own. A few words only make sense as a pair.
const GARMENT_SKIP = new Set(['رجالي', 'حريمي', 'ولادي', 'اولادي', 'بناتي', 'شبابي', 'شباب', 'اطفال', 'نسائي', 'ماركات', 'موديلات', 'موديل', 'ساده', 'مشجر', 'اشكال', 'مختلفه', 'رياضي', 'شتوي', 'صيفي', 'قطن', 'جلد', 'فرو', 'حريري', 'تركي', 'طويل', 'قصير', 'نص', 'قوطه', 'كم', 'بكم', 'عرض', 'سم', 'عدد', 'جوي', 'فيتامي', 'مقفول', 'جيل', 'سوفت', 'قطيفه', 'رسم', 'كانزل', 'ميلتون', 'سويستكه', 'الترلوك', 'وابدليج', 'غاطس', 'محير', 'وايد', 'ليج', 'سبورت', 'مطبوع', 'سايلر', 'عجينه', 'بالبنداقه', 'مشحم', 'وترفروغ', 'الفان', 'ميتلون', 'بيو', 'فريد', 'جيردين', 'استك', 'برا', 'كاب', 'فريك', 'بكات', 'اكياس', 'محدد', 'طبيعي']);
const TYPE_TAIL = new Set(['بوت', 'وير', 'توب', 'شيرت', 'بانتس']);
export function garmentOf(o) {
  const t = (o.nameNorm || normalizeAr(o.name || '')).split(/\s+/).filter((x) => x && !GARMENT_SKIP.has(x) && !/^[0-9+]+$/.test(x));
  if (!t.length) return '';
  return t[1] && TYPE_TAIL.has(t[1]) ? t[0] + ' ' + t[1] : t[0];
}
export const PRICE_BANDS = [['under200', 0, 200], ['mid', 200, 500], ['high', 500, 1000], ['over1000', 1000, Infinity]];
export function applyFilters(offers, opts = {}) {
  const q = normalizeAr(opts.q || '');
  // «/» and «،» separate words too: «مساحة زجاج سيارات/ممسحة زجاج» is four words, not three (owner's report, 13 Dec 2026)
  const allTerms = q ? q.split(/[\s\/،,]+/).filter(Boolean) : [];
  const allExpanded = allTerms.map(expandTerm); // brand aliases (Arabic/Latin) and product words
  const run = (terms, expanded) => offers.filter((o) => {
    if (opts.store && o.store !== opts.store) return false;
    if (opts.stores && opts.stores.length && !opts.stores.includes(o.store)) return false;
    if (opts.category && o.category !== opts.category) return false;
    if (opts.cats && opts.cats.length && !opts.cats.includes(o.category)) return false;
    if (opts.minDiscount && o.discountShown < opts.minDiscount) return false;
    if (opts.maxPrice && o.price > opts.maxPrice) return false;
    if (opts.onlyUnit && o.unitPrice === null) return false;
    if (opts.unitBasis && o.unitBasis !== opts.unitBasis) return false;
    if (opts.sub && o.cosmSub !== opts.sub) return false;
    if (opts.gender && genderOf(o) !== opts.gender) return false;
    if (opts.garment && garmentOf(o) !== opts.garment) return false;
    if (opts.priceBand) { const b = PRICE_BANDS.find((x) => x[0] === opts.priceBand); if (!b || o.price < b[1] || o.price > b[2]) return false; }
    if (terms.length) {
      const hay = o.nameNorm + ' ' + (o.keywords || '') + ' ' + normalizeAr(o.store) + ' ' + normalizeAr(storeName(o.store));
      for (const alts of expanded) if (!alts.some((a) => hay.includes(a))) return false;
    }
    return true;
  });
  let terms = allTerms, expanded = allExpanded;
  let out = run(terms, expanded);
  // A search for several words comes back empty far more often than the data deserves: «زيت طعام» finds nothing
  // while «زيت» has hundreds, because every word has to appear somewhere in the row. When the whole query is empty,
  // one word answers instead: the first word first (in Arabic that is the head of the phrase), then the others by
  // how few rows they match. A candidate only counts when the word stands on its own in at least one name, so a
  // fragment inside a longer word («fin» inside «Fine») never turns a dead end into 76 wrong cards. The reader's
  // words stay in the box: nothing is rewritten and nothing is invented.
  // Nothing matched every word: answer with the rows that match ANY of them, most-matched first, so one word the
  // data does not carry cannot hide the offer the reader is looking for (owner's report, 13 Dec 2026). The words
  // stay in the box: nothing is rewritten and nothing is invented.
  if (!out.length && terms.length > 1) {
    const hits = new Map();
    terms.forEach((t, i) => { for (const o of run([t], [expanded[i]])) hits.set(o.id, (hits.get(o.id) || 0) + 1); });
    if (hits.size) {
      out = [...hits.keys()].map((id) => offers.find((o) => o.id === id)).filter(Boolean);
      out.sort((a, b) => (hits.get(b.id) || 0) - (hits.get(a.id) || 0));
    }
  }
  const ranked = sortOffers(out, opts.sort || 'discount');
  if (!terms.length) return ranked;
  // Search answers in relevance order first: names that start with what was typed, then whole words, then the rest.
  // The chosen sort is the tie-breaker, so a search never buries the obvious match under a bigger discount.
  const q0 = terms[0].replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  // A search for «زيت» used to open on «زيتون»: a name that merely STARTS with the letters scored the same as the
  // word itself. The whole word now comes first, a prefix of a longer word after it (owner's decision, 19 Dec 2026).
  const startWord = new RegExp('^' + q0 + '(?=\\s|$)');
  const whole = new RegExp('(^|\\s)' + q0 + '(?=\\s|$)');
  const rank = (o) => {
    const n = o.nameNorm || '';
    if (startWord.test(n)) return 0;          // the name opens with the whole word
    if (whole.test(n)) return 1;              // the whole word anywhere
    if (n.startsWith(terms[0])) return 2;     // only the first letters («زيتون» for «زيت»)
    return n.includes(terms[0]) ? 3 : 4;
  };
  return ranked.map((o, i) => [rank(o), i, o]).sort((a, b) => a[0] - b[0] || a[1] - b[1]).map((x) => x[2]);
}

export function sortOffers(list, sort) {
  const a = [...list];
  const cmp = {
    // The order a fresh visit starts in: the offer that ends soonest comes first, and an offer with no announced
    // end date is never pushed above a dated one. Same price and date falls back to the cheaper card.
    'ending': (x, y) => (x.dated ? 0 : 1) - (y.dated ? 0 : 1) || (x.endDate || '').localeCompare(y.endDate || '') || x.price - y.price,
    // Offers with no announced end date are never ranked as top deals: dated ones come first.
    'discount': (x, y) => (y.dated - x.dated) || (y.discountShown - x.discountShown) || x.price - y.price,
    'price-asc': (x, y) => x.price - y.price,
    'price-desc': (x, y) => y.price - x.price,
    'unit-asc': (x, y) => (x.unitPrice ?? Infinity) - (y.unitPrice ?? Infinity), // caller restricts to ONE unit
    'name': (x, y) => x.name.localeCompare(y.name, 'ar'),
  }[sort] || ((x, y) => y.discount - x.discount);
  return a.sort(cmp);
}

/**
 * Unit-price comparison. Only offers with the SAME unitBasis are ranked together;
 * offers without a unit price are returned separately as "cannot compare". Nothing is guessed.
 */
export function compareByUnit(offers) {
  const byBasis = new Map();
  const uncomparable = [];
  for (const o of offers) {
    if (o.unitPrice === null || !o.unitBasis) { uncomparable.push(o); continue; }
    if (!byBasis.has(o.unitBasis)) byBasis.set(o.unitBasis, []);
    byBasis.get(o.unitBasis).push(o);
  }
  const groups = [...byBasis.entries()]
    .map(([basis, items]) => ({ basis, items: items.sort((a, b) => a.unitPrice - b.unitPrice) }))
    .sort((a, b) => b.items.length - a.items.length);
  return { groups, uncomparable };
}

/** Distinct unit bases present in a list, most common first (for the unit filter). */
export function unitBases(offers) {
  const m = new Map();
  for (const o of offers) if (o.unitPrice !== null && o.unitBasis) m.set(o.unitBasis, (m.get(o.unitBasis) || 0) + 1);
  return [...m.entries()].sort((a, b) => b[1] - a[1]).map((e) => e[0]);
}
