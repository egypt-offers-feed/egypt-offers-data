#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «Price Surprise / مفاجآت أسعار» — ٢٩ ديسمبر ٢٠٢٦ → ٤ يناير ٢٠٢٧، ٢٨ صفحة.

المصدر: https://www.wowdeals.me/eg/kazyon/catalogs/price-surprise
الصفحة: «من الثلاثاء ٢٩ ديسمبر ٢٠٢٦ إلى الإثنين ٤ يناير ٢٠٢٧ أو حتى نفاد الكمية» + «الكمية محدودة».

الشارات على الكارت نوعين:
 • شارة حمراء «-X%» → printedDiscount = X
 • بابل «وفرت X,XX جنيه» → printedSavings = X.XX (والرقم الكبير في نفس البابل هو المبلغ بالجنيه، مش نسبة)
الكروت اللي عليها «أوفر سعر» مفيهاش سعر قديم ولا شارة.
«الحد الأقصى N قطع لكل عميل» بتتكتب في availabilityNote مع «حتى نفاد الكمية».

الشغل بيتم صفحة صفحة: كل صفحة بتتقرا بالشبكة (٥٪) وبوكس كل كارت بيتحدد من الشبكة،
والصفوف بتتضاف في الكوميت على دفعات.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
SLUG = 'kazyon/price-surprise'
DIR = 'magazines/' + SLUG
START, END = '2026-12-29', '2027-01-04'
DATE_TEXT = 'من ٢٩ ديسمبر ٢٠٢٦ إلى ٤ يناير ٢٠٢٧'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/price-surprise'

DAIRY = 'ألبان وأجبان'; FROZ = 'مجمدات'; OIL = 'زيوت وسمن'; RICE = 'مكرونة وأرز ودقيق'
GROC = 'بقالة'; CANS = 'معلبات وعطارة'; DRINK = 'مشروبات'; SWEET = 'سكر وحلويات'

# (page, n, name, size, price, oldPrice, printedDiscount, printedSavings, category, box, avail)
CARDS = [
    # ── ص١ ──
    (1, 1, 'هاينز صلصة طماطم ٣٦٠ جم', '٣٦٠ جم', 33.95, 41.50, 18, 7.55, CANS, [2, 15, 33, 16], ''),
    (1, 2, 'هاينز تونة قطعة واحدة زيت عباد الشمس ١٨٠ جم', '١٨٠ جم', 79.95, 87.95, None, 8.00, CANS, [2, 33, 33, 15], ''),
    (1, 3, 'حواء مكرونة أنواع مختلفة ٤٠٠ جم', '٤٠٠ جم', 15.95, None, None, None, RICE, [2, 49, 33, 13], ''),
    (1, 4, 'كريستال سمن نباتي ١ ك', '١ ك', 189.95, 201.75, None, 11.80, OIL, [2, 63, 33, 16], ''),
    (1, 5, 'كريستال زيت ذرة ٢٫٨ لتر', '٢٫٨ لتر', 314.95, 330.00, None, 15.05, OIL, [2, 80, 33, 14], ''),
    (1, 6, 'دساني مياه معدنية ٦٠٠ مل أو ١٫٥ لتر ١٢ ق', '١٢ ق', 104.95, 120.00, 13, 15.05, DRINK, [35, 14, 28, 18], ''),
    (1, 7, 'كريستال زيت عباد الشمس ٥ لتر', '٥ لتر', 564.95, 596.50, None, 31.55, OIL, [35, 47, 28, 24], ''),
    (1, 8, 'حلوه زيت خليط ٢٫٨ لتر', '٢٫٨ لتر', 204.95, 216.00, None, 11.05, OIL, [35, 75, 28, 17], ''),
    (1, 9, 'خالتي بهية سكر ١ ك', '١ ك', 27.95, None, None, None, GROC, [65, 15, 32, 15], ''),
    (1, 10, 'الأطيب دقيق ١ ك', '١ ك', 24.95, None, None, None, RICE, [65, 32, 32, 16], ''),
    (1, 11, 'الأطيب مكرونة أنواع مختلفة ١ ك', '١ ك', 31.50, None, None, None, RICE, [65, 48, 32, 16], ''),
    (1, 12, 'غلاوة أرز مصري ١ ك', '١ ك', 25.95, None, None, None, RICE, [65, 64, 32, 15], ''),
    (1, 13, 'الأطيب أرز مصري فاخر ٥ ك', '٥ ك', 154.95, None, None, None, RICE, [65, 79, 32, 17], ''),
    # ── ص٢ ──
    (2, 1, 'يوبوليس جبنة فيتا أو اسطنبولي ٥٠٠ جم', '٥٠٠ جم', 94.95, 139.95, 32, 45.00, DAIRY, [2, 29, 33, 20], ''),
    (2, 2, 'ويلتين ستربس أصلي عادي ١ ك', '١ ك', 294.95, 349.95, 16, 55.00, FROZ, [2, 51, 33, 19], ''),
    (2, 3, 'شهد بانيه دجاج عادي ١ ك', '١ ك', 199.95, 279.95, 29, 80.00, FROZ, [2, 74, 33, 20], ''),
    (2, 4, 'صني زبدة خليط ١ ك', '١ ك', 124.95, 133.00, None, 8.05, OIL, [35, 2, 29, 18], ''),
    (2, 5, 'لابنتا جبنة مثلثات EA ق', 'EA ق', 254.95, 284.95, 11, 30.00, DAIRY, [35, 20, 29, 21], 'الحد الأقصى قطعتين لكل عميل'),
    (2, 6, 'شتورا جبنة موزاريلا مبشور ١ ك', '١ ك', 174.95, 189.95, None, 15.00, DAIRY, [35, 42, 29, 16], ''),
    (2, 7, 'كوكي كفتة بقري ٩٠٠ جم', '٩٠٠ جم', 199.95, 227.95, 12, 28.00, FROZ, [35, 59, 29, 18], ''),
    (2, 8, 'حلواني بيف برجر ١ ك', '١ ك', 284.95, 309.95, None, 25.00, FROZ, [35, 78, 29, 17], ''),
    (2, 9, 'جهينة حليب كامل أو خالي الدسم ١ لتر', '١ لتر', 49.95, None, None, None, DAIRY, [65, 3, 32, 16], 'الحد الأقصى ٤ قطع لكل عميل'),
    (2, 10, 'جنتي جبنة أنواع مختلفة ٥٠٠ جم', '٥٠٠ جم', 40.00, 46.50, 14, 6.50, DAIRY, [65, 24, 32, 17], ''),
    (2, 11, 'تايجر اكسلانس فلفل حلو أو ليمون وتوابل ٧٠ جم', '٧٠ جم', 12.45, 14.75, 16, 2.30, GROC, [65, 42, 32, 16], ''),
    (2, 12, 'هاتلو تورتيلا أنواع مختلفة', None, 12.75, 14.95, 15, 2.20, GROC, [65, 60, 32, 16], ''),
    (2, 13, 'باتر بيتس ساندوتش', None, 99.95, 125.00, 20, 25.00, SWEET, [65, 77, 32, 16], ''),
]

