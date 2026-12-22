#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كازيون: «sweets-offers» — ٢٢ إلى ٣١ ديسمبر ٢٠٢٦، ٤ صفحات.

المصدر: https://www.wowdeals.me/eg/kazyon/catalogs/sweets-offers
الصفحة نفسها: «Kazyon sweets offers run from Tuesday 22 to Thursday 31 December
2026, while stocks last (limited quantities)» + expiration_time 2026-12-31.

الكروت: ٤ كروت في كل صفحة من ص١–ص٣ (عمودين × كارتين)، وكارتين في ص٤ = ١٤ كارت.
كارت ص١-٣ «كادبوري بسكوت ويفر رول بالكريمة ١٢ ق» ٩٤٫٩٥ / ١٢٠٫٠٠ هو نفسه الصف
الساري kazyon-wps-p21-01 (weekly-price-surprise، لحد ٢٨ ديسمبر) → مش صف جديد،
بس التواريخ بتمدّد لحد ٣١ ديسمبر (قاعدة التداخل: نهاية أطول = حدّث التواريخ).

الشارات المطبوعة: نسبة خصم + «وفرت N» (جنيه). كروت «أوفر سعر» مفيهاش سعر قديم.
العبوات «٤ + ١» مطبوعة على الكارت نفسه → بتتكتب في size كـ «(٤ + ١)» ومفيش
sizeValue (إجمالي العلبة مش مطبوع)، و«سعر وحدة غلط أسوأ من فاضي».
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كازيون'
SLUG = 'kazyon/sweets-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-22', '2026-12-31'
DATE_TEXT = 'من ٢٢ إلى ٣١ ديسمبر ٢٠٢٦'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/sweets-offers'
CAT = 'سكر وحلويات'

# وحدة المقاس: size -> (sizeValue, sizeUnit, unitBasis, unitType)
UNIT = {
    '٥٠ جم': (50.0, 'g', 'كجم', 'وزن'),
    '٢٠ جم': (20.0, 'g', 'كجم', 'وزن'),
    '٦٥ جم': (65.0, 'g', 'كجم', 'وزن'),
    '٥٠٠ جم': (500.0, 'g', 'كجم', 'وزن'),
    '١٦٫٥ جم': (16.5, 'g', 'كجم', 'وزن'),
    '١ ق': (1.0, 'pcs', 'قطعة', 'عدد'),
}

# صندوق الكارت في الصفحة (٪): عمودين × كارتين
BOX = {
    'LT': (5, 34, 47, 31),
    'RT': (52, 34, 45, 23),
    'LB': (5, 68, 45, 19),
    'RB': (52, 67, 45, 21),
    'BIG': (18, 34, 73, 31),
    'BIG2': (18, 70, 70, 19),
}

# (page, idx, name, size, price, old, printed%, printedSave, box)
CARDS = [
    (1, 1, 'كادبوري شوكولاتة سادة أو بالبندق ٨٥ جم أو بابلبي سادة ٨٧ جم',
     '٨٥ جم أو ٨٧ جم', 79.95, 89.95, 11, 10.00, 'LT'),
    (1, 2, 'كادبوري شوكولاتة سادة أو بالبندق ١٠٠ جم',
     '١٠٠ جم (٤ + ١)', 129.95, 147.95, 12, 18.00, 'RT'),
    (1, 4, 'كادبوري ديري ميلك شوكولاتة سادة أو بالبندق ٥٠ جم',
     '٥٠ جم', 54.95, 64.95, 15, 10.00, 'RB'),
    (2, 1, 'بابلي شوكولاتة ٦٤ جم',
     '٦٤ جم (٤ + ١)', 99.95, 119.95, 17, 20.00, 'LT'),
    (2, 2, 'كيندر جوي شوكولاتة للأولاد والبنات ٢٠ جم',
     '٢٠ جم', 51.95, None, None, None, 'LB'),
    (2, 3, 'جالاكسي شوكولاتة ٣٠ جم',
     '٣٠ جم (٤ + ١ قطعة)', 149.95, 160.00, None, 10.05, 'RT'),
    (2, 4, 'جالاكسي شوكولاتة كريسبي ٤ × ٢٤ جم ٢ ق',
     '٤ × ٢٤ جم ٢ ق', 25.00, 30.00, 17, 5.00, 'RB'),
    (3, 1, 'بيج بريك ٨٥ جم أو بريك ٤ أصابع ٥٠ جم',
     '٨٥ جم أو ٥٠ جم', 17.95, 19.95, 10, 2.00, 'LT'),
    (3, 2, 'كتاكيتو ويفر بالشوكولاتة ١ ق',
     '١ ق', 19.95, None, None, None, 'LB'),
    (3, 3, 'بريك ٢ صابع ١٦٫٥ جم',
     '١٦٫٥ جم', 7.95, 9.75, 18, 1.80, 'RT'),
    (3, 4, 'كورونا شيكولاتة لبن بالبندق بريميم أو لبن الألب',
     '', 44.95, 54.95, 18, 10.00, 'RB'),
    (4, 1, 'بينسون مارشميلو مانجو أو بطيخ أو فراولة أو فانيليا',
     '٥٠٠ جم', 24.95, 29.95, 17, 5.00, 'BIG'),
    (4, 2, 'جيل بنسون أنواع مختلفة',
     '٦٥ جم', 21.95, 25.95, 15, 4.00, 'BIG2'),
]

# قاعدة التداخل (٢٢ ديسمبر): نفس المنتج + نفس السعر + نفس المقاس في نفس المتجر
# = صف واحد، ونهاية أطول = حدّث التواريخ. الصف القديم من فلاير weekly-price-surprise.
EXTEND = {
    'kazyon-wps-p21-01': {'endDate': END, 'dateText': DATE_TEXT},
}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for page, idx, base, size, price, old, pct, save, box in CARDS:
        u = UNIT.get(size)
        row = {
            'id': 'kazyon-sw-p%02d-%02d' % (page, idx),
            'store': STORE,
            'name': base,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CAT,
            'image': '',
            'size': size,
            'sizeValue': u[0] if u else None,
            'sizeUnit': u[1] if u else '',
            'unitBasis': u[2] if u else '',
            'unitType': u[3] if u else '',
            'unitPrice': (None if not u else
                          (round(price * 1000.0 / u[0], 2) if u[1] in ('g', 'ml')
                           else round(price / u[0], 2))),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': list(BOX[box]),
            'srcWeb': SRC_WEB,
            'printedDiscount': pct,
            'printedSavings': save,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': AVAIL,
            'productKey': pkey(base, size),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        for r in data:
            if r['id'] in EXTEND:
                r.update(EXTEND[r['id']])
                print('extended', r['id'], '->', r['endDate'])
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print('%-18s %-46s %8s %8s sv=%-6s up=%-9s %s' %
                  (r['id'], r['name'][:44], r['price'], r['oldPrice'],
                   r['sizeValue'], r['unitPrice'], r['printedDiscount']))
