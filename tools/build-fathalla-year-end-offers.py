#!/usr/bin/env python3
"""فتح الله ماركت — Year-End Offers (9 pages, 9 Dec 2026 -> 7 Jan 2027).

Rows are read page by page from the printed flyer. A card whose size is not
clearly readable ships with an empty size and no unit price (never inferred).
A card that prints more than one alternative becomes one row per alternative.
"""
import json, re, sys

DIR = 'magazines/fathalla-market/year-end-offers-9-december'
SRC = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/year-end-offers-9-december'
START, END = '2026-12-09', '2027-01-07'
DATE_TEXT = 'سارية حتى ٧ يناير ٢٠٢٧'
STORE = 'فتح الله ماركت'

# page -> (columns [(x, w)], rows [(y, h)], cards [(name, size, price, oldPrice, category)])
PAGES = {
    3: (
        [(0.02, 0.48), (0.51, 0.47)],
        [(0.115, 0.275), (0.395, 0.26), (0.66, 0.27)],
        [
            ('شجرة تركيب عمود', '', 3570.0, 4500.0, 'مستلزمات المنزل'),
            ('شجرة ١٥٠ سم ابيض & اخضر', '١٥٠ سم', 708.0, 958.0, 'مستلزمات المنزل'),
            ('شجرة كبيرة اخضر، ابيض', '', 216.0, 293.0, 'مستلزمات المنزل'),
            ('شجرة كبيرة', '', 184.0, 250.0, 'مستلزمات المنزل'),
            ('شجرة زينة ٣٠ سم', '٣٠ سم', 124.0, 150.0, 'مستلزمات المنزل'),
            ('شجرة زينة ٦٠ سم', '٦٠ سم', 42.0, 51.0, 'مستلزمات المنزل'),
        ],
    ),
    4: (
        [(0.022, 0.30), (0.33, 0.32), (0.665, 0.31)],
        [(0.11, 0.28), (0.41, 0.27), (0.69, 0.235)],
        [
            ('شجرة موسيقى بابيليز', '', 608.0, 730.0, 'مستلزمات المنزل'),
            ('متحرك شجرة وطرطور', '', 192.0, 260.0, 'مستلزمات المنزل'),
            ('مفرش شجرة اشكال', '', 119.0, 268.0, 'مستلزمات المنزل'),
            ('كيس اجراس زينة للشجرة', '', 50.0, 71.5, 'مستلزمات المنزل'),
            ('غزال هليم ذهبي', '', 43.0, 60.0, 'مستلزمات المنزل'),
            ('١٢ جرس', '١٢ قطعة', 41.0, 59.0, 'مستلزمات المنزل'),
            ('نجمة شجرة توب فوم ذهبي كبيرة', '', 39.0, 58.0, 'مستلزمات المنزل'),
            ('جرس زينة', '', 38.0, 54.0, 'مستلزمات المنزل'),
            ('كورة هدية معدن شجرة', '', 36.0, 52.0, 'مستلزمات المنزل'),
        ],
    ),
    5: (
        [(0.022, 0.30), (0.33, 0.32), (0.665, 0.31)],
        [(0.11, 0.28), (0.41, 0.27), (0.69, 0.235)],
        [
            ('علبة ٦ كورة كبيرة', '٦ قطع', 153.0, 220.0, 'مستلزمات المنزل'),
            ('فيونكه برونز', '', 104.0, 150.0, 'مستلزمات المنزل'),
            ('علبة ٦ كورة وسط', '٦ قطع', 101.0, 146.0, 'مستلزمات المنزل'),
            ('كيس ٦ كورة فوم', '٦ قطع', 51.0, 73.5, 'مستلزمات المنزل'),
            ('نجوم زينه اشكال واحجام', '', 50.0, 71.5, 'مستلزمات المنزل'),
            ('علاقه اشكال نور', '', 48.0, 68.0, 'مستلزمات المنزل'),
            ('عصايا احجام و اشكال', '', 47.0, 64.0, 'مستلزمات المنزل'),
            ('١٢ هدايا', '١٢ قطعة', 39.0, 56.0, 'مستلزمات المنزل'),
            ('كيس زينه تعليق', '', 27.0, 39.0, 'مستلزمات المنزل'),
        ],
    ),
    6: (
        [(0.022, 0.30), (0.33, 0.32), (0.665, 0.31)],
        [(0.11, 0.28), (0.41, 0.27), (0.69, 0.235)],
        [
            ('طرطور راقص اشكال أغاني وتسجيل', '', 504.0, 910.0, 'مستلزمات المنزل'),
            ('طرطور كرو لوكس', '', 91.0, 124.0, 'مستلزمات المنزل'),
            ('طرطور شنبو', '', 87.0, 117.0, 'مستلزمات المنزل'),
            ('بابا نويل 4x1', '٤ قطع', 50.0, 72.0, 'مستلزمات المنزل'),
            ('ميري ٣ قطعه كبيره', '٣ قطع', 48.0, 68.5, 'مستلزمات المنزل'),
            ('مدليا تغير وشش بابا نويل', '', 44.0, 62.5, 'مستلزمات المنزل'),
            ('نظارات احجام واشكال', '', 44.0, 59.0, 'مستلزمات المنزل'),
            ('طربوش بنور', '', 44.0, 59.0, 'مستلزمات المنزل'),
            ('بابا نويل ٦ مشكل', '٦ قطع', 36.0, 52.0, 'مستلزمات المنزل'),
        ],
    ),
}

def pkey(name, size):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×&]', '', name) + '|' + re.sub(r'\s+', '', size or '')

def build():
    out = []
    for page, (cols, rows, cards) in sorted(PAGES.items()):
        for i, (name, size, price, old, cat) in enumerate(cards, 1):
            r, c = divmod(i - 1, len(cols))
            y, h = rows[r]
            x, w = cols[c]
            out.append({
                'id': 'fathalla-yeo-p%02d-%02d' % (page, i),
                'store': STORE,
                'name': name,
                'price': price,
                'oldPrice': old,
                'startDate': START,
                'endDate': END,
                'dateText': DATE_TEXT,
                'endType': 'date',
                'category': cat,
                'image': '',
                'size': size,
                'alsoAt': [],
                'unitPrice': None,
                'unitBasis': None,
                'sizeValue': None,
                'sizeUnit': None,
                'srcPage': '%s/p%02d' % (DIR, page),
                'srcBox': [round(x*100,1), round(y*100,1), round(w*100,1), round(h*100,1)],
                'pageNo': page,
                'srcWeb': SRC,
                'flyerFile': '%s/p%02d.jpg' % (DIR, page),
                'printedDiscount': None,
                'printedSavings': None,
                'productKey': pkey(name, size),
            })
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        path = 'offers.json'
        d = json.load(open(path, encoding='utf-8'))
        have = {r['id'] for r in d}
        add = [r for r in rows if r['id'] not in have]
        d.extend(add)
        json.dump(d, open(path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
        print('added %d, total %d' % (len(add), len(d)))
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
