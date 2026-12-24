// Display names (store/brand names are always shown in Latin letters), brand aliases for search,
// and a small product-word dictionary so Arabic and Latin searches meet. Data may override later.
import { normalizeAr } from './model.js';

// stores.json / offers use Arabic names; display uses Latin. A store entry in stores.json may override
// with `nameEn` (or `displayName`).
export const STORE_EN = {
  'كازيون': 'Kazyon', 'كارفور': 'Carrefour', 'لولو': 'Lulu', 'هايبر بنده': 'Panda', 'بنده': 'Panda',
  'العثيم': 'Othaim', 'بيم': 'BIM', 'سعودي ماركت': 'Seoudi', 'سعودي': 'Seoudi', 'أولاد رجب': 'Awlad Ragab',
  'الفرجاني': 'El Fergany',
  'هايبر وان': 'HyperOne', 'خير زمان': 'Kheir Zaman', 'المهدي': 'El Mahdy', 'فتح الله': 'Fathalla', 'متجر ماركت': 'Metro',
  // the names the offers actually carry (the map above had «متجر ماركت» where the data says «مترو ماركت»)
  'مترو ماركت': 'Metro', 'فتح الله ماركت': 'Fathalla', 'سبينس': 'Spinneys', 'زهران ماركت': 'Zahran',
  'الراية ماركت': 'Al Rayah',
};

let storeOverrides = new Map();
export function setStoreOverrides(storesMap) {
  storeOverrides = new Map();
  for (const [k, v] of storesMap || []) if (v && v.nameEn) storeOverrides.set(k, v.nameEn);
}
export function storeName(ar) {
  return storeOverrides.get(ar) || STORE_EN[ar] || ar;
}
// Latin stays a small second line only where the Latin brand is what people recognise.
export const STORE_LATIN_HELP = new Set(['كارفور', 'بيم']);
export function storeLatinHelp(ar) {
  return STORE_LATIN_HELP.has(ar) ? (storeOverrides.get(ar) || STORE_EN[ar] || null) : null;
}

// [Latin display, [aliases...]] (aliases in Arabic and Latin; normalized when indexed)
const BRAND_LIST = [
  ['Almarai', ['المراعي', 'almarai']], ['Halwani', ['حلواني', 'halwani', 'حلوانى']], ['Lipton', ['ليبتون', 'lipton']],
  ['Persil', ['برسيل', 'persil']], ['Pampers', ['بامبرز', 'pampers']], ['Molfix', ['مولفيكس', 'molfix']],
  ['Molped', ['مولبد', 'مولبيد', 'molped']], ['Tide', ['تايد', 'tide']], ['Ariel', ['اريال', 'أريال', 'ariel']],
  ['Gillette', ['جيليت', 'gillette']], ['Always', ['الويز', 'always', 'اولويز', 'أولويز']], ['Lux', ['لوكس', 'lux']],
  ['Nivea', ['نيفيا', 'nivea']], ['Dettol', ['ديتول', 'dettol']], ['Coca-Cola', ['كوكاكولا', 'كوكا كولا', 'coca-cola', 'cocacola', 'coca cola']],
  ['Sprite', ['سبرايت', 'sprite']], ['Fanta', ['فانتا', 'fanta']], ['Pepsi', ['بيبسي', 'pepsi']], ['Nescafe', ['نسكافيه', 'نسكافية', 'nescafe']],
  ['Juhayna', ['جهينة', 'juhayna']], ['Danone', ['دانون', 'danone']], ['Domty', ['دومتي', 'domty']], ['Heinz', ['هاينز', 'heinz']],
  ['Cadbury', ['كادبوري', 'cadbury']], ["McVitie's", ['مكفيتيز', 'mcvities', "mcvitie's"]], ['Starbucks', ['ستاربكس', 'starbucks']],
  ['Pantene', ['بانتين', 'pantene']], ['Dove', ['دوف', 'dove']], ['Kleenex', ['كلينيكس', 'kleenex']], ['Colgate', ['كولجيت', 'colgate']],
  ['Closeup', ['كلوزاب', 'كلوس اب', 'closeup']], ['Signal', ['سيجنال', 'signal']], ['Head & Shoulders', ['هيد اند شولدرز', 'هيد آند شولدرز', 'head & shoulders', 'head and shoulders']],
  ['Sunsilk', ['صانسيلك', 'سانسيلك', 'sunsilk']], ['Clear', ['كلير', 'clear']], ['Palmolive', ['بالموليف', 'palmolive']], ['Fairy', ['فيري', 'fairy']],
  ['Omo', ['اومو', 'أومو', 'omo']], ['Clorox', ['كلوركس', 'clorox']], ['Huggies', ['هجيز', 'huggies']], ['Chipsy', ['شيبسي', 'chipsy']],
  ['Lays', ['ليز', 'lays']], ['Indomie', ['اندومي', 'إندومي', 'indomie']], ['Nutella', ['نوتيلا', 'nutella']], ['Nestle', ['نستله', 'نستلة', 'nestle']],
  ['Oreo', ['اوريو', 'أوريو', 'oreo']], ['Americana', ['امريكانا', 'أمريكانا', 'americana']], ['Edita', ['ايديتا', 'إيديتا', 'edita']],
  ['Chicketita', ['شيكيتيتا', 'chicketita']], ['Papia', ['بابيا', 'papia']], ['Familia', ['فاميليا', 'familia']], ['Fine', ['فاين', 'fine']],
  ['Rich', ['ريتش', 'rich']], ['Dina', ['دينا', 'dina']], ['Lino', ['لينو', 'lino']], ['Metco', ['ميتكو', 'metco']], ['Roots', ['رووتس', 'roots']],
  ['Dime', ['دايم', 'dime']], ['Arbella', ['اربيلا', 'أربيلا', 'arbella']], ['Viba', ['فيبا', 'viba']], ['Toledo', ['توليدو', 'toledo']],
  ['Hunza', ['hunza', 'هونزا']], ['Sunny', ['صنى', 'sunny']], ['Vim', ['فيم', 'vim']], ['Johnson\'s', ['جونسون', 'johnson', 'johnsons']],
  ['Garnier', ['جارنييه', 'جارنيير', 'garnier']], ['Rexona', ['ريكسونا', 'rexona']], ['Axe', ['اكس', 'axe']], ['Vaseline', ['فازلين', 'vaseline']],
  ['Pril', ['بريل', 'pril']], ['Comfort', ['كمفورت', 'comfort']], ['Downy', ['داوني', 'downy']], ['Dalal', ['دلع', 'dalaa']], ['Cottex', ['كوتيكس', 'cottex']],
  ['Pringles', ['برينجلز', 'pringles']], ['Snickers', ['سنيكرز', 'snickers']], ['Mars', ['مارس', 'mars']], ['Galaxy', ['جالاكسي', 'galaxy']],
  ['Lipton Yellow Label', ['ليبتون يلو لابل']],
];
// "Lipton Yellow Label" is just a Lipton variant; drop to avoid a second brand id.
BRAND_LIST.pop();

