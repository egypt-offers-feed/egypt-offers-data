// Product grouping (same product across stores) and exact-duplicate merging.
import { normalizeAr } from './model.js';
import { detectBrand } from './brands.js';

// «ك» and «ل» are units only when they stand alone after the number: «2 ك» is two kilos, «كرتونه» is a carton and
// must not be eaten by the unit pattern (owner's rule, 17 Dec 2026).
const UNIT_RE = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ل(?![\u0621-\u064a])|مل|ملي|قطعه|قطع|ق|فوطه|كيس|اكياس|عبوه|علبه|متر|م|حبه|حبات|ورقه|منديل|وحده|ك(?![\u0621-\u064a]))?/g;
// «هديه» is NOT a filler word: a flyer prints it as the brand on the pack («هدية زيت خليط»), and dropping it made
// the row read as the same product as any other mixed-oil row (owner's report, 17 Dec 2026: Othaim «حلوه زيت خليط»
// was shown as another size of Zahran «هدية زيت خليط 4.5 لتر»).
const STOP = new Set(['عرض', 'مجانا', 'مجانى', 'مجاني', 'x', 'من', 'مع', 'او', 'و', 'في', 'ب', 'سعر', 'جديد', 'الان']);

/** Tokens that identify the product itself (no sizes / counts / filler). */
export function productTokens(name) {
  let s = normalizeAr(name).replace(/[()\[\]{}"'،,؛:*+×/\\|!\-_.]/g, ' ');
  s = s.replace(UNIT_RE, ' ');
  const brand = detectBrand(normalizeAr(name));
  // a lone Latin letter is the remains of «16T» or «1 L», never a product word
  const toks = s.split(' ').filter((w) => w && !STOP.has(w) && !/^\d+$/.test(w) && !/^[a-z]$/.test(w));
  return { brand, toks: [...new Set(toks)] };
}

// Words that name a shelf or a variant, never the product itself. Two names that agree only on these are two
// different products: «بسكويت كيدو» and «بسكويت لوكر», «مسحوق أوتوماتيك أوكسي» and «مسحوق أوتوماتيك تايد».
// Split in two (14 Dec 2026): TYPE words name the product itself, so two names with different type words are two
// products even when the rest matches («سكر أبيض» against «خل أبيض» are not two sizes of one thing). VARIANT words
// are shelf or style words and may differ freely.
const TYPE = new Set(['بسكويت', 'بسكوت', 'مسحوق', 'سائل', 'جل', 'صابون', 'شامبو', 'مناديل', 'ورق', 'فوط',
  'حفاضات', 'جبن', 'جبنه', 'لبن', 'حليب', 'زبادي', 'عصير', 'مياه', 'ميه', 'مشروب', 'زيت', 'سكر', 'خل', 'ارز',
  'مكرونه', 'معجون', 'صلصه', 'تونه', 'سمن', 'عسل', 'شاي', 'قهوه', 'كاكاو', 'شوكولاته', 'شيكولاته', 'كيك',
  'حلوى', 'مقرمشات', 'شيبسي', 'معلبات', 'دقيق', 'ملح', 'مربى', 'حلاوة', 'طحينه', 'نسكافيه', 'كريمه', 'زبده',
  'جبنة', 'لبنيه', 'رول', 'مفروم', 'دجاج', 'لحمه', 'سمك', 'بيض', 'مكرونة', 'فول', 'عدس', 'حمص', 'تمر', 'مكسرات',
  'منظف', 'مطهر', 'معطر', 'غسول', 'كريم', 'مزيل', 'بلسم', 'شاور', 'صابونه', 'مسحوق غسيل']);
const VARIANT = new Set(['بلدي', 'ساده', 'وزن', 'كرتونه', 'انواع', 'مختلفه', 'متنوعه', 'عدة', 'عده', 'تواليت', 'مطبخ', 'حمام', 'ورقيه', 'كلاسيك',
  'ديلوكس', 'سمارت', 'جامبو', 'عادي', 'عائلي', 'كبير', 'صغير', 'وسط', 'جديد', 'طازج', 'مجمد', 'مضغوط',
  'بالشوفان', 'بالعسل', 'بالزيتون', 'بالجبنه', 'بالشوكولاته', 'بالاعشاب', 'مركز', 'ابيض', 'اسود', 'احمر', 'اخضر']);
// Preparation words name the product, not its shelf: «لحم بقري» and «لحم بقري مدخن» are two products, not two
// sizes of one, and the section under an offer said «Other sizes of the same product» while listing smoked beef
// from three other stores under a fresh 1 kg pack (supervisor's report, 17 Dec 2026). They must match on both
// sides, the same way TYPE words do.
const QUAL = new Set(['زيتون', 'بالزيتون', 'اوليفز', 'بهار', 'مدخن', 'مدخنه', 'متبل', 'متبله', 'مفروم', 'مفرومه', 'مجفف', 'مجففه', 'مبستر', 'مطبوخ',
  'مشوي', 'مشويه', 'مقلي', 'مقليه', 'مخلل', 'مخلله', 'محمص', 'محمصه', 'مقشر', 'مقطعه', 'شرائح', 'مكعبات',
  'جاهز', 'جاهزه']);

// The DESCRIPTOR name is kept for the older callers that only need "is this a shelf word at all".
const DESCRIPTOR = new Set([...TYPE, ...VARIANT]);

/** Type words compared on a light stem so «جبن» and «جبنه» are the same type. */
const stem = (t) => String(t).replace(/[هة]$/, '');
const TYPE_STEM = new Set([...TYPE].map(stem));
const QUAL_STEM = new Set([...QUAL].map(stem));

/** Type-variant words name which product this is, not which shelf it sits on: «الضحي ارز ذهبي» and «الضحى ارز مصرى»
 *  are two products, so no comparison may price one against the other. Owner's decision, 18 Dec 2026: when either
 *  name carries one of these words, the other must carry the same one. This is the ONE place the rule lives, and all
 *  three grouping paths plus the similar-offers list call it, so a new path cannot quietly skip it. */
const TYPE_VARIANT = new Set(['ذهبي', 'بسمتي', 'ياسمين', 'فاخر', 'مصري', 'ابيض', 'ابيضه']);
// FORM words say what the product is packed IN, and a jar is not a sachet: «نسكافيه جولد 95 جم» (jar) sat under
// «أحجام تانية لنفس المنتج» next to «نسكافيه 3×1» (sachets). Same rule as the variant words - when either name
// carries one, the other must carry the same one (owner's approval, 18 Dec 2026). Measured on the whole live data:
// 28 «أحجام تانية» sections change, 5 of them become empty, 64 items leave a section, and no other section moves.
const FORM = new Set(['برطمان', 'برطمانه', 'علبة', 'علبه', 'ظرف', 'اظرف', 'ظروف', 'كيس', 'اكياس', 'كرتونة', 'كرتونه', 'زجاجة', 'زجاجه', 'ساشيه']);
export function sameTypeVariant(a, b) {
  const ta = productTokens(a).toks;
  const tb = productTokens(b).toks;
  for (const set of [TYPE_VARIANT, FORM]) {
    const va = ta.filter((t) => set.has(t)).map(stem);
    const vb = tb.filter((t) => set.has(t)).map(stem);
    if (!va.length && !vb.length) continue;
    if (va.length !== vb.length || va.some((t) => !vb.includes(t))) return false;
  }
  return true;
}

/** Are these two the SAME product, differing only in size or quantity? The owner's rule (14 Dec 2026): same brand
 *  plus the same product type; a different product type splits them. Compared on the words that name the product
 *  itself, so a size, a count or a shelf word can never join two different products. */
export function sameProductType(a, b) {
  const pa = productTokens(a.name), pb = productTokens(b.name);
  if (pa.brand && pb.brand && pa.brand.id !== pb.brand.id) return false;
  // Different product types are different products, however much of the rest matches. This is the rule that keeps
  // «سكر أبيض ١ كجم» and «خل أبيض ١ لتر» apart (owner's report, 14 Dec 2026).
  const typeA = pa.toks.filter((t) => TYPE.has(t)).map(stem);
  const typeB = pb.toks.filter((t) => TYPE.has(t)).map(stem);
  if (typeA.length && typeB.length && !typeA.some((t) => typeB.includes(t))) return false;
  // a preparation word on one side only is a different product, never a size difference
  const qualA = pa.toks.filter((t) => QUAL.has(t)).map(stem);
  const qualB = pb.toks.filter((t) => QUAL.has(t)).map(stem);
  if (qualA.length !== qualB.length || qualA.some((t) => !qualB.includes(t))) return false;
  if (!sameTypeVariant(a.name, b.name)) return false;
  const words = (toks) => toks.filter((t) => !VARIANT.has(t) && !STOP.has(t)).map(stem);
  const A = words(pa.toks), B = words(pb.toks);
  if (!A.length || !B.length) return false;
  // one name may add a single word the other leaves out («مسحوق غسيل أوتوماتيك» / «مسحوق أوتوماتيك»), but a word
  // only one of them has that changes the type («يدوي» against «أوتوماتيك») is not a size difference.
  const [small, big] = A.length <= B.length ? [A, B] : [B, A];
  if (!small.every((t) => big.includes(t))) return false;
  // An unknown brand is not evidence: when neither name carries a brand we know, the words ARE the whole product,
  // so one name may not bring a word the other does not have. «حلوه زيت خليط» and «هديه زيت خليط» are two different
  // products, and they still show as similar offers (owner's rule, 17 Dec 2026).
  // The exception is a product-type or preparation word: those are compared above on both sides, and a flyer may
  // print «سمك فيلية باسا» where another prints «فيليه باسا» (owner's check, 17 Dec 2026: the type-word pairs must
  // stay one product).
  if ((!pa.brand || !pb.brand) && big.length !== small.length) {
    const extra = big.filter((t) => !small.includes(t));
    if (!extra.every((t) => TYPE_STEM.has(t) || QUAL_STEM.has(t))) return false;
  }
  return big.length - small.length <= 1;
}

const jaccard = (a, b) => {
  const A = new Set(a), B = new Set(b); let i = 0;
  for (const x of A) if (B.has(x)) i++;
  return A.size + B.size - i === 0 ? 0 : i / (A.size + B.size - i);
};

/** Merge exact duplicates inside the same store: identical name, size, price and old price.
 *  Different size/count => kept (the card shows the difference). Returns {offers, merged}. */
export function dedupeOffers(offers) {
  const seen = new Map(); const out = []; let merged = 0;
  for (const o of offers) {
    const key = [o.store, o.nameNorm, normalizeAr(o.size), o.price, o.oldPrice ?? '', o.endDate].join('|');
    if (seen.has(key)) { merged++; continue; }
    seen.set(key, o); out.push(o);
  }
  return { offers: out, merged };
}

/** Group the same product across stores. Returns groups with >= 2 distinct stores,
 *  each: {id, title, brand, entries:[offer (cheapest per store)], min, max, saveVsMax, stores}. */
export function groupProducts(offers) {
  const n = offers.length;
  const parent = offers.map((_, i) => i);
  const find = (x) => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };
  const union = (a, b) => { a = find(a); b = find(b); if (a !== b) parent[b] = a; };
  const info = offers.map((o) => productTokens(o.name));
  const byId = new Map(offers.map((o, i) => [o.id, i]));
  // 0) the product key computed upstream in the data: the same product across stores.
  // A key is only usable when it names a product: '|400g', '|?' and an empty name part are size or placeholders, and
  // joining on those merges unrelated products into one comparison (mozzarella next to hot dogs, 13 Dec 2026).
  const keyName = (k) => String(k || '').split('|')[0].trim();
  // A qualifier one name carries and the other does not makes them two products: «with Olives» / «بالزيتون»,
  // «مدخن», «خالي الدسم», «جامبو». The data's product key drops them and merged a plain luncheon with an olive one
  // (owner's report, 13 Dec 2026), so the key alone is not enough.
  const QUALIFIER = /(زيتون|اوليفز|olives?|مدخن|مدخنه|بالاعشاب|حار|حريف|خالي|لايت|light|جامبو|jumbo|ميني|mini|كبير|صغير|بالعسل|بالشوكولاته|بالجبنه)/;
  const qualifiers = (name) => new Set((normalizeAr(name).match(new RegExp(QUALIFIER.source, 'g')) || []));
  const byPk = new Map();
  offers.forEach((o, i) => { const k = o.productKey; if (!k || !keyName(k)) return; if (!byPk.has(k)) byPk.set(k, []); byPk.get(k).push(i); });
  for (const idxs of byPk.values()) for (let a = 1; a < idxs.length; a++) {
    const qa = qualifiers(offers[idxs[0]].name), qb = qualifiers(offers[idxs[a]].name);
    const differs = [...qa].some((q) => !qb.has(q)) || [...qb].some((q) => !qa.has(q));
    // the same type-variant rule as everywhere else: the data's key is not allowed to join ذهبي with مصرى
    if (!differs && sameTypeVariant(offers[idxs[0]].name, offers[idxs[a]].name)) union(idxs[0], idxs[a]);
  }
  // 1) explicit links from the data
  offers.forEach((o, i) => { for (const a of o.alsoAt || []) { const j = byId.get(a.id); if (j !== undefined) union(i, j); } });
  // 2) same brand + near-identical product words (bucketed to keep it fast)
  const buckets = new Map();
  info.forEach((p, i) => { if (!p.brand || p.toks.length < 2) return; const k = p.brand.id; if (!buckets.has(k)) buckets.set(k, []); buckets.get(k).push(i); });
  for (const idxs of buckets.values()) {
    for (let a = 0; a < idxs.length; a++) for (let b = a + 1; b < idxs.length; b++) {
      const i = idxs[a], j = idxs[b];
      if (offers[i].store === offers[j].store) continue;
      const jac = jaccard(info[i].toks, info[j].toks);
      // near-identical words, OR one name is the other plus a descriptor word and the pack size is the same
      const sameSize = offers[i].size && normalizeAr(offers[i].size) === normalizeAr(offers[j].size);
      const [small, big] = info[i].toks.length <= info[j].toks.length ? [info[i].toks, info[j].toks] : [info[j].toks, info[i].toks];
      const subset = small.length >= 2 && small.every((x) => big.includes(x)) && big.length - small.length <= 1;
      if ((jac >= 0.75 || (sameSize && subset)) && sameTypeVariant(offers[i].name, offers[j].name)) union(i, j);
    }
  }
  const comps = new Map();
  for (let i = 0; i < n; i++) { const r = find(i); if (!comps.has(r)) comps.set(r, []); comps.get(r).push(i); }
  const groups = [];
  for (const idxs of comps.values()) {
    const items = idxs.map((i) => offers[i]);
    const stores = new Set(items.map((o) => o.store));
    if (stores.size < 2) continue;
    const g = buildGroup(items);
    // A group whose every row lost its place (no entry to show) is not a comparison: it used to reach the compare
    // list and throw «Cannot read properties of undefined (reading 'id')» on the first card, which blanked the whole
    // page while the count still said 119 (16 Dec 2026).
    if (!g.entries || !g.entries.length) continue;
    groups.push(g);
  }
  groups.sort((a, b) => b.stores - a.stores || b.saveVsMax - a.saveVsMax);
  return groups;
}

/** Offers similar to `o` (same brand or high word overlap), other than o itself. */
export function similarTo(o, offers, limit = 12) {
  const p = productTokens(o.name);
  const scored = [];
  for (const x of offers) {
    if (x.id === o.id) continue;
    const q = productTokens(x.name);
    const jac = jaccard(p.toks, q.toks);
    // The brand bonus alone used to make two products "similar" with no word in common: Almarai beef luncheon sat
    // next to Almarai yogurt and butter (owner's report, 13 Dec 2026). A look-alike now needs real word overlap AND
    // either the same category or a strong overlap; the brand only ranks what already matches.
    if (!sameTypeVariant(o.name, x.name)) continue;
    // A look-alike from another brand is not «the same product or similar»: Shahd pane sat next to Atiab and Halwani
    // pane, and the reader took the cheaper row for the same chicken (owner's survey report, 17 Dec 2026). When the
    // reference carries a brand, only that brand's rows stay; an unbranded product has to match on words alone.
    if (p.brand && !(q.brand && q.brand.id === p.brand.id)) continue;
    if (!(jac >= (p.brand ? 0.2 : 0.5) && (x.category === o.category || jac >= 0.5))) continue;
    let sc = jac;
    if (p.brand && q.brand && p.brand.id === q.brand.id) sc += 0.3;
    if (sc >= 0.35) scored.push([sc, x]);
  }
  return scored.sort((a, b) => b[0] - a[0]).slice(0, limit).map((s) => s[1]);
}

// ---------- quantity (pack size x count) ----------
const SIZE_RE = /(\d+(?:\.\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي|ل)(?![\u0621-\u064a])/;
const COUNT_WORDS = '(?:قطع|قطعه|حبه|حبات|علبه|علب|عبوه|عبوات|كيس|اكياس|ظرف|زجاجه|زجاجات|وحده|وحدات|ورقه|منديل)(?![\\u0621-\\u064a])';
const UNIT_NORM = { كجم: ['g', 1000, 'كجم'], كيلو: ['g', 1000, 'كجم'], جم: ['g', 1, 'جم'], جرام: ['g', 1, 'جم'], لتر: ['ml', 1000, 'لتر'], ل: ['ml', 1000, 'لتر'], مل: ['ml', 1, 'مل'], ملل: ['ml', 1, 'مل'], ملي: ['ml', 1, 'مل'] };

/** What the name (and size field) say about the pack: unit size (weight/volume), number of pieces, and a key that is equal only for the EXACT same quantity.
 *  Unknown means neither a size nor a count could be read - nothing is guessed. A size with no count is a single pack (count 1).
 *  {known, count, sizeBase:'g'|'ml'|null, sizeVal, sizeText, totalG, key} */
/** Egyptian shorthand as the flyers print it: «1 ك» (one kilo), «½ ك», «نص كيلو», «ربع كيلو», a bare «كيلو» or «لتر»
 *  with no number, «1.5 ل». Used only as a FALLBACK when the raw text yields no size, so a row that already reads
 *  keeps its exact quantity and grouping key (owner's report, 15 Dec 2026: «1 ك» left the row with no unit price). */
export function expandSizeText(t) {
  let x = String(t || '');
  x = x.replace(/[\u00bd]/g, '0.5').replace(/[\u00bc]/g, '0.25').replace(/[\u00be]/g, '0.75');
  x = x.replace(/(^|[\s،,])(نص|نصف)\s*(كيلو|كجم|كيلوجرام)/g, '$10.5 كجم');
  x = x.replace(/(^|[\s،,])(ربع)\s*(كيلو|كجم|كيلوجرام)/g, '$10.25 كجم');
  // a meat or deli counter line priced «للكيلو» is one kilo at that price
  x = x.replace(/(?:لل|بال)كيلو/g, ' 1 كجم');
  x = x.replace(/(\d+(?:\.\d+)?)\s*ك(?![\u0621-\u064a])/g, '$1 كجم');
  x = x.replace(/(\d+(?:\.\d+)?)\s*ل(?![\u0621-\u064a])/g, '$1 لتر');
  // a bare unit only when nothing is attached to it: «فلتر» must not become «ف1 لتر», and «1 كيلو» keeps its number
  const bare = (m, u, off, str) => {
    const prev = str.slice(0, off).trimEnd();
    if (/[\u0621-\u064a]$/.test(prev)) return m;
    return /\d(?:\.\d+)?$/.test(prev) ? m : '1 ' + u;
  };
  x = x.replace(/(كيلو|كيلوجرام|كجم)(?![\u0621-\u064a])/g, bare);
  x = x.replace(/(لتر)(?![\u0621-\u064a])/g, bare);
  return x;
}

/** A printed range («48 - 58 جم», «500/750 جم», «1100 إلى 1200 جم») is not one size. The site reads the smallest
 *  number (the worst case for the customer) and, when the spread is wider than 10%, states no unit price at all
 *  rather than a figure that flatters the offer (owner's rule, 15 Dec 2026). */
const RANGE_RE = /(\d+(?:[.,]\d+)?)\s*(?:-|–|—|\/|الي|إلى|الى)\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])/;
export function rangeOf(t) {
  const m = RANGE_RE.exec(String(t || ''));
  if (!m) return null;
  const lo = parseFloat(m[1].replace(',', '.'));
  const hi = parseFloat(m[2].replace(',', '.'));
  if (!(lo > 0 && hi > lo)) return null;
  return { lo, hi, unit: m[3], wide: (hi - lo) / lo > 0.10, raw: m[0] };
}

