"""بيم: «كل احتياجات البيت تحت البيت» — ٣ صفحات، ٣٧ صف.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekly-home-appliances-winter-fashion-offers
الغلاف مطبوع: «الخميس ٣١ ديسمبر» + فوتر «DEC. 2026» → ٣١ ديسمبر ٢٠٢٦ – ٦ يناير ٢٠٢٧ (نهاية الكتالوج من المتجر).
ص١ أجهزة (٦ صفوف) — الطقم (غاز + فرن + بوتاجاز سطح + شفاط) صف واحد بسعر ١٤٩٩٩ لأنه السعر الوحيد المطبوع،
   والشفاط والفرن لوحدهم مفيش لهم سعر مطبوع. مقاسات الأجهزة مطبوعة (٧ لتر، ١٫٥ لتر، ٦٠ سم) بس من غير سعر وحدة.
ص٢ ملابس (١٦ صف) — المقاسات كما هي مطبوعة بالحروف (M - L …) أو بالأرقام (٢-١٢ …).
ص٣ شنط وأحذية وشرابات وجوانتيات وكاسات (١٥ صف).
تنبيهات طباعة: «وتريروف» في كارت الجوانتي مش مقروء → اتشال من الاسم. «قواحه H2O» مطبوعة كده بالحرف.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekly-home-appliances-winter-fashion-offers'
DIR = 'magazines/' + KEY
PAGES = 3
START, END = '2026-12-31', '2027-01-06'
DATE_TEXT = 'من الخميس ٣١ ديسمبر حتى ٦ يناير'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekly-home-appliances-winter-fashion-offers'
TITLE = 'كل احتياجات البيت تحت البيت'

BOX = {
    1: [(1, 8, 34, 32), (36, 8, 27, 32), (64, 8, 35, 32),
        (3, 40, 94, 33),
        (2, 73, 49, 18), (52, 73, 47, 18)],
    2: [(0, 7, 24, 24), (25, 7, 24, 24), (50, 7, 24, 24), (75, 7, 24, 24),
        (0, 31, 25, 25), (25, 31, 25, 25), (50, 31, 25, 25), (75, 31, 24, 25),
        (0, 57, 24, 18), (25, 57, 24, 18), (50, 57, 24, 18), (75, 57, 24, 18),
        (0, 76, 25, 17), (25, 76, 25, 17), (50, 76, 25, 17), (75, 76, 24, 17)],
    3: [(0, 9, 47, 20), (46, 9, 37, 19), (82, 16, 18, 18),
        (0, 37, 20, 24), (20, 37, 20, 24), (40, 37, 20, 24), (60, 37, 20, 24), (80, 37, 20, 24),
        (0, 58, 25, 18), (25, 58, 25, 18), (50, 58, 25, 18), (75, 58, 24, 18),
        (0, 78, 33, 16), (33, 78, 33, 16), (66, 78, 34, 16)],
}

A = 'منزل وأجهزة'
C = 'ملابس'
H = 'مستلزمات منزلية'

R = [
    # ص١ — أجهزة
    (1, 1, 'هيغير خلاط يدوي ومحضر طعام ٨٠٠ واط', 2499.0, None, None, None, '', None, None, None, None, A),
    (1, 2, 'هيغير خلاط يدوي ٨٠٠ واط', 1099.0, None, None, None, '', None, None, None, None, A),
    (1, 3, 'هيغير خلاط يدوي + كبة + مضرب خفق ٨٠٠ واط', 1799.0, None, None, None, '', None, None, None, None, A),
    (1, 4, 'كوميتال طقم غاز بيت ان زجاجي + فرن + بوتاجاز سطح + شفاط', 14999.0, None, None, None, '٦٠ سم', None, None, None, None, A),
    (1, 5, 'سبيدا قلاية هوائية ديجيتال ٧ لتر', 2699.0, None, None, None, '٧ لتر', None, None, None, None, A),
    (1, 6, 'ميديا تك كبة لحم ١٫٥ لتر', 999.0, None, None, None, '١٫٥ لتر', None, None, None, None, A),
    # ص٢ — ملابس
    (2, 1, 'قميص شتوي حريمي', 249.0, None, None, None, 'M - L', None, None, None, None, C),
    (2, 2, 'قميص شتوي رجالي', 259.0, None, None, None, 'M - L - XL', None, None, None, None, C),
    (2, 3, 'قميص شتوي رجالي', 259.0, None, None, None, 'M - L - XL', None, None, None, None, C),
    (2, 4, 'قميص شتوي رجالي', 259.0, None, None, None, '3XL - 2XL', None, None, None, None, C),
    (2, 5, 'شال حريمي موهير صوف ثقيلة', 99.95, None, None, None, '', None, None, None, None, C),
    (2, 6, 'كوفية رجالي صوف ناعم ثقيل', 59.95, None, None, None, '', None, None, None, None, C),
    (2, 7, 'كوفية رجالي', 29.95, None, None, None, '', None, None, None, None, C),
    (2, 8, 'قميص شتوي كرو الوان', 299.0, None, None, None, '', None, None, None, None, C),
    (2, 9, 'طاقية رجالي', 79.95, None, None, None, '', None, None, None, None, C),
    (2, 10, 'سويت شيرت اطفال مقاس ٢-١٢', 199.0, None, None, None, '٢-١٢', None, None, None, None, C),
    (2, 11, 'سويت شيرت اطفال مقاس ١٤-١٦-١٨', 199.0, None, None, None, '١٤-١٦-١٨', None, None, None, None, C),
    (2, 12, 'سويت شيرت اطفال مقاس ٦-٨-١٠-١٢', 219.0, None, None, None, '٦-٨-١٠-١٢', None, None, None, None, C),
    (2, 13, 'ايس كاب اطفال 3D', 69.95, None, None, None, '', None, None, None, None, C),
    (2, 14, 'ايس كاب رجالي مبطن فرو', 59.95, None, None, None, '', None, None, None, None, C),
    (2, 15, 'ايس كاب حريمي ثقيل', 89.95, None, None, None, '', None, None, None, None, C),
    (2, 16, 'دفاية اذن', 7.95, None, None, None, '', None, None, None, None, C),
    # ص٣ — شنط وأحذية وكاسات
    (3, 1, 'غربليا شنطة حريمي', 349.95, None, None, None, '', None, None, None, None, C),
    (3, 2, 'غربليا شنطة حريمي', 299.95, None, None, None, '', None, None, None, None, C),
    (3, 3, 'قواحه H2O', 119.95, None, None, None, '', None, None, None, None, A),
    (3, 4, 'شيبش حريمي ميجا', 189.95, None, None, None, '', None, None, None, None, C),
    (3, 5, 'لخلوك حريمي مبطن فرو', 99.95, None, None, None, '', None, None, None, None, C),
    (3, 6, 'بوت حريمي مبطن فرو', 159.95, None, None, None, '', None, None, None, None, C),
    (3, 7, 'شراب اطفال شتوي مبطن فرو', 49.95, None, None, None, '', None, None, None, None, C),
    (3, 8, 'شراب فرو مبطن حريمي', 49.95, None, None, None, '', None, None, None, None, C),
    (3, 9, 'جوانتي جلد مبطن ثقيل', 89.95, None, None, None, '', None, None, None, None, C),
    (3, 10, 'جوانتي مبطن ثقيل', 89.95, None, None, None, '', None, None, None, None, C),
    (3, 11, 'جوانتي بناتي و أولادي و أطفالي', 54.95, None, None, None, '', None, None, None, None, C),
    (3, 12, 'جوانتي حريمي شتوي', 49.95, None, None, None, '', None, None, None, None, C),
    (3, 13, 'جالاس ان الف طقم بولات ٣ قطع', 49.95, None, None, None, '', None, None, None, None, H),
    (3, 14, 'جالاس ان الف بولة زجاج مربعة', 26.95, None, None, None, '', None, None, None, None, H),
    (3, 15, 'جالاس ان الف طقم كاس كريستال ٣ قطع', 69.95, None, None, None, '', None, None, None, None, H),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    for k, v in idx.items():
        if k.startswith('bim-egypt/'):
            return v['store']
    return 'بيم'


def build():
    store, out, seen = store_name(), [], {}
    for p, n, name, pr, op, pd, ps, size, sv, su, ub, ut, cat in R:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        assert n <= len(BOX[p]), ('no box', p, n)
        out.append({
            'id': 'bim-whw' + '-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': ((round(pr / (sv / 1000.0), 2) if su == 'ml' else round(pr / sv, 2)) if sv else None),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX[p][n - 1]), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': pd, 'printedSavings': ps,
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
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode == '--apply':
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
            print('%-14s p%s %-56s %9s %-12s %s' % (r['id'], r['pageNo'], r['name'][:54], r['price'], r['size'], r['category']))
        print('total', len(rows))
