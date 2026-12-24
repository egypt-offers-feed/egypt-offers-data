#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""لولو: «عروض نهاية الأسبوع — رمضان التوفير» (Weekend Offers) — صفحتان.

المصدر: https://www.wowdeals.me/eg/lulu/catalogs/ramadan-weekend-offers (issue 27/277580)
التواريخ مطبوعة على الغلاف: «24-26 DECEMBER 2026» و«٢٤ - ٢٦ ديسمبر ٢٠٢٦».
ص١: كارت واحد (بيض أبيض ٣٠). ص٢: كارتين لحم (مفروم + مكعبات).
الكارت المطبوع هو مصدر الحقيقة؛ ص٢ بيطبع شارة خصم «وفر 13%» و«وفر 17%» → printedDiscount،
وص١ مش مطبوع عليها نسبة → None مع discountCalc محسوب.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'لولو'
DIR = 'magazines/lulu/ramadan-weekend-offers'
PAGES = 2
START = '2026-12-24'
END = '2026-12-26'
DATE_TEXT = 'من ٢٤ ديسمبر إلى ٢٦ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/lulu/catalogs/ramadan-weekend-offers'

# p, n, name, price, old, size, sizeValue, sizeUnit, packCount, printedDiscount, category, box(x,y,w,h)
CARDS = [
    (1, 1, 'بيض أبيض لولو ٣٠ قطعة', 139.95, 160.00, '٣٠ قطعة', 30, 'pcs', 30, None, 'ألبان وأجبان',
     (1.5, 30.0, 96.5, 67.0)),
    (2, 1, 'مفروم لحم بقري بلدي مع الدهن ١ كجم', 389.95, 449.95, '١ كجم', None, '', None, 13, 'لحوم ودواجن وأسماك',
     (1.5, 29.0, 96.5, 27.0)),
    (2, 2, 'لحمة بلدي مكعبات مع الدهن ١ كجم', 399.95, 479.95, '١ كجم', None, '', None, 17, 'لحوم ودواجن وأسماك',
     (1.5, 56.0, 96.5, 41.0)),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    out = []
    for p, n, name, pr, op, size, sv, su, pc, pd, cat, box in CARDS:
        out.append({
            'id': 'lulu-rwo-p%02d-%02d' % (p, n),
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
            'unitBasis': '',
            'unitType': '',
            'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': [box[0], box[1], box[2], box[3]],
            'srcWeb': SRC_WEB,
            'qtyText': '',
            'qtyBasis': 'name',
            'pricePerPiece': round(pr / pc, 2) if pc else pr,
            'productKey': pkey(name),
            'availabilityNote': '',
            'branchNote': '',
            'packCount': pc,
            'printedDiscount': pd,
            'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx['lulu/ramadan-weekend-offers'] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'pages': PAGES,
        'srcWeb': SRC_WEB, 'start': START, 'store': STORE,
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
            print('%-18s p%-3s %-42s %8s %8s box=%s' % (r['id'], r['pageNo'], r['name'][:40], r['price'], r['oldPrice'], r['srcBox']))