NONFOOD = ('العناية الشخصية', 'منظفات', 'مناديل وورقيات')


def parse_size(size):
    """يرجّع (sizeValue, sizeUnit) لو المقاس وزن/حجم واحد واضح، وإلا (None, None)."""
    if not size:
        return None, None
    ar = str.maketrans('٠١٢٣٤٥٦٧٨٩٫', '0123456789.')
    s = size.translate(ar)
    m = re.fullmatch(r'([0-9.]+)\s*(جم|جرام|ك|كجم|كيلو|مل|لتر|ل)', s)
    if not m:
        return None, None
    v = float(m.group(1))
    u = m.group(2)
    if u in ('جم', 'جرام'):
        return v, 'g'
    if u in ('ك', 'كجم', 'كيلو'):
        return v, 'kg'
    if u == 'مل':
        return v, 'ml'
    if u == 'لتر':
        return v, 'l'
    return None, None


def unit_bits(su, sv, price, cat=None):
    if not su or not sv:
        return None, None, None
    if cat in NONFOOD and su in ('g', 'ml') and sv <= 50:
        return None, None, None
    if su == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if su == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if su == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if su == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for p, n, name, size, pr, op, pd, ps, cat, box, avail in CARDS:
        sv, su = parse_size(size)
        basis, utype, uprice = unit_bits(su, sv, pr, cat)
        note = AVAIL + (' — ' + avail if avail else '')
        out.append({
            'id': 'kazyon-ps-p%02d-%02d' % (p, n),
            'store': STORE,
            'name': name,
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': sv,
            'sizeUnit': su,
            'unitBasis': basis,
            'unitType': utype,
            'unitPrice': uprice,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': pr,
            'productKey': pkey(name),
            'availabilityNote': note,
            'branchNote': '',
            'packCount': None,
            'printedDiscount': pd,
            'printedSavings': ps,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[SLUG] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': 28,
        'srcWeb': SRC_WEB, 'start': START, 'store': STORE,
        'title': 'مفاجآت أسعار ٢٩ ديسمبر – ٤ يناير',
    }
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))
        f.write('\n')
    print('index key added, entries:', len(idx))


if __name__ == '__main__':
    rows = build()
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        apply_index()
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-18s p%-2s %-50s %8s %8s pd=%-4s ps=%-6s unit=%s' % (
                r['id'], r['pageNo'], r['name'][:48], r['price'], r['oldPrice'],
                r['printedDiscount'], r['printedSavings'], r['unitPrice']))
