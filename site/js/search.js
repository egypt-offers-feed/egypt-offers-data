/**
 * Search folding and suggestions. No DOM here: the view decides what to show and when to log.
 *
 * A query is folded the same way on both sides (the typed text and the offer name), so أ/إ/آ/ا,
 * ة/ه, ى/ي, tashkeel, tatweel, Arabic-Indic digits, punctuation and letter case never decide whether
 * a price is found. When a query still returns nothing, suggestQuery proposes what the reader most
 * likely meant — as a choice, never as a silent rewrite: the app shows «هل تقصد: …؟» chips.
 */
import { normalizeAr } from './model.js';

const PUNCT = /[!-/:-@[-`{-~؟،؛٪…«»""'']/g;

/** Fold a word or a whole query: normalizeAr plus punctuation removal and single spaces. */
export function foldSearch(s) {
  return normalizeAr(String(s ?? ''))
    .replace(PUNCT, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

/** Levenshtein distance, stopped as soon as it passes max (a long word pair costs nothing then). */
export function editDistance(a, b, max = 2) {
  if (a === b) return 0;
  const la = a.length, lb = b.length;
  if (Math.abs(la - lb) > max) return max + 1;
  let prev = new Array(lb + 1);
  for (let j = 0; j <= lb; j++) prev[j] = j;
  for (let i = 1; i <= la; i++) {
    const cur = [i];
    let best = i;
    for (let j = 1; j <= lb; j++) {
      const cost = a[i - 1] === b[j - 1] ? 0 : 1;
      const v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + cost);
      cur[j] = v;
      if (v < best) best = v;
    }
    if (best > max) return max + 1;
    prev = cur;
  }
  return prev[lb];
}

/** Every word the catalogue knows, with how often it appears. Tokens shorter than two letters and bare
 *  numbers are dropped: they correct nothing and only add noise. */
export function buildVocab(lists, extraWords = []) {
  const counts = new Map();
  for (const list of lists) {
    for (const o of list || []) {
      for (const w of foldSearch(o && o.name).split(' ')) {
        if (w.length < 2 || /^[0-9]+$/.test(w)) continue;
        counts.set(w, (counts.get(w) || 0) + 1);
      }
    }
  }
  for (const w of extraWords) {
    const f = foldSearch(w);
    if (f.length >= 2) counts.set(f, (counts.get(f) || 0) + 1);
  }
  return counts;
}

/** A word without its Arabic article, so الشوكولاتة and شوكولاتة are the same word for search. */
const bare = (w) => (w.startsWith('ال') && w.length > 3 ? w.slice(2) : w);

/** One typed word → the word the catalogue actually has. Two ways to be a correction, and nothing else:
 *  the reader is still typing it (a prefix, Lady f → ladyfin), or it is a spelling slip that keeps the
 *  first letter (pamers → pampers). A short word allows one edit only, so راديو never turns into عادي. */
export function correctWord(word, vocab, max = 2) {
  if (!word || vocab.has(word)) return word;
  const q = bare(word);
  let best = null, bestScore = Infinity, bestCount = 0;
  for (const [w, n] of vocab) {
    const c = bare(w);
    if (q.length >= 3 && c.startsWith(q) && c.length - q.length <= 4) {
      const score = c.length - q.length;
      if (score < bestScore || (score === bestScore && n > bestCount)) { best = w; bestScore = score; bestCount = n; }
      continue;
    }
    if (!c || c[0] !== q[0]) continue;
    const cap = q.length <= 5 ? 1 : max;
    if (Math.abs(c.length - q.length) > cap) continue;
    const d = editDistance(q, c, cap);
    if (d <= cap && (d < bestScore || (d === bestScore && n > bestCount))) { best = w; bestScore = d; bestCount = n; }
  }
  return best || word;
}

/** The whole query corrected word by word. Unchanged words stay as they are. */
export function correctQuery(raw, vocab, max = 2) {
  const words = foldSearch(raw).split(' ').filter(Boolean);
  const fixed = words.map((w) => correctWord(w, vocab, max));
  return { query: fixed.join(' '), changed: fixed.some((w, i) => w !== words[i]), words, fixed };
}

/**
 * Grocery synonyms, written the way the catalogue writes them (folded): a reader says لبن, the shelf
 * says حليب. The list only proposes — every candidate is run against the real offers before it is
 * shown, so a pair that the catalogue does not carry never appears.
 */
export const SYNONYM_GROUPS = [
  ['لبن', 'حليب'], ['رز', 'ارز'], ['مكرونه', 'معكرونه'], ['جبنه', 'جبن'], ['كلينكس', 'مناديل'],
  ['حفاضات', 'بامبرز'], ['عصير', 'جوس'], ['شاي', 'شاي فتله'], ['زيت', 'زيت طعام'],
  ['دقيق', 'طحين'], ['صابون', 'صابون سائل'], ['مياه', 'مياه معدنية'], ['مسحوق غسيل', 'برسيل'],
  ['سكر', 'سكر ناعم'], ['شامبو', 'شامبو شعر'], ['باستا', 'مكرونه'], ['زبدة', 'زبده'],
];
let SYN = SYNONYM_GROUPS.map((g) => g.map(foldSearch));

/** Replace the built-in groups with the owner's editable list (data/search-synonyms.json).
 *  Each group is words that mean the same thing; every word in a group is offered for any other. */
export function setSynonymGroups(groups) {
  if (!Array.isArray(groups)) return false;
  const clean = groups
    .filter((g) => Array.isArray(g) && g.length > 1)
    .map((g) => [...new Set(g.map(foldSearch).filter(Boolean))])
    .filter((g) => g.length > 1);
  if (!clean.length) return false;
  SYN = clean;
  return true;
}

/** Every catalogue word that means the same thing as this one. */
export function synonymsOf(word) {
  const w = foldSearch(word);
  const out = [];
  for (const group of SYN) if (group.includes(w)) for (const x of group) if (x !== w) out.push(x);
  return out;
}

/** Store and category names close to what was typed, so a dead-end search still offers a way forward. */
export function nearNames(raw, names, max = 2, limit = 3) {
  const q = foldSearch(raw);
  if (!q) return [];
  const out = [];
  for (const name of names || []) {
    const n = foldSearch(name);
    if (!n) continue;
    if (n.includes(q) || q.includes(n)) { out.push([0, name]); continue; }
    const d = editDistance(q, n, max);
    if (d <= max) out.push([d, name]);
  }
  out.sort((a, b) => a[0] - b[0]);
  return out.slice(0, limit).map((x) => x[1]);
}

/**
 * What to offer when a query returned nothing.
 * `run(q)` runs the real filter and returns the matches, so a suggestion is never offered unless it
 * actually finds something. Tiers, cheapest first:
 *   1. the corrected query (Pamers → بامبرز/pampers, spelling slips),
 *   2. the query with its last words dropped (بانتس اكسترا كير بامبرز → بامبرز اكسترا كير),
 *   3. the closest stores and categories, when no word-level fix finds a product.
 */
export function suggestQuery(raw, { vocab, run, stores = [], categories = [], betterThan = 0 }) {
  const q = foldSearch(raw);
  if (!q || q.length < 2) return null;
  const tries = [];
  const words = q.split(' ');
  // meaning first, then spelling: a synonym the shelf actually uses (كلينكس → مناديل) beats a
  // letter-level guess, and only single-word synonyms replace one word — a phrase synonym (زيت طعام)
  // replaces the whole query or nothing, so it can never be spliced into itself.
  for (let i = 0; i < words.length; i++) {
    for (const syn of synonymsOf(words[i])) {
      if (syn.includes(' ')) continue;
      if (words.includes(syn)) continue;
      const cand = words.slice(0, i).concat([syn], words.slice(i + 1)).join(' ');
      if (!tries.includes(cand)) tries.push(cand);
    }
  }
  for (const group of SYN) {
    if (!group.includes(q)) continue;
    for (const syn of group) if (syn !== q && !tries.includes(syn)) tries.push(syn);
  }
  const corrected = correctQuery(raw, vocab);
  if (corrected.changed && corrected.query !== q && !tries.includes(corrected.query)) tries.push(corrected.query);
  for (let n = words.length - 1; n >= 1; n--) {
    const shorter = words.slice(0, n).join(' ');
    if (!tries.includes(shorter)) tries.push(shorter);
  }
  if (betterThan > 0) {
    // The query already found something: offer a synonym only when it finds clearly more
    // (owner's rule, 13 Dec 2026), and take the best of the candidates, not the first one.
    let best = null;
    for (const candidate of tries) {
      const hits = run(candidate) || [];
      if (hits.length > betterThan && (!best || hits.length > best.offers.length)) {
        best = { query: candidate, offers: hits, stores: [], categories: [], changed: true };
      }
    }
    return best || { query: null, offers: [], stores: [], categories: [], changed: false };
  }
  for (const candidate of tries) {
    const hits = run(candidate);
    if (hits && hits.length) return { query: candidate, offers: hits, stores: [], categories: [], changed: true };
  }
  return {
    query: null, offers: [],
    stores: nearNames(q, stores),
    categories: nearNames(q, categories),
    changed: false,
  };
}
