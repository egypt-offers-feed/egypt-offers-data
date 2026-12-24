// Sprite-sheet cell -> CSS background. Cell (col,row) of sheet; each cell cellSize px.
const SHEET_RE = /^sheets\/[A-Za-z0-9_.-]+\.webp$/;
// Flyer pages are .webp or .jpg/.jpeg: 3189 offers point at jpg pages, and every declared magazine page is
// <slug>/pNN.jpg. A .webp-only test silently dropped the in-app flyer as a source for all of them.
const FLYER_RE = /^(?:flyers\/(?:[A-Za-z0-9_.-]+\/)*[A-Za-z0-9_.-]+|magazines\/(?:[A-Za-z0-9_.-]+\/)+p\d+)\.(?:webp|jpe?g)$/i;

export function isValidSheetPath(p) { return typeof p === 'string' && SHEET_RE.test(p); }
/** A path we may build a same-repo image URL from: no traversal, no empty segment, one of the known shapes. */
export function isValidFlyerPath(p) {
  return typeof p === 'string' && !p.includes('..') && !p.includes('//') && FLYER_RE.test(p);
}

export function normalizeSheetsInfo(json, defaults) {
  const ok = (n, max = 200) => Number.isInteger(n) && n > 0 && n <= max;
  if (json && ok(json.cols) && ok(json.rows) && ok(json.cellSize, 4096)) {
    const out = { cols: json.cols, rows: json.rows, cellSize: json.cellSize };
    // the downscaled copies that really exist ship with the sheet info; a card uses one only when it is listed
    if (Array.isArray(json.thumbs)) out.thumbs = json.thumbs.filter((f) => typeof f === 'string');
    // full sheets that ship with the site (the data repo has no copy yet): read them from our own origin
    if (Array.isArray(json.local)) out.local = json.local.filter((f) => typeof f === 'string');
    return out;
  }
  return { ...defaults };
}

/**
 * Returns {url, size, pos} or null (caller shows the category icon).
 * zoom > 1 magnifies the cell inside the same box (used only for a tile whose product is much smaller than its cell),
 * keeping the cell centred, so a small product is not lost in white space.
 */
export function spriteStyle(offer, info, dataBase, thumb = false, zoom = 1) {
  if (!offer || !isValidSheetPath(offer.imgSheet)) return null;
  const { imgCol: c, imgRow: r } = offer;
  if (!Number.isInteger(c) || !Number.isInteger(r)) return null;
  if (c < 0 || r < 0 || c >= info.cols || r >= info.rows) return null;
  const z = Number.isFinite(zoom) && zoom > 1 ? zoom : 1;
  // with z = 1 this is i/(n-1): the cell sits exactly in the box. Zoomed, it keeps the cell centred.
  const px = (i, n) => (n > 1 ? `${(((i + 0.5) * z - 0.5) / (n * z - 1)) * 100}%` : '0%');
  return {
    // A card shows a 256px cell: use the downscaled copy that ships with the site, not the multi-megabyte original.
    // Only when that copy really exists — a missing thumb would be a broken picture, which is worse than a big one.
    url: (() => {
      const base = String(offer.imgSheet).replace(/^.*\//, '');
      const has = thumb && info && Array.isArray(info.thumbs) && info.thumbs.includes(base);
      if (has) return 'data/sheets/t/' + base;
      const ours = info && Array.isArray(info.local) && info.local.includes(base);
      return ours ? 'data/sheets/' + base : dataBase + offer.imgSheet;
    })(),
    size: `${info.cols * z * 100}% ${info.rows * z * 100}%`,
    pos: `${px(c, info.cols)} ${px(r, info.rows)}`,
  };
}


/**
 * The printed cell itself, as a background crop of the flyer page that ships with the site (/pages/<folded path>).
 * Used when the row has no sprite photo: 3,402 of 6,115 offers have a box and no picture, and a card with no picture
 * at all read as an empty white square (owner's report, 16 Dec 2026). The box is percentages of the page, so the
 * same numbers that place the crop in the review tools place it in CSS.
 */
export function flyerCropStyle(offer, pageBase = '/pages/') {
  if (!offer || !isValidFlyerPath(offer.flyerFile)) return null;
  const b = offer.srcBox;
  if (!Array.isArray(b) || b.length !== 4) return null;
  const [x, y, w, h] = b.map(Number);
  if (![x, y, w, h].every(Number.isFinite)) return null;
  if (!(w > 0.5 && h > 0.5) || w > 100 || h > 100) return null;
  if (x + w > 101 || y + h > 101) return null;
  const url = pageBase + String(offer.flyerFile).replace(/[^\w.-]+/g, '_');
  return {
    url,
    size: `${(100 / w) * 100}% ${(100 / h) * 100}%`,
    pos: `${w < 100 ? (x / (100 - w)) * 100 : 0}% ${h < 100 ? (y / (100 - h)) * 100 : 0}%`,
  };
}

const ICONS = {
  'لحوم ودواجن وأسماك': '🍗', 'ألبان وأجبان': '🧀', 'الألبان والأجبان': '🧀', 'مشروبات': '🥤', 'منظفات المنزل': '🧼',
  'مكرونة وأرز ودقيق': '🍝', 'سكر وحلويات': '🍬', 'معلبات وعطارة': '🥫', 'زيوت وسمن': '🫒',
  'العناية الشخصية': '🧴', 'مناديل وورقيات': '🧻', 'حاجات الأطفال': '🍼', 'المجمدات والخضار': '🥦',
  'ملابس': '👕',
};
export function categoryIcon(cat) { return ICONS[cat] || '🛒'; }