export function parseQty(o) {
  const s0 = normalizeAr(o.name || '').replace(/(\d),(\d)/g, '$1.$2');
  const unknown = { known: false, count: null, countKnown: false, explicit: false, multiSize: false, sizeFieldHasUnit: false, sizeBase: null, sizeVal: null, sizeText: '', totalG: null, key: null };
  // unit size: the size field wins, else the first weight/volume in the name
  const sSizeRaw = normalizeAr(o.size || '').replace(/(\d),(\d)/g, '$1.$2');
  // Three or more capacities in one size field («٤٠ - ٩٠ - ١٠٠ جم») is a list of variants, not a range: the row has no
  // single size, so no quantity and no unit price (owner's rule, 15 Dec 2026). Two capacities keep their own path.
  // A chain of three or more numbers («40 - 42 - 44 جم», «٤٠ - ٩٠ - ١٠٠ جم») is that list of variants, not a range.
  const CHAIN3 = /\d+(?:[.,]\d+)?(?:\s*(?:-|–|—|\/|الي|إلى|الى)\s*\d+(?:[.,]\d+)?){2,}\s*(?:كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])/;
  if (CHAIN3.test(sSizeRaw)) return { ...unknown, multiSize: true, rangeWide: true, sizeText: sSizeRaw };
  let sm = SIZE_RE.exec(sSizeRaw) || SIZE_RE.exec(s0);
  // Fallback only: the row that already reads a size never reaches this, so no existing quantity or grouping key moves.
  if (!sm) sm = SIZE_RE.exec(expandSizeText(sSizeRaw)) || SIZE_RE.exec(expandSizeText(s0));
  let sizeBase = null; let sizeVal = null; let sizeText = '';
  if (sm) { const [base, mul, label] = UNIT_NORM[sm[2]]; sizeBase = base; sizeVal = Math.round(parseFloat(sm[1]) * mul * 1000) / 1000; sizeText = `${sm[1]}${label}`; }
  // Range rule (owner, 15 Dec 2026): the smallest printed number wins; a spread over 10% means no unit price.
  const rng = rangeOf(sSizeRaw) || rangeOf(s0);
  if (rng) {
    const [rbase, rmul, rlabel] = UNIT_NORM[rng.unit];
    if (rng.wide) {
      // A spread this wide is two different products on one card: no quantity and no unit price, rather than a
      // figure that flatters the offer. The printed range stays in the size text for the customer to read.
      const m2 = new RegExp('(\\d+)\\s*' + COUNT_WORDS).exec(s0);
      if (m2 && +m2[1] > 1) return { ...unknown, rangeWide: true, count: +m2[1], countKnown: true, explicit: true, sizeText: rng.raw };
      return { ...unknown, rangeWide: true, sizeText: rng.raw };
    }
    else { sizeBase = rbase; sizeVal = Math.round(rng.lo * rmul * 1000) / 1000; sizeText = `${rng.lo}-${rng.hi}${rlabel}`; }
  }
  // count: N x size ; A+B (gifts included) ; N pieces ; x N
  // the size field can carry the pack count too ("1 لتر × 12"), so read the count from both name and size
  const sSize = normalizeAr(o.size || '').replace(/(\d),(\d)/g, '$1.$2');
  // The size field can state the pack as "12 × 600 مل": the count is the first number and the unit size the second.
  // It wins over the name, which may repeat the same numbers in another order ("600 مل / 1.5 لتر كرتونة").
  // «12 مكعب × 8 جم» states the count and the size with a word between them: the count is the first number.
  const packM = /(\d+)\s*(?:[\u0621-\u064a]+\s*)?[x×*]\s*(\d+(?:\.\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|ل)(?![\u0621-\u064a])/.exec(sSize);
  // A size field that lists two different capacities ("1.5 لتر / 600 مل") describes two variants or a carton whose
  // bottle size and pack size both appear: the pack count is NOT in the data, so it must not be read as 1.
  const capToks = (t) => (t.match(/\d+(?:\.\d+)?\s*(?:كجم|كيلو|جرام|جم|لتر|مل|ملي|ل)(?![\u0621-\u064a])/g) || []).map((x) => x.replace(/\s+/g, ''));
  const fieldToks = capToks(sSize);
  const multiSize = new Set(fieldToks.length ? fieldToks : capToks(s0)).size > 1;
  const sizeFieldHasUnit = fieldToks.length > 0;
  // 18 Dec 2026: a printed composition that multiplies out to the record's own sizeValue is the pack total.
  // «٤٥٠ جم + ٥ × ٣٠ جم» is 600 g and «١٢٤ جم ١٢×١ قطعة» is 1488 g; the old parse took the second weight (30 g) or
  // one piece (124 g) as the size and the comparison table printed a per-kg figure the card did not. The rule only
  // fires when the arithmetic equals the record, so a row whose data disagrees keeps the old path untouched.
  {
    const dv = Number(o.sizeValue);
    if (dv > 0) {
      const U = '(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي|ل)';
      const txt = `${normalizeAr(o.size || '')} ${normalizeAr(o.name || '')}`.replace(/(\d),(\d)/g, '$1.$2');
      const toBase = (u, v) => { const [base, mul] = UNIT_NORM[u] || [null, 1]; return base ? { base, val: parseFloat(v) * mul } : null; };
      const label = (b) => (b === 'g' ? 'جم' : 'مل');
      const sumMul = new RegExp(`(\\d+(?:\\.\\d+)?)\\s*${U}\\s*\\+\\s*(\\d+)\\s*[x×*]\\s*(\\d+(?:\\.\\d+)?)\\s*${U}`).exec(txt);
      if (sumMul) {
        const a = toBase(sumMul[2], sumMul[1]); const c = toBase(sumMul[5], sumMul[4]);
        if (a && c && a.base === c.base) {
          const total = a.val + Number(sumMul[3]) * c.val;
          if (Math.abs(total - dv) < 1.5) {
            return { known: true, count: 1, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
              sizeBase: a.base, sizeVal: Math.round(total * 1000) / 1000, sizeText: `${total}${label(a.base)}`, totalG: null,
              wholeSize: true, key: `1|${a.base}|${Math.round(total * 1000) / 1000}` };
          }
        }
      }
      const pieceWords = 'قطعة|قطعه|قطع|حفاضة|حفاضه|منديل|كيس|اكياس|عبوة|عبوه|pc|pcs|piece|pieces';
      const packMul = new RegExp(`(\\d+)\\s*[x×*]\\s*(\\d+)\\s*(?:${pieceWords})(?![\\u0621-\\u064a])`).exec(txt);
      const caps = txt.match(new RegExp(`\\d+(?:\\.\\d+)?\\s*${U}(?![\\u0621-\\u064a])`, 'g')) || [];
      // the size field and the name often repeat the same capacity, so the test is one DISTINCT capacity, not one match
      const distinctCaps = new Set(caps.map((c) => c.replace(/\s+/g, '')));
      if (packMul && distinctCaps.size === 1) {
        const cnt = Number(packMul[1]) * Number(packMul[2]);
        const one = new RegExp(`(\\d+(?:\\.\\d+)?)\\s*${U}`).exec(txt);
        const b = one && toBase(one[2], one[1]);
        if (b && cnt > 1 && Math.abs(b.val * cnt - dv) < 1.5) {
          return { known: true, count: cnt, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
            sizeBase: b.base, sizeVal: Math.round(b.val * 1000) / 1000, sizeText: `${one[1]}${label(b.base)}`, totalG: null,
            wholeSize: false, key: `${cnt}|${b.base}|${Math.round(b.val * 1000) / 1000}` };
        }
      }
    }
  }
  // «٢ عبوة × ٥٦ حفاضة» / «3 × 80 قطعة» / «16*3 قطعة»: two counts multiplied are the piece total (112, 240, 48), and
  // the price divides by that total. The word between the number and the × has to be a PACK word, never a measure:
  // «105 جم × 12 قطعة» is 105 g per piece, not 1260 pieces.
  const PP_UNIT = 'قطعة|قطعه|قطع|ق|حفاضة|حفاضه|منديل|كيس|اكياس|عبوة|عبوه|pc|pcs|piece|pieces';
  const PP_PACK = 'عبوة|عبوه|كيس|اكياس|علبة|علبه|رول|لفة|لفه|باكدج|pack|packs';
  const piecePackM = new RegExp(`(\\d+)\\s*(?:${PP_PACK})\\s*[x×*]\\s*(\\d+)\\s*(?:${PP_UNIT})(?![\\u0621-\\u064a])`).exec(sSize)
    || new RegExp(`(\\d+)\\s*[x×*]\\s*(\\d+)\\s*(?:${PP_UNIT})(?![\\u0621-\\u064a])`).exec(sSize);
  if (piecePackM && !packM) {
    const total = +piecePackM[1] * +piecePackM[2];
    if (total > 1 && total <= 10000) {
      return { known: true, count: total, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: false,
        sizeBase: null, sizeVal: null, sizeText: '', totalG: null, wholeSize: false, key: `${total}|pc|?` };
    }
  }
  // «500 ورقة» is a ream of paper: the grams in the name are the paper's weight per square metre, not the pack, so the
  // row carries NO WEIGHT — a per-kg figure from «80 جرام» would be nonsense. The sheets are a real piece count,
  // though, and the card already prices them per sheet, so the table prices them the same way (owner's report,
  // 16 Dec 2026: the card printed 0.36/قطعة and the comparison printed «—» for the same offer).
  if (/\d+\s*(?:ورقة|ورقه|ورق|sheets?)(?![\u0621-\u064a\p{L}\p{N}])/iu.test(sSize)) {
    const rm = /(\d+)\s*(?:ورقة|ورقه|ورق|sheets?)/iu.exec(sSize) || /(\d+)\s*(?:ورقة|ورقه|ورق|sheets?)/iu.exec(s0);
    const sheets = rm ? +rm[1] : null;
    if (sheets && sheets >= 1 && sheets <= 10000) {
      return { known: true, count: sheets, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: false,
        sizeBase: null, sizeVal: null, sizeText: sSize, totalG: null, wholeSize: false, key: null };
    }
    return { ...unknown, sizeText: sSize };
  }
  // «36.5*4 جم»: the size field is a product with a decimal factor, so the total is the multiplication. Read before
  // every other rule, because the decimal point breaks the «size x count» patterns below.
  {
    const px = /=/.test(sSize) ? null : /^\s*(\d+(?:[.,]\d+)?)\s*[x×*]\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي)(?![\u0621-\u064a])/i.exec(sSize);
    if (px) {
      const [base, mul2, label] = UNIT_NORM[px[3]] || [null, 1, px[3]];
      const tot = Math.round(parseFloat(String(px[1]).replace(',', '.')) * parseFloat(String(px[2]).replace(',', '.')) * mul2 * 1000) / 1000;
      if (base && tot >= 10) {
        // «2×900 جرام» is two packs of 900 g, not one pack of 1800 g: the total is the whole pack (so the weight is
        // never multiplied again) and the piece count is the integer factor. «36.5*4 جم» is four 36.5 g packs, the
        // same reading. A factor that is not a small whole number is a size pair, and the count stays 1.
        const f1 = parseFloat(String(px[1]).replace(',', '.'));
        const f2 = parseFloat(String(px[2]).replace(',', '.'));
        const smallInt = (x) => Number.isInteger(x) && x >= 2 && x <= 50;
        // The piece count is the small whole factor and the size is the other one, whichever side it sits on
        // («2×900 جرام» and «36.5*4 جم» are the same shape). Two small factors are left alone: that is a pack of
        // pieces, and the piece-pack rule above already owns it.
        const pieces = smallInt(f1) && !smallInt(f2) ? f1 : smallInt(f2) && !smallInt(f1) ? f2 : 1;
        return { known: true, count: pieces, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
          sizeBase: base, sizeVal: tot, sizeText: `${tot}${label}`, totalG: base === 'g' ? tot : null, wholeSize: true,
          key: `1|${base}|${tot}` };
      }
    }
  }
  // The size field sometimes prints the total outright: «٨ × ٨٠ جم = ٨٠٠ جم». The stated total is read, never
  // recomputed from the factors (the 8 + 2 free packs are 10 x 80 g, not 8 x 80).
  {
    const eq = /=\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي)(?![\u0621-\u064a])/i.exec(sSize);
    if (eq) {
      const [base, mul2, label] = UNIT_NORM[eq[2]] || [null, 1, eq[2]];
      const tot = Math.round(parseFloat(String(eq[1]).replace(',', '.')) * mul2 * 1000) / 1000;
      if (base && tot >= 10) {
        return { known: true, count: 1, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
          sizeBase: base, sizeVal: tot, sizeText: `${eq[1]}${label}`, totalG: base === 'g' ? tot : null, wholeSize: false,
          key: `1|${base}|${tot}` };
      }
    }
  }
  // «285 جم + 285 جم» / «٩٥٠ مل + ٩٥٠ مل»: two parts of the SAME kind add up to the pack total, exactly as the card
  // reads them. A mixed bundle («1 كجم + 750 مل») is left alone: two different things do not add.
  {
    const tu = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\u0621-\u064a\p{L}\p{N}])\s*\+\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\u0621-\u064a\p{L}\p{N}])/iu.exec(sSize);
    const kindOf = (u) => (/^(كجم|كيلو|جرام|جم|kg|gm|g)$/i.test(u) ? 'g' : /^(لتر|مل|ملي|l|ml)$/i.test(u) ? 'ml' : '');
    if (tu && kindOf(tu[2]) && kindOf(tu[2]) === kindOf(tu[4])) {
      const tot = (parseFloat(String(tu[1]).replace(',', '.')) * (/^(كجم|كيلو|لتر|kg|l)$/i.test(tu[2]) ? 1000 : 1))
        + (parseFloat(String(tu[3]).replace(',', '.')) * (/^(كجم|كيلو|لتر|kg|l)$/i.test(tu[4]) ? 1000 : 1));
      if (tot >= 10) {
        const base = kindOf(tu[2]);
        return { known: true, count: 1, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
          sizeBase: base, sizeVal: Math.round(tot * 1000) / 1000, sizeText: `${tot}${base === 'g' ? 'جم' : 'مل'}`,
          totalG: base === 'g' ? Math.round(tot * 1000) / 1000 : null, wholeSize: false, key: `1|${base}|${Math.round(tot * 1000) / 1000}` };
      }
    }
  }
  // The NAME often states «M × N» while the size field states one part or the whole total:
  //   «٢٠٠ ملل» + «١٠٠ ملل × ٢ قطعه»   -> the size is already M x N, the count is 1
  //   «٥١٠ جم * ٢ ق»                    -> the size is one part, the count is 2
  // Both are decided by comparing the size field with M and with M x N; nothing is guessed.
  if (!packM && sizeVal) {
    const nA = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])\s*[x×*]\s*(\d+)(?![0-9])(?!\s*\+)/i.exec(sSize)
      || /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])\s*[x×*]\s*(\d+)(?![0-9])(?!\s*\+)/i.exec(s0);
    const nB = nA ? null : (/(\d+)\s*[x×*]\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])/i.exec(sSize)
      || /(\d+)\s*[x×*]\s*(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|ملل|مل|ملي)(?![\u0621-\u064a])/i.exec(s0));
    let part = null, mult = null, unit = null;
    if (nA) { part = parseFloat(String(nA[1]).replace(',', '.')); mult = +nA[3]; unit = nA[2]; }
    else if (nB) { part = parseFloat(String(nB[2]).replace(',', '.')); mult = +nB[1]; unit = nB[3]; }
    // «36.5*4 جم» writes the size first and the piece count second: a small second number beside a large first one
    // is a count, not a size.
    if (part !== null && mult !== null && mult > 20 && part <= 20) { const t2 = part; part = mult; mult = t2; }
    // «70*90 كيلو» is a size in centimetres, not 6300 pieces: a multiplier that large is a dimension pair.
    if (part && mult > 1 && mult <= 50 && part >= 1 && part <= 5000) {
      const near = (a, b) => b > 0 && Math.abs(a - b) / Math.max(1, b) <= 0.02;
      const [base, mul2, label] = UNIT_NORM[unit] || [null, 1, unit];
      if (base && near(sizeVal, part * mul2 * mult)) {
        const tot = Math.round(part * mul2 * mult * 1000) / 1000;
        // The size already holds the whole pack («2×900 جرام» = 1800 g in two jars): the weight is never multiplied
        // again, but the PACK IS two pieces, and calling it one piece printed 199.95/قطعة for a jar that costs 99.98
        // (owner's report, 16 Dec 2026: the twin row «900+900 جم» printed 99.98). The grouping key stays the whole
        // pack, so the two spellings of the same pack still sit in one comparison.
        return { known: true, count: mult, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
          sizeBase: base, sizeVal: tot, sizeText: `${part * mult}${label}`, totalG: base === 'g' ? tot : null, wholeSize: true,
          key: `1|${base}|${tot}` };
      }
      if (base && near(sizeVal, part * mul2)) {
        return { known: true, count: mult, countKnown: true, explicit: true, multiSize: false, sizeFieldHasUnit: true,
          sizeBase: base, sizeVal: Math.round(part * mul2 * 1000) / 1000, sizeText: `${part}${label}`,
          totalG: base === 'g' ? Math.round(part * mul2 * mult * 1000) / 1000 : null, wholeSize: false,
          key: `${mult}|${base}|${Math.round(part * mul2 * 1000) / 1000}` };
      }
    }
  }
  if (packM) { const [base, mul, label] = UNIT_NORM[packM[3]]; sizeBase = base; sizeVal = Math.round(parseFloat(packM[2]) * mul * 1000) / 1000; sizeText = `${packM[2]}${label}`; }
  let s = packM ? (s0 + ' ' + sSize.replace(packM[0], ' # ')) : sm ? (s0 + ' ' + sSize).replace(sm[0], ' # ') : s0;
  const cands = [];
  let m;
  if (packM) cands.push(+packM[1]);
  if (!packM && (m = /(\d+)\s*[x×]\s*#/.exec(s))) cands.push(+m[1]);
  // «٤+٢ كجم» is ONE pack of 6 kg, not six pieces of 6 kg: the two parts are added and the pack counts as one unit.
  // Which reading is right is decided by the figure the record already carries (within 2%), never by a guess, so a
  // row can only change when the data already states the summed price (owner's rule, 14 Dec 2026).
  const sumM = /(\d+(?:\.\d+)?)\s*\+\s*(\d+(?:\.\d+)?)\s*(كجم|كيلو|كيلوجرام|جم|جرام|لتر|مل|ملي|ك|ل)(?![\u0621-\u064a])/.exec(sSize) || /(\d+(?:\.\d+)?)\s*\+\s*(\d+(?:\.\d+)?)\s*(كجم|كيلو|كيلوجرام|جم|جرام|لتر|مل|ملي|ك|ل)(?![\u0621-\u064a])/.exec(s0);
  if (sumM && !packM) {
    const [base, mul, label] = UNIT_NORM[sumM[3]] || (sumM[3] === 'ك' ? ['g', 1000, 'كجم'] : sumM[3] === 'ل' ? ['ml', 1000, 'لتر'] : []);
    const total = (parseFloat(sumM[1]) + parseFloat(sumM[2])) * (mul || 0);
    const stored = Number(o.unitPrice);
    const perUnit = total > 0 ? (o.price / (total * (base === 'g' ? 1 : 1))) * 1000 : null;
    const matches = stored > 0 && perUnit !== null && Math.abs(perUnit - stored) / stored <= 0.02;
    if (matches) { sizeBase = base; sizeVal = Math.round(total * 1000) / 1000; sizeText = `${parseFloat(sumM[1]) + parseFloat(sumM[2])}${label}`; }
  }
  // «٩+٣» states the pack as a sum, and it is printed in the size field as often as in the name («500 مل 1+1»,
  // «١٠٥ جم ٣+٩ قطعة»). The size field is read first (owner's decision, 16 Dec 2026: «9+3 يعني 12 عبوة»).
  const plusFromSize = /(\d+)\s*\+\s*(\d+)/.test(sSize);
  const plusSrc = plusFromSize ? sSize : s0;
  const plusM = /(\d+)\s*\+\s*(\d+)/.exec(plusSrc);
  // a sum of two numbers is a pack count only when neither number is a size: «30 + 35 cm» is two trays, not 65 pieces
  // A sum of two numbers is a piece count only when the numbers are pieces. The unit written after them decides,
  // and it can be any measure the shops print - sizes, wattage, storage, capacity - not just the few this guard knew
  // («شاحن ٦٥ + ٢٠ واط» read as 85 pieces before, 14 Dec 2026).
  const NOT_A_COUNT = 'cm|mm|gb|tb|mb|kb|ml|kg|w|v|a|mah|hz|ghz|watt|volt|amp|inch|in|سم|مم|متر|مل|لتر|جم|جرام|كجم|كيلو|كيلوجرام|جيجا|ميجا|تيرا|جيجابايت|ميجابايت|كيلوبايت|واط|كيلوواط|فولت|امبير|أمبير|مللي|بوصة|بوصه|إنش|انش|هرتز|كيلوهرتز|لومن|مقاس';
  // The sum produced a weight/volume total: read from the base unit, not from the printed label («1800جم» is a
  // weight total just as «1.8كجم» is, and the label test missed the first form - 17 Dec 2026).
  const summed = sumM && sizeVal !== null && (sizeBase === 'g' || sizeBase === 'ml') && !packM;
  // The size field sometimes states the WHOLE pack already («600 مل» beside «200 ml - 2 + 1 Pieces»): the sum counts
  // what the size describes, so when the size equals sum x one part (within 2%) it is not multiplied again.
  const partM = /(\d+(?:[.,]\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|kg|gm|g|ml|l)(?![\p{L}\p{N}])/iu.exec(s0);
  const wholeBySum = (() => {
    if (!plusM || sizeVal === null) return false;
    const sum = +plusM[1] + +plusM[2];
    if (!(sum > 1)) return false;
    if (partM) {
      const part = parseFloat(String(partM[1]).replace(',', '.')) * (/^(كجم|كيلو|لتر|kg|l)$/i.test(partM[2]) ? 1000 : 1);
      const tot = sum * part;
      if (tot > 0 && Math.abs(sizeVal - tot) / Math.max(1, sizeVal) <= 0.02) return true;
    }
    // «1260 جم» beside «105 - Pack of 9+3»: the part carries no unit, so the size divided by the sum is looked for
    // in the name as a number («105»).
    const each = Math.round(sizeVal / sum);
    // Only when the sum sits in the NAME (the size field's own index would slice the name at the wrong place), and the
    // sum itself is removed first: «٨ + ٢ قطع ٨٠ جرام» has an 8 in the sum, and that 8 is a part, not the total.
    if (plusFromSize) return false;
    const rest = s0.slice(0, plusM.index) + ' ' + s0.slice(plusM.index + plusM[0].length);
    return each > 1 && new RegExp('(?:^|\\D)' + each + '(?:\\D|$)').test(rest);
  })();
  let sumCount = null;
  // A size field that states its own count («١٢ قطعة») or its own product («6 جم × 12», «105*12 جم») already carries the
  // pack count: the name's sum is not a second multiplier. The piece word that belongs to the sum is removed first.
  const sNoSum = sSize.replace(/(\d+)\s*\+\s*(\d+)\s*(?:قطعة|قطعه|قطع|ق|عبوة|عبوه|كيس|اكياس|ظرف|اظرف|علبة|علبه|فتلة|كبسولة|قرص|شريحة|لفة)?/, ' ');
  const sizeOwnCount = /(\d+)\s*(?:قطعة|قطعه|قطع|ق|ظرف|اظرف|علبة|عبوه|عبوة|كيس|حبة|فتلة|كبسولة|قرص|شريحة|لفة)(?![\u0621-\u064a])/.test(sNoSum)
    || /\d+(?:[.,]\d+)?\s*(?:كجم|كيلو|جرام|جم|لتر|مل|ملي)\s*[x×*]\s*\d+(?!\s*\+)|\d+\s*[x×*]\s*\d+(?:[.,]\d+)?\s*(?:كجم|كيلو|جرام|جم|لتر|مل|ملي)/i.test(sSize);
  if (!packM && !summed && !wholeBySum && !multiSize && !sizeOwnCount && plusM && !new RegExp('^\\s*(?:' + NOT_A_COUNT + ')(?=\\s|$|[^\\p{L}\\p{N}])','iu').test(plusSrc.slice(plusM.index + plusM[0].length))) {
    sumCount = +plusM[1] + +plusM[2];
    cands.push(sumCount);
  }
  if (!packM) {
    // a single number that is one part of the sum is not a competing count («٥ + ١ قطع» is six, not five or one), and
    // when it is skipped the scan moves to the next count in the text («… ٥+١ قطع ٤٨ جم/انواع ١٢ قطعة» is twelve).
    // When the size field states the count itself («١٢ قطعة»), that count is the one that is used.
    const re = new RegExp('(\\d+)\\s*' + COUNT_WORDS, 'g');
    const src = sizeOwnCount ? sNoSum : s;
    while ((m = re.exec(src))) {
      const c = +m[1];
      if (!(sumCount && (c === +plusM[1] || c === +plusM[2]))) { cands.push(c); break; }
    }
  }
  if (!packM && !cands.length && (m = /[x×]\s*(\d+)/.exec(s))) cands.push(+m[1]);
  // pieces x packs with no weight/volume (e.g. "500 منديل x 6 قطع"): the total piece count is the product
  if (!sm && (m = new RegExp('(\\d+)\\s*(?:' + COUNT_WORDS + ')?\\s*[x×]\\s*(\\d+)').exec(s))) {
    const qa = +m[1], qb = +m[2];
    // a pack of A x B pieces; not a product name like 3x1 and not a size in cm like 190x133
    if (qa >= 2 && qb >= 2 && Math.max(qa, qb) >= 200 && Math.min(qa, qb) <= 12 && !(qa >= 50 && qb >= 50) && qa * qb <= 6000) cands.splice(0, cands.length, qa * qb);
  }
  // The pack can be written in the size field alone («500 × 3», «500 × 6», «500*6»): read the same product there,
  // with the same guards, and only when the name itself stated no count. A 500×3 carton used to sit inside a 500×6
  // comparison reading «كمية غير معروفة», so it carried no «different quantity» mark at all (owner's report, 15 Dec 2026).
  if (!sm && sSize) {
    const zm = /(\d+)\s*[x×*]\s*(\d+)/.exec(sSize);
    if (zm) {
      const za = +zm[1], zb = +zm[2];
      const packOk = za >= 2 && zb >= 2 && Math.max(za, zb) >= 200 && Math.min(za, zb) <= 12 && !(za >= 50 && zb >= 50) && za * zb <= 6000;
      // No count in the name: the size field is the only place the pack is written.
      if (packOk && !cands.length) cands.push(za * zb);
      // The name counted the sheets («500 منديل 6*ق») and the size field states the same pair («500*6»): the pack is
      // the product, not the single sheet. Only when the name's figure is one of the two numbers the size field prints.
      else if (packOk && cands.length === 1 && (cands[0] === za || cands[0] === zb) && Math.min(za, zb) <= 12) cands.splice(0, cands.length, za * zb);
    }
  }
  if (new Set(cands).size > 1) return unknown; // the name contradicts itself: not guessed
  let count = cands.length ? cands[0] : null;
  if (count !== null && !(count >= 1 && count <= 10000)) return unknown;
  // `explicit`: the count is written in the data. A single size with no count is one pack (count 1, a known
  // quantity); a size field listing two capacities is not, and its count stays unknown.
  const explicit = cands.length > 0;
  const countKnown = explicit || (!multiSize && sizeVal !== null);
  // A weight/volume sum («900+900 جم», «500 مل 1+1») is TWO packs of that size: the size is their total (1800 g), so
  // the row is one whole pack by weight and two by piece. Counting it as one piece printed 199.95/قطعة for a pack
  // whose two jars cost 99.98 each (owner's report, 16 Dec 2026).
  const sumParts = summed ? 2 : 0;
  if (count === null && sizeVal !== null) count = sumParts || 1;
  // A pack sold by piece count («24ق», «24 قطعة», «24 pcs»): the unit price is the price divided by the number of
  // pieces. The owner's rule, 14 Dec 2026, in his words: «المفروض تقسم السعر علي عدد القطع عشان يظبط معاك سعر
  // القطعة». It only fills a reading the name could not produce, so no row that already showed a figure moves.
  if (count === null) {
    const PIECE = new RegExp('(\\d+)\\s*(?:' + COUNT_WORDS + '|فتلة|فتله|كبسولة|كبسوله|قرص|أقراص|اقراص|شريحة|شريحه|لفة|لفه|رول|كيس|اكياس|زجاجة|زجاجه|ق|pc|pcs|piece|pieces)(?![\\p{L}\\p{N}])', 'iu');
    const pm = PIECE.exec(sSize) || PIECE.exec(s0);
    // «5+1 ق» states a pack of six pieces
    const SUMW = 'ق|قطعة|قطعه|قطع|عبوة|عبوه|رول|لفة|لفه|كيس|اكياس|زجاجة|زجاجه|فتلة|فتله|كبسولة|كبسوله|قرص|شريحة|شريحه|pc|pcs|piece|pieces';
    const psum = new RegExp('(\\d+)\\s*\\+\\s*(\\d+)\\s*(?:' + SUMW + ')(?![\\p{L}\\p{N}])', 'iu').exec(sSize)
      || new RegExp('(\\d+)\\s*\\+\\s*(\\d+)\\s*(?:' + SUMW + ')(?![\\p{L}\\p{N}])', 'iu').exec(s0);
    const n = psum ? (+psum[1] + +psum[2]) : (pm ? +pm[1] : null);
    // Where the data already carries a different figure for the same row, the two disagree and the reader gets
    // neither: the row stays «—» and goes to the review list instead of publishing a number the data contradicts.
    const storedPiece = Number(o.unitPrice);
    const disagrees = storedPiece > 0 && o.price > 0 && n && Math.abs(o.price / n - storedPiece) / storedPiece > 0.02;
    if (n && n >= 1 && n <= 10000 && !disagrees) {
      return { known: true, count: n, countKnown: true, explicit: true, multiSize, sizeFieldHasUnit,
        sizeBase, sizeVal, sizeText, totalG: sizeVal, key: null };
    }
  }
  if (count === null) return unknown;
  // The size field can state the WHOLE pack's weight while the name adds the piece count («اطياب بيف برجر ١٥ قطعة
  // ١٫٥ كجم»): the 1.5 kg is the pack total, not 1.5 kg per piece, so the weight is never multiplied by the count
  // (owner's correction, 14 Dec 2026: 439.95 for 1.5 kg is 293.30/kg, not 19.55/kg). Detected only when the size
  // field states ONE capacity and the name repeats that same capacity; a gift/sum pack («500 مل + 50 مل مجانا»)
  // is left exactly as it was - those need an eye, not a rule.
  const nameCaps = capToks(s0);
  // The summed weight IS the whole pack: its size already holds both parts, so the weight is never multiplied again.
  let wholeSize = summed;
  // A size field that states the pack as «2×900 جرام» multiplies into the total (1800) while the piece count is the
  // first number (2): without this the row printed 199.95/قطعة for two 900 g jars, while its twin row («900+900 جم»)
  // printed 99.98 (owner's report, 16 Dec 2026). Only when the total really is the product does the count apply.
  if (!wholeSize && sizeVal && count === 1) {
    const xm = /(\d+)\s*[x×*]\s*(\d+(?:\.\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|ل)(?![\u0621-\u064a])/.exec(sSize)
      || /(\d+)\s*[x×*]\s*(\d+(?:\.\d+)?)\s*(كجم|كيلو|جرام|جم|لتر|مل|ملي|ل)(?![\u0621-\u064a])/.exec(s0);
    if (xm) {
      const a = +xm[1], b = +xm[2];
      const mul = (UNIT_NORM[xm[3]] || [null, 1])[1];
      const tot = a * b * mul;
      if (a >= 2 && tot > 0 && Math.abs(sizeVal - tot) / tot <= 0.02) { count = a; wholeSize = true; }
    }
  }
  // «٢ × ٨٠٠-٨٥٠ جم»: a pack of two pieces whose single size is printed as a RANGE. The range describes one piece, so
  // the count is the number before the × and the piece size is the range's lower bound - exactly the reading the
  // record carries (carrefour «شهد دجاجتين كاملتين ٨٠٠-٨٥٠ جم», 17 Dec 2026: 289.99 for 2 x 800 g = 181.24/kg, and the
  // table printed 0.45 because the range broke the plain × rule and the 800 was read as a piece count).
  if (!packM && count !== null) {
    const xr = /(\d+)\s*[x×*]\s*(\d+)\s*[-–]\s*(\d+)\s*(كجم|كيلو|كيلوجرام|جرام|جم|لتر|مل|ملي|ل)(?![\u0621-\u064a])/.exec(sSize)
      || /(\d+)\s*[x×*]\s*(\d+)\s*[-–]\s*(\d+)\s*(كجم|كيلو|كيلوجرام|جرام|جم|لتر|مل|ملي|ل)(?![\u0621-\u064a])/.exec(s0);
    if (xr) {
      const n = +xr[1], lo = +xr[2];
      const [base, mul] = UNIT_NORM[xr[4]] || [];
      if (n >= 2 && lo > 0 && base && sizeVal !== null && sizeVal > 0) {
        count = n;
        sizeBase = base; sizeVal = lo * mul; sizeText = `${lo}${xr[4]}`;
        wholeSize = false;
      }
    }
  }
  // The name may state no capacity at all («1 كجم» + «… 20 قطعة»): the size field's own weight is then the whole
  // pack, not the weight of one piece (owner's report, 16 Dec 2026: 124.95 for 1 kg read as 6.25/kg).
  const wholeCand = !packM && !multiSize && !plusM && !/(مجان|هدي)/.test(s0)
    && (nameCaps.length === 1 || (nameCaps.length === 0 && sizeFieldHasUnit)) && count > 1;
  if (wholeCand && sizeVal) {
    // Which reading is right is decided by the figure the record already carries, never by a guess: «اطياب بيف برجر
    // ١٥ قطعة ١٫٥ كجم» records 293.30/kg (the 1.5 kg is the pack), «ديتول صابون ١١٠ جم ٤ قطع» records 340.91/kg
    // (110 g is one bar). Only when the whole-pack reading is what the data states (within 2%) does it win; with no
    // recorded figure the old reading stands, so a row can never get worse from this rule.
    const stored = Number(o.unitPrice);
    const perWhole = (o.price / (sizeVal / 1000));
    const perEach = (o.price / ((sizeVal * count) / 1000));
    if (Number.isFinite(stored) && stored > 0) {
      const dWhole = Math.abs(perWhole - stored) / stored, dEach = Math.abs(perEach - stored) / stored;
      wholeSize = dWhole < 0.02 && dWhole < dEach;
    } else {
      // No recorded figure to compare against: a pack line of 250 g/ml or more is the whole pack («1 كجم 25 قطعة»),
      // while a small one is the size of a single piece («110 جم 4 قطع»). Never applied to a gift/sum pack.
      wholeSize = sizeVal >= 250;
    }
  }
  // A size field that lists two capacities («1.5 لتر / 600 مل») does not state how many pieces the pack holds. The
  // count used to come back as 1 while countKnown said false, so the card printed «1» beside an unknown quantity
  // (owner's report, 17 Dec 2026). Unknown is null, never a made-up 1.
  if (multiSize && !countKnown) count = null;
  const totalG = sizeBase === 'g' ? (wholeSize ? sizeVal : count === null ? null : sizeVal * count) : null;
  // The grouping key is the QUANTITY, so a 15-piece 1.5 kg pack sits with the plain 1.5 kg pack of the same product.
  return { known: true, count, countKnown, explicit, multiSize, sizeFieldHasUnit, sizeBase, sizeVal, sizeText, totalG, wholeSize, key: `${wholeSize ? 1 : count}|${sizeBase || '?'}|${sizeVal ?? '?'}` };
}

const r2 = (x) => Math.round(x * 100) / 100;
/** Unit prices computed from the quantity: per piece, per kg (weight known), per litre (volume known). `basis` is the unit the product is compared on
 *  (kg for weight, litre for volume, piece otherwise) and `unitRaw` the unrounded value used for ranking. Null where it cannot be computed. */
export function qtyPrices(o, q = parseQty(o)) {
  const none = { perPiece: null, perKg: null, perLitre: null, basis: null, unit: null, unitRaw: null };
  // 18 Dec 2026: «4+1»/«1+4» before ONE weight is a pack composition (Carrefour prints «MORO MP 4+1 200 G» where
  // 200 g is the whole pack, tag «1 Pack»). The record's sizeValue is exactly that printed weight, so it is the TOTAL,
  // and multiplying it by the composition printed a per-kilo figure the card did not show.
  if (Number(o.sizeValue) >= 10 && /\d\s*\+\s*\d/.test(String(o.name || '') + ' ' + String(o.size || ''))) {
    const du = String(o.sizeUnit || '').toLowerCase();
    if ((du === 'g' || du === 'ml') && Math.abs(Number(o.sizeValue) - Number(o.price) * 0 - Number(o.sizeValue)) < 1) {
      const b = du === 'g' ? 'kg' : 'litre';
      const unit = r2((o.price / Number(o.sizeValue)) * 1000);
      return { perPiece: null, perKg: b === 'kg' ? unit : null, perLitre: b === 'litre' ? unit : null,
        basis: b, unit, unitRaw: o.price };
    }
  }
  // 15 Dec 2026: the printed size does not always state a unit («1 ك» on the Kazyon flyer), while the record carries
  // the machine size. The comparison printed «—» for a product whose size is known. Read the machine size as the
  // record's whole weight/volume BEFORE the unknown-quantity early return, so the row gets a real unit price.
  if (!q.rangeWide && !(q.sizeVal > 0) && Number(o.sizeValue) >= 10) {
    const u = String(o.sizeUnit || '').toLowerCase();
    if (u === 'g' || u === 'ml') q = { ...q, known: true, count: 1, countKnown: true, explicit: false, multiSize: false, sizeFieldHasUnit: true, sizeBase: u, sizeVal: Number(o.sizeValue), wholeSize: false };
  }
  if (!q.known || !(o.price > 0)) return none;
  // 15 Dec 2026: the printed size text does not always state a unit («1 ك», «1.5»), while the record carries the
  // machine size. The comparison then printed «—» for a product whose size is known. The machine size is the total of
  // the record, so it is used as one pack of that weight/volume.
  if (!q.rangeWide && !(q.sizeVal > 0) && Number(o.sizeValue) > 0) {
    const u = String(o.sizeUnit || '').toLowerCase();
    if ((u === 'g' || u === 'ml') && Number(o.sizeValue) >= 10) q = { ...q, known: true, count: 1, countKnown: true, explicit: false, multiSize: false, sizeFieldHasUnit: true, sizeBase: u, sizeVal: Number(o.sizeValue), wholeSize: false };
  }
  // Pack count unknown (two capacities in the size field): a price per piece or per litre would be a guess, so the
  // row says «غير معروفة» and ranking falls back to the price itself.
  if (q.countKnown === false) {
    // The pack count is not in the data, so no unit price is computed at all: the size field states the size of ONE
    // unit, not the total, and a price per litre from it would be off by the pack count (owner's correction 12 Dec).
    const b = q.sizeBase === 'g' ? 'kg' : q.sizeBase === 'ml' ? 'litre' : 'piece';
    return { ...none, basis: b, unitRaw: o.price };
  }
  const perPiece = r2(o.price / q.count);
  const qty = q.wholeSize ? 1 : q.count; // a whole-pack weight is the total, never multiplied by the piece count
  const perKgRaw = q.sizeBase === 'g' ? (o.price / (q.sizeVal * qty)) * 1000 : null;
  const perLRaw = q.sizeBase === 'ml' ? (o.price / (q.sizeVal * qty)) * 1000 : null;
  const basis = perKgRaw !== null ? 'kg' : perLRaw !== null ? 'litre' : 'piece';
  const unitRaw = basis === 'kg' ? perKgRaw : basis === 'litre' ? perLRaw : o.price / q.count;
  return { perPiece, perKg: perKgRaw === null ? null : r2(perKgRaw), perLitre: perLRaw === null ? null : r2(perLRaw), basis, unit: r2(unitRaw), unitRaw };
}

/** One comparison group from the offers of ONE product. `entries` is the whole list in display order:
 *  1) the main group = same quantity EXACTLY, cheapest first by UNIT price (one offer per store); 2) other quantities (source order, no ranking); 3) unknown quantity.
 *  Only the main group feeds "cheapest" and the saving (computed from the unit price). `kind` maps offer id -> 'main' | 'diff' | 'unk'.
 *  anchorKey (optional) picks the main quantity (the quantity of the offer being looked at). */
export function buildGroup(items, anchorKey = null) {
  const qs = items.map((o) => ({ o, q: parseQty(o) }));
  const byKey = new Map();
  for (const x of qs) if (x.q.known) { if (!byKey.has(x.q.key)) byKey.set(x.q.key, []); byKey.get(x.q.key).push(x.o); }
  let primaryKey = null;
  if (anchorKey && byKey.has(anchorKey)) primaryKey = anchorKey;
  else { let best = -1; for (const [k, l] of byKey) { const n = new Set(l.map((o) => o.store)).size * 10000 + l.length; if (n > best) { best = n; primaryKey = k; } } }
  const unitOf = (o) => qtyPrices(o).unitRaw;
  const perStore = new Map(); for (const o of primaryKey ? byKey.get(primaryKey) : []) { const c = perStore.get(o.store); if (!c || unitOf(o) < unitOf(c)) perStore.set(o.store, o); }
  const main = [...perStore.values()].sort((a, b) => unitOf(a) - unitOf(b) || a.price - b.price);
  const mainIds = new Set(main.map((o) => o.id));
  // An unknown pack count is NOT a different quantity: the row belongs to the same comparison, it just cannot be
  // ranked (no price per piece / per litre), so it carries no badge and no «cheapest» tag.
  // One row per store in EVERY section: a store that appears twice on the comparison card reads as two offers from
  // one shop under a heading that says «متوفر في متجر واحد» (owner's report, 13 Dec 2026). The cheapest row of the
  // store wins, and a store already shown in `main` is not shown again.
  const usedStores = new Set(main.map((o) => o.store));
  const onePerStore = (list) => {
    const best = new Map();
    for (const o of list) {
      if (usedStores.has(o.store)) continue;
      const c = best.get(o.store);
      if (!c || unitOf(o) < unitOf(c) || (unitOf(o) === unitOf(c) && o.price < c.price)) best.set(o.store, o);
    }
    const out = [...best.values()];
    for (const o of out) usedStores.add(o.store);
    return out;
  };
  const sameQty = onePerStore(qs.filter((x) => x.q.countKnown === false).map((x) => x.o));
  const sameIds = new Set(sameQty.map((o) => o.id));
  const diffQty = onePerStore(qs.filter((x) => x.q.known && x.q.countKnown !== false && x.q.key !== primaryKey).map((x) => x.o));
  const unknownQty = onePerStore(qs.filter((x) => !x.q.known).map((x) => x.o));
  // a same-quantity offer that lost to a cheaper offer of its own store is not shown (as before), so it is in none of the lists
  const entries = [...main, ...sameQty, ...diffQty, ...unknownQty];
  const kind = new Map([...main.map((o) => [o.id, 'main']), ...sameQty.map((o) => [o.id, 'same']), ...diffQty.map((o) => [o.id, 'diff']), ...unknownQty.map((o) => [o.id, 'unk'])]);
  const ref = entries[0] || items[0];
  const bi = detectBrand(normalizeAr(ref.name));
  const hasSave = main.length >= 2;
  return {
    id: 'g-' + ref.id, title: ref.name, brand: bi ? bi.name : null, entries, main, diffQty, unknownQty, kind, all: items, ids: new Set(items.map((o) => o.id)),
    stores: new Set(items.map((o) => o.store)).size, min: main.length ? main[0].price : 0, max: main.length ? main[main.length - 1].price : 0,
    saveVsMax: hasSave ? r2(main[main.length - 1].price - main[0].price) : 0, // same quantity: the unit-price gap times the pack size = the price gap category: ref.category,
  };
}
