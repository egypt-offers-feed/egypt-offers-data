#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٥١ (borcam كوبايات ومجات زجاج) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأدوات المنزلية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أدوات منزلية'
CAT = 'منزل وأجهزة'

L, M, R = 2.5, 35.0, 67.5
RW = 30.0

# (box, name, pack, price, old, note, size_text, size_value, size_unit)
P51 = [
    ([R, 17.4, RW, 19.2], 'طقم شوب زجاج ٦ قطع', 6, 319.0, 389.0, 'borcam — سعة 370 ملي', '', None, None),
    ([M, 17.4, RW, 19.2], 'طقم كاسات زجاج تركي ٦ قطع', 6, 229.0, 280.0, 'borcam — أشكال و مقاسات', '', None, None),
    ([L, 17.4, RW, 19.2], 'طقم كأس زجاج تركي ٦ قطع', 6, 219.0, 270.0, 'borcam — سعة 170 ملي', '', None, None),
    ([R, 37.4, RW, 19.2], 'طقم شوب دينمكس ٦ قطع', 6, 200.0, 235.0, 'borcam — سعة 337 ملي', '', None, None),
    ([M, 37.4, RW, 19.2], 'طقم شوب زجاج ٦ قطع', 6, 200.0, 250.0, 'borcam — فيروز', '', None, None),
    ([L, 37.4, RW, 19.2], 'طقم شوب زجاج تركي ٦ قطع', 6, 330.0, 399.0, 'borcam — باريل ألوان - 500 ملي', '', None, None),
    ([R, 57.3, RW, 19.0], 'طقم مج زجاج تركي ٦ قطع', 6, 220.0, 270.0, 'borcam — أيكونك - 270 ملي - سادة', '', None, None),
    ([M, 57.3, RW, 19.0], 'طقم مج ٦ قطع', 6, 299.0, 365.0, 'borcam — زجاج تركي بنجون 295 ملي', '', None, None),
    ([L, 57.3, RW, 19.0], 'طقم شوب زجاج ٦ قطع', 6, 220.0, 270.0, 'borcam — سعة 310 ملي', '', None, None),
    ([R, 77.4, RW, 19.0], 'بولة زجاج تركي', 1, 50.0, 70.0, 'borcam', '٢٣ سم', 23.0, 'cm'),
    ([M, 77.4, RW, 19.0], 'بولة شيف زجاج', 1, 25.0, 36.0, 'borcam — زجاج موف', '٣٤٠ ملي', 340.0, 'ml'),
    ([L, 77.4, RW, 19.0], 'طقم استكانة ٦ قطع', 6, 220.0, 260.0, 'borcam — زجاج تركي - 142 ملي', '', None, None),
]

AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def rows():
    out = []
    for i, (box, name, pack, price, old, note, stext, sv, su) in enumerate(P51, 1):
        size = stext or (('%s قطع' % pack).translate(AR) if pack > 1 else '')
        setrow = pack > 1
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p51', 'flyerFile': DIR + '/p51.jpg',
            'srcBox': box, 'pageNo': 51, 'srcWeb': WEB,
            'id': 'raneen-cb1-p51-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': sv if sv is not None else (float(pack) if setrow else None),
            'sizeUnit': su if su else ('pcs' if setrow else None),
            'unitBasis': 'قطعة' if setrow else None,
            'unitType': 'عدد' if setrow else None,
            'unitPrice': round(price / pack, 2),
            'discountCalc': round((old - price) / old * 100, 1),
        })
    return out


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        have = {r['id'] for r in data}
        for r in new:
            assert r['id'] not in have, r['id']
        data.extend(new)
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(new), 'total', len(data))
    else:
        for r in new:
            print(r['id'], r['name'][:44], '|', r['size'], '|', r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'])
