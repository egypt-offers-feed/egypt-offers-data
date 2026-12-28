#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين: «خصومات قوية على المفروشات والستائر» ٢٩–٣٠ ديسمبر ٢٠٢٦، ٤٦ صفحة.

المصدر: https://www.wowdeals.me/eg/raneen/catalogs/curtains-home-textiles-discounts
صفحة = صنف واحد: الاسم + سطر المواصفات (مقاسات/وزن) + السعر الكبير + السعر القديم مشطوب.
مفيش شارات نسبة مطبوعة. الصفحات اللي فيها بانر بدون سعر مش بتتحول لصفوف.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/curtains-home-textiles-discounts'
DIR = 'magazines/' + SLUG
START, END = '2026-12-29', '2026-12-30'
DATE_TEXT = 'من ٢٩ إلى ٣٠ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/curtains-home-textiles-discounts'
CAT = 'منزل وأجهزة'
BOX = [0.5, 13, 99, 85]

# (page, name, size/spec, price, oldPrice, packCount)
CARDS = [
    (2, 'طقم ملابة ٣ قطع', 'ملابة مقاس ١٧٠×٢٤٠ سم + مخدة مقاس ٤٠×١٢٠ سم + خدادية مقاس ٥٠×٧٠ سم', 159, 229, 3),
    (3, 'دفاية قطيفة سادة', 'ألوان - مقاس ٢٢٠×٢١٠ سم', 179, 247, None),
    (4, 'بطانية مطبوع طبقة واحدة', 'حفر ليزر - ألوان ورسومات - مقاس ٢٢٠×٢٤٠ سم - وزن ٢٢٠٠ جرام تقريباً', 599, 679, None),
    (6, 'طقم لحاف فرو سادة ٤ قطع', 'ألوان - لحاف مقاس ٢٤٠×٢٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم + كوشن مقاس ٤٥×٤٥ سم', 3199, 4249, 4),
    (7, 'بطانية مورانو مراج ٢ طبقة', 'سادة × مطبوع - وجه حفر - ألوان - مقاس ٢٢٠×٢٤٠ سم - وزن ٦٨٠٠ جرام', 1899, 2380, None),
    (8, 'طقم بطانية قطعتين', 'شبابي / أطفالي - طبقة واحدة - رسومات و ألوان - ٢ بطانية مقاس ١٨٠×٢٤٠ سم - بوزن ٥٣٠٠ جرام تقريباً', 1749, 2029, 2),
    (9, 'بطانية سادة زجاج زجزاج طبيقتين', 'ألوان - مقاس ٢٢٠×٢٤٠ سم - وزن ٥٠٠٠ جرام', 1499, 1729, None),
    (10, 'بطانية مورانو طبقة واحدة', 'ألوان - مقاس ٢٢٠×٢٤٠ سم - ٤ كيلو تقريباً', 1299, 1790, None),
    (11, 'طقم بطانية قطيفة ٢ قطعة', 'شبابي سادة و مطبوع - مقاس ١٨٠×٢٤٠ سم - وزن ٤٠٠٠ جرام تقريباً', 1299, 1555, 2),
    (12, 'طقم لحاف مايكروفايبر ٣ قطع', 'رسومات و ألوان - لحاف مقاس ٢٢٠×٢٣٠ سم + ٢ خدادية مقاس ٥٠×٧٠ سم', 1099, 1268, 3),
    (13, 'بطانية طبقة واحدة', 'مقاس ٢٢٠×٢٤٠ سم - رسومات و ألوان - وزن ٣ كيلو تقريباً', 799, 968, None),
    (14, 'دفاية مورانو قطيفة سادة', 'ألوان - مقاس ٢٢٠×٢٤٠ سم - موديل كلود لاش', 769, 893, None),
    (15, 'طقم ملابة شبابي قطن ٦ قطع', 'مطبوع - رسومات و ألوان - ٢ ملابة مقاس ١٨٠×٢٤٠ سم - ٢ خدادية مقاس ٥٥×٧٠ سم - ٢ مخدة مقاس ٤٥×١٢٠ سم', 759, 948, 6),
    (16, 'لحاف مايكروفايبر', 'رسومات و ألوان - موديل madrid - لحاف مقاس ٢٠٠×٢٤٠ سم', 649, 793, None),
    (17, 'طقم ملابة قطن مطبوع ٤ قطع', 'ملابة مقاس ٢٤٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم - رسومات و ألوان', 649, 863, 4),
    (18, 'دفاية مورانو قطيفة سادة', 'ألوان - مقاس ٢٢٠×٢٤٠ سم - موديل فيلفيت - وزن ١٥٠٠ جرام تقريباً - قطعة واحدة', 519, 723, 1),
    (19, 'طقم ملابة قطن مطبوع ٤ قطع', 'ملابة مقاس ٢٤٠×٢٤٠ سم + مخدة مقاس ٤٥×١٦٠ سم + ٢ خدادية مقاس ٥٥×٧٥ سم - رسومات و ألوان', 439, 629, 4),
    (20, 'لحاف فايبر قطعة واحدة', 'مقاس ٢٣٠×٢٠٠ سم - ٢ كيلو تقريباً', 379, 529, 1),
]


def pkey(s):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', s)


def build():
    out = []
    for p, name, spec, pr, op, pack in CARDS:
        out.append({
            'id': 'rncur-p%02d-01' % p,
            'store': STORE,
            'name': name,
            'price': pr,
            'oldPrice': op,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CAT,
            'image': '',
            'size': spec,
            'sizeValue': None,
            'sizeUnit': None,
            'unitBasis': None,
            'unitType': None,
            'unitPrice': None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p),
            'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': BOX,
            'srcWeb': SRC_WEB,
            'qtyText': None,
            'qtyBasis': None,
            'pricePerPiece': None,
            'productKey': pkey(name) + '|' + pkey(spec),
            'availabilityNote': None,
            'branchNote': None,
            'spec': spec,
            'packCount': pack,
            'printedDiscount': None,
            'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[SLUG] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': 46,
        'srcWeb': SRC_WEB, 'start': START, 'store': STORE,
        'title': 'خصومات المفروشات والستائر — ٢٩–٣٠ ديسمبر',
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
            print('%-14s p%-3s %-38s %8s %8s pack=%s' % (r['id'], r['pageNo'], r['name'], r['price'], r['oldPrice'], r['packCount']))