// Brands the flyers print but the list did not carry (17 Dec 2026). Only names we can read off the offers
// themselves: a wrong brand merges two products, a missing one only leaves them apart.
BRAND_LIST.push(
  ['Oxi', ['اوكسي', 'أوكسي', 'oxi']], ['Al Doha', ['الضحى', 'الضحي', 'al doha']], ['Atyab', ['اطياب', 'أطياب', 'atyab']],
  ['Rehana', ['ريحانه', 'ريحانة', 'rehana']], ['Frida', ['فريدا', 'frida']], ['Al Bawadi', ['البوادي', 'al bawadi']],
  ['Nawara', ['نواره', 'نوارة', 'nawara']], ['Helwa', ['حلوه', 'حلوة', 'helwa']],
  ['Cooky', ['كوكي', 'cooky']], ['Toast', ['تاست', 'toast']], ['Ash\'i', ['اشهي', 'أشهي', 'أشهى', "ash'i"]],
);

const brandIndex = new Map(); // normalized alias -> brand index
BRAND_LIST.forEach(([, aliases], i) => { for (const a of aliases) brandIndex.set(normalizeAr(a), i); });
const aliasesByBrand = BRAND_LIST.map(([name, aliases]) => [...new Set([name, ...aliases].map(normalizeAr))]);

/** Detect the brand of a normalized product name. Returns {id, name} or null. */
export function detectBrand(nameNorm) {
  const words = nameNorm.split(' ');
  // try 1-3 word windows from the first 4 words (brand usually leads)
  for (let n = 3; n >= 1; n--) {
    for (let i = 0; i + n <= Math.min(words.length, 4); i++) {
      const id = brandIndex.get(words.slice(i, i + n).join(' '));
      if (id !== undefined) return { id, name: BRAND_LIST[id][0] };
    }
  }
  return null;
}

// Generic words: Arabic <-> English, so "tea" finds شاي.
const WORDS = [
  ['tea', 'شاي'], ['milk', 'لبن', 'حليب'], ['oil', 'زيت'], ['sugar', 'سكر'], ['rice', 'ارز'], ['pasta', 'مكرونه', 'معكرونه'],
  ['cheese', 'جبنه', 'جبن'], ['juice', 'عصير'], ['chicken', 'فراخ', 'دجاج'], ['meat', 'لحم', 'لحوم'], ['soap', 'صابون'], ['shampoo', 'شامبو'],
  ['toothpaste', 'معجون'], ['diapers', 'حفاضات', 'حفاض'], ['detergent', 'منظف', 'مسحوق', 'غسيل'], ['water', 'مياه', 'ماء'], ['coffee', 'قهوه', 'نسكافيه'],
  ['chocolate', 'شوكولاته', 'شوكولاتة'], ['biscuit', 'بسكويت'], ['cola', 'كولا', 'كوكاكولا'], ['butter', 'زبده'], ['eggs', 'بيض'], ['flour', 'دقيق'],
  ['tissue', 'مناديل', 'منديل'], ['cream', 'كريم'], ['deodorant', 'ديودورانت', 'مزيل'], ['yogurt', 'زبادي'], ['honey', 'عسل'], ['salt', 'ملح'],
  ['lotion', 'لوشن'], ['perfume', 'عطر'], ['razor', 'شفرات', 'ماكينه'], ['fish', 'سمك'], ['shrimp', 'جمبري'], ['bread', 'خبز', 'عيش'],
].map((g) => g.map(normalizeAr));
const wordGroup = new Map();
WORDS.forEach((g, i) => g.forEach((w) => wordGroup.set(w, i)));

/** Expand one normalized query term into acceptable alternatives (the term itself first). */
export function expandTerm(term) {
  const alts = new Set([term]);
  const bid = brandIndex.get(term);
  if (bid !== undefined) aliasesByBrand[bid].forEach((a) => alts.add(a));
  else {
    // prefix of a latin alias (e.g. "lipt")
    if (/^[a-z]/.test(term) && term.length >= 3) {
      for (const [alias, id] of brandIndex) if (alias.startsWith(term) && /^[a-z]/.test(alias)) aliasesByBrand[id].forEach((a) => alts.add(a));
    }
  }
  const wg = wordGroup.get(term);
  if (wg !== undefined) WORDS[wg].forEach((w) => alts.add(w));
  return [...alts];
}

export function brandNames() { return BRAND_LIST.map((b) => b[0]); }
