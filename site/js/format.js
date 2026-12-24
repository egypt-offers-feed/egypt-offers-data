// Localization helpers for data values (dates, units, sizes, categories, delivery text).
const UNIT_EN = { 'كجم': 'kg', 'كيلو': 'kg', 'جم': 'g', 'جرام': 'g', 'لتر': 'L', 'ل': 'L', 'مل': 'ml', 'ملي': 'ml', 'قطعة': 'pc', 'قطعه': 'pc', 'قطع': 'pcs', 'ق': 'pc',
  'سم': 'cm', 'سنتيمتر': 'cm', 'مم': 'mm', 'مليمتر': 'mm', 'بوصة': 'in', 'بوصه': 'in', 'بوصات': 'in',
  'متر': 'm', 'م': 'm', 'فوطة': 'pads', 'فوطه': 'pads', 'منديل': 'tissues', 'كيس': 'bags', 'علبة': 'pack', 'عبوة': 'pack', 'حبة': 'pc', 'ورقة': 'sheets', 'رول': 'rolls', 'وحدة': 'unit' };
const UNIT_RE = '(كجم|كيلو|جرام|جم|لتر|مل|ملي|قطعة|قطعه|قطع|فوطة|فوطه|منديل|كيس|علبة|عبوة|حبة|ورقة|رول|متر|سنتيمتر|سم|مليمتر|مم|بوصة|بوصه|بوصات)';

/** Unit label for a unitBasis value (e.g. "كجم" -> "kg" in English, unchanged in Arabic). */
export function unitLabel(basis, lang) {
  if (!basis) return '';
  return lang === 'en' ? (UNIT_EN[basis] || basis) : basis;
}

/** "1كجم" -> "1 kg" in English. Arabic text is returned as is. */
export function sizeLabel(size, lang) {
  if (!size || lang !== 'en') return size || '';
  return size.replace(new RegExp(`(\\d+(?:[.,]\\d+)?)\\s*${UNIT_RE}`, 'g'), (_, n, u) => `${n} ${UNIT_EN[u] || u}`)
    .replace(/×/g, '×');
}

export function fmtDate(iso, lang) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(iso || '')) return '';
  const [y, m, d] = iso.split('-').map(Number);
  return new Intl.DateTimeFormat(lang === 'ar' ? 'ar-EG-u-nu-latn' : 'en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' })
    .format(new Date(Date.UTC(y, m - 1, d)));
}

const CAT_EN = {
  'عروض متنوعة': 'Misc. offers', 'لحوم ودواجن وأسماك': 'Meat, poultry & fish', 'ألبان وأجبان': 'Dairy & cheese', 'الألبان والأجبان': 'Dairy & cheese', 'مشروبات': 'Beverages',
  'منظفات المنزل': 'Household cleaners', 'مكرونة وأرز ودقيق': 'Pasta, rice & flour', 'سكر وحلويات': 'Sugar & sweets', 'معلبات وعطارة': 'Canned goods & spices',
  'زيوت وسمن': 'Oils & ghee', 'العناية الشخصية': 'Personal care', 'مناديل وورقيات': 'Tissues & paper', 'حاجات الأطفال': 'Baby products',
  'المجمدات والخضار': 'Frozen & vegetables', 'ملابس': 'Clothing',
  // the categories the data actually uses that the first list left out: in English they used to fall back to
  // the Arabic word, so an English offer page still read «خضار وفاكهة» (supervisor's report, 17 Dec 2026)
  'بقالة': 'Groceries', 'منزل وأجهزة': 'Home & appliances', 'مجمدات': 'Frozen food', 'لحوم باردة': 'Deli meats',
  'منظفات': 'Detergents', 'خضار وفاكهة': 'Fruit & vegetables', 'مخبوزات': 'Bakery', 'حلويات': 'Sweets',
  'أدوات منزلية': 'Houseware', 'إلكترونيات': 'Electronics', 'أجهزة منزلية': 'Home appliances',
  'مستلزمات الكريسماس': 'Christmas supplies', 'لحوم': 'Meat', 'ألبان': 'Dairy', 'عناية شخصية': 'Personal care',
  'دواجن': 'Poultry', 'ورقيات': 'Paper goods', 'خضروات وفواكه': 'Fruit & vegetables', 'لحوم ودواجن': 'Meat & poultry',
  'زيوت': 'Oils', 'مفروشات': 'Home textiles', 'مأكولات طازجة': 'Fresh food', 'مواد غذائية': 'Food staples',
  'أغذية مجمدة': 'Frozen food', 'أسماك': 'Fish', 'منطفات المنزل': 'Household cleaners', 'عناية بالطفل': 'Baby care',
};
export function categoryLabel(cat, lang) { return lang === 'en' ? (CAT_EN[cat] || cat) : cat; }

// Cosmetics sub-sections (our own grouping)
export const COSM_SUB = {
  hair: { ar: 'العناية بالشعر', en: 'Hair care' }, skin: { ar: 'العناية بالبشرة والجسم', en: 'Skin & body' },
  oral: { ar: 'العناية بالفم', en: 'Oral care' }, deo: { ar: 'مزيلات العرق والعطور', en: 'Deodorants & fragrance' },
  shave: { ar: 'الحلاقة', en: 'Shaving' }, feminine: { ar: 'العناية النسائية', en: 'Feminine care' }, other: { ar: 'أخرى', en: 'Other' },
};

const DELIVERY_AR = [
  [/yes,?\s*home delivery from (\d+) branches by phone:?/i, (_, n) => `نعم، توصيل للمنزل من ${n} فروع عبر الهاتف:`],
  [/yes,?\s*scheduled and now delivery/i, () => 'نعم، توصيل مجدول وفوري'],
  [/yes,?\s*site advertises home delivery \(terms not read\)/i, () => 'نعم، الموقع يعلن عن التوصيل للمنزل'],
  [/yes,?\s*online shopping app and site/i, () => 'نعم، عبر التطبيق والموقع'],
  [/\bYes\b,?/i, () => 'نعم،'],
  [/home delivery/i, () => 'توصيل للمنزل'], [/by phone/i, () => 'عبر الهاتف'], [/\bbranches\b/i, () => 'فروع'],
];
/** Delivery text from stores.json is English; show it in Arabic when the UI is Arabic. */
export function deliveryLabel(text, lang) {
  if (!text) return '';
  if (lang === 'en') return text;
  let out = text;
  for (const [re, fn] of DELIVERY_AR) { if (re.test(out)) { out = out.replace(re, fn); if (/^نعم، (توصيل مجدول|الموقع|عبر)/.test(out)) break; } }
  return out;
}
const PHONE_KIND_AR = { 'complaints and suggestions': 'الشكاوى والاقتراحات', support: 'الدعم', 'customer service': 'خدمة العملاء', 'head office only': 'المكتب الرئيسي فقط' };
export function phoneKindLabel(kind, lang) {
  if (!kind) return '';
  if (lang === 'en') return kind;
  const k = kind.toLowerCase();
  if (PHONE_KIND_AR[k]) return PHONE_KIND_AR[k];
  if (k.startsWith('hotline')) return 'الخط الساخن';
  return '';
}
