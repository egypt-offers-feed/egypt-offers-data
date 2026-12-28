#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض يوم واحد — خضار وفاكهة» ٢٩ ديسمبر ٢٠٢٦، ٤ صفحات.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/one-day-fruits-vegetables-offer
كل صفحة كارت واحد: اسم الصنف + «١ كجم» + أيقونة الميزان + السعر الكبير + السعر القديم مشطوب
+ شارة نسبة + بابل «وفر». الأسعار للكيلو زي ما هي مطبوعة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيم'
SLUG = 'bim-egypt/one-day-fruits-vegetables-offer'
DIR = 'magazines/' + SLUG
START, END = '2026-12-29', '2026-12-29'
DATE_TEXT = 'الثلاثاء ٢٩ ديسمبر ٢٠٢٦ — عرض لمدة يوم واحد'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/one-day-fruits-vegetables-offer'
FRUIT = 'خضار وفاكهة'

# (page, name, price, oldPrice, printedDiscount, printedSavings, box)
CARDS = [
    (1, 'تفاح أحمر إيطالي ١ كجم', 69.95, 89.95, 22, 20, [20, 13, 60, 67]),
    (2, 'تفاح أصفر إيطالي ١ كجم', 69.95, 84.95, 18, None, [20, 13, 60, 67]),
    (3, 'موز بلدي ١ كجم', 29.95, 37.95, None, 8, [20, 13, 60, 67]),
    (4, 'فلفل ألوان ١ كجم', 42.95, 46.95, 9, None, [20, 13, 60, 67]),
]
SIZE = '١ كجم'


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for p, name, pr, op, pd, ps, box in CARDS:
        out.append({
            'id': 'bim-odfv29-p%02d-01' % p,
            'store': STORE,
            'name': name,
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': FRUIT,
            'image': '',
            'size': SIZE,
            'sizeValue': 1.0,
            'sizeUnit': 'kg',
            'unitBasis': 'كجم',
            'unitType': 'وزن',
            'unitPrice': round(pr / 1.0, 2),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': pr,
            'productKey': pkey(name) + '|' + re.sub(r'\s', '', SIZE),
            'availabilityNote': '',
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
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': 4,
        'srcWeb': SRC_WEB, 'start': START, 'store': STORE,
        'title': 'عرض يوم واحد خضار وفاكهة ٢٩ ديسمبر',
    }
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True))
        f.write('\n')
    print('index key ok, entries:', len(idx))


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
        for r in rows:
            print('%-20s p%s %-26s %7s %7s unit=%s dc=%s pd=%s ps=%s' % (
                r['id'], r['pageNo'], r['name'], r['price'], r['oldPrice'],
                r['unitPrice'], r['discountCalc'], r['printedDiscount'], r['printedSavings']))
