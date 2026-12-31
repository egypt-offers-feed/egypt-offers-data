"""حلال ماركت: «عرض اليوم الواحد — بقالة وجزارة» — ٤ صفحات، ٣ عروض.

المصدر: https://www.wowdeals.me/eg/halal-market/catalogs/one-day-grocery-butcher-offers
الغلاف مطبوع: «العرض ساري حتى يوم الخميس 12/31» وصفحة الكتالوج: من الأربع ٣٠ ديسمبر
٦ م حتى الخميس ٣١ ديسمبر ٢٠٢٦ ٦ م → ٣٠ ديسمبر ٢٠٢٦ – ٣١ ديسمبر ٢٠٢٦.
ص١ غلاف، ص٢–ص٤ كل صفحة عرض واحد بكارت واحد (السعر + السعر القديم مشطوب).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'halal-market/one-day-grocery-butcher-offers'
DIR = 'magazines/' + KEY
PAGES = 4
START, END = '2026-12-30', '2026-12-31'
DATE_TEXT = 'عرض اليوم الواحد — من الأربع ٣٠ ديسمبر حتى الخميس ٣١ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/halal-market/catalogs/one-day-grocery-butcher-offers'
TITLE = 'عرض اليوم الواحد — بقالة وجزارة'

BOX = {
    2: [(4, 33, 93, 55)],
    3: [(4, 33, 93, 55)],
    4: [(4, 33, 93, 55)],
}

# (page, n, name, price, oldPrice, size, sizeValue, sizeUnit, unitBasis, unitType, category)
R = [
    (2, 1, 'جبنة ايدام موبي', 107.5, 115.0, '٥٠٠ جم', 500.0, 'g', 'كجم', 'وزن', 'ألبان وأجبان'),
    (3, 1, 'سجق شرقي بالوزن', 134.99, 148.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 'لحوم ودواجن وأسماك'),
    (4, 1, 'كفتة نصف مشوية', 214.99, 230.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 'لحوم ودواجن وأسماك'),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def size_key(size):
    t = size.replace('٫', '.').replace('٠', '0').replace('١', '1').replace('٢', '2').replace('٣', '3')
    t = t.replace('٤', '4').replace('٥', '5').replace('٦', '6').replace('٧', '7').replace('٨', '8').replace('٩', '9')
    return pkey(t)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    for k, v in idx.items():
        if (v or {}).get('store') == 'حلال ماركت':
            return v['store']
    return 'حلال ماركت'


def build():
    store, out, seen = store_name(), [], {}
    for p, n, name, pr, op, size, sv, su, ub, ut, cat in R:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        unit = round(pr / (sv / 1000.0), 2) if (sv and su == 'g') else None
        out.append({
            'id': 'halal-odd-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut,
            'unitPrice': unit,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX[p][n - 1]), 'srcWeb': SRC_WEB,
            'qtyText': size, 'qtyBasis': None, 'pricePerPiece': None,
            'productKey': pkey(name) + '|' + size_key(size),
            'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': '',
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': PAGES,
                'srcWeb': SRC_WEB, 'start': START, 'store': store_name(), 'title': TITLE}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True)); f.write('\n')
    print('index key added, entries:', len(idx))


if __name__ == '__main__':
    rows = build()
    if (sys.argv[1] if len(sys.argv) > 1 else '') == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        apply_index()
    else:
        for r in rows:
            print('%-16s p%s %-28s %8s %8s size=%-8s up=%s cat=%s' % (
                r['id'], r['pageNo'], r['name'], r['price'], r['oldPrice'], r['size'], r['unitPrice'], r['category']))
        print('total', len(rows))
