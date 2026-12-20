#!/usr/bin/env python3
"""العثيم (عبدالله العثيم مصر): عرض «يوم واحد.. وفر أكتر!» — ٢٠ ديسمبر ٢٠٢٦، ٦ كروت.

المصدر: صفحة المقال على 3orood.info (تاريخ المقال الأحد ٢٠ ديسمبر ٢٠٢٦)، ست صور ١٠٨٠×١٠٨٠،
كل صورة كارت واحد كامل (شارة «يوم واحد.. وفر أكتر!» + المنتج + السعرين + الكابشن المطبوع).

مفيش تاريخ طباعة على أي كارت، فـ`endDate` = ٢٠٢٦-١٢-٢٠ (تاريخ المقال)، و`endType` = date.
`dateText` بيقول اللي مطبوع (شارة اليوم الواحد) + التاريخ، مش نص مطبوع بالحرف.

مفيش بادج نسبة على أي كارت، فالبادج جيت اتقفل على الزوج المطبوع (السعر المشطوب/السعر) —
`printedDiscount` مش موجود، و`discountCalc` محسوب من الزوج.

الحجم مطبوع «250 GM» على الستة، فـsizeValue 250 جم وسعر الوحدة لكل كيلو.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'العثيم'
START = END = '2026-12-20'
DATE_TEXT = 'يوم واحد.. وفر أكتر! — ٢٠ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://3orood.info/%d8%b9%d8%b1%d9%88%d8%b6-%d8%a7%d9%84%d8%b9%d8%ab%d9%8a%d9%85-%d9%85%d8%b5%d8%b1-%d8%a7%d9%84%d8%a7%d8%ad%d8%af-20-%d8%af%d9%8a%d8%b3%d9%85%d8%a8%d8%b1-2026/'
BOX = [0.5, 0.5, 99.0, 99.0]
CAT = 'ألبان وأجبان'

# page, flyer number, printed name, price, struck price
CARDS = [
    (1, 990, 'هالي جبنة قريش', 24.95, 28.95),
    (2, 991, 'شيدر أحمر مستورد', 99.95, 122.95),
    (3, 992, 'موب جبنة ريكفورد', 105.95, 142.95),
    (4, 993, 'موب جبنة ايدام', 99.95, 132.95),
    (5, 994, 'مايز جبن جودة سادة', 105.95, 140.95),
    (6, 995, 'المراعي رومي جبش', 91.95, 106.95),
]
SIZE_TEXT = '٢٥٠ جم'
SIZE_VALUE = 250.0
SIZE_UNIT = 'g'


def build():
    out = []
    for page, fl, name, price, old in CARDS:
        row = {
            'id': 'othaim-%d-00' % fl,
            'store': STORE,
            'name': name,
            'price': price,
            'oldPrice': old,
            'startDate': START,
            'endDate': END,
            'dateText': DATE_TEXT,
            'endType': 'date',
            'category': CAT,
            'size': SIZE_TEXT,
            'sizeValue': SIZE_VALUE,
            'sizeUnit': SIZE_UNIT,
            'unitBasis': 'جرام',
            'unitType': 'وزن',
            'unitPrice': round(price / SIZE_VALUE * 1000, 2),
            'packCount': None,
            'srcPage': 'fl%d' % fl,
            'srcBox': list(BOX),
            'flyerFile': 'flyers/fl%d.jpg' % fl,
            'srcWeb': SRC_WEB,
            'image': '',
            'alsoAt': [],
            'spec': SIZE_TEXT,
            'discountCalc': round((old - price) * 100.0 / old, 1),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('othaim-99')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        print('applied rows', len(rows), 'total offers', len(offers), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
