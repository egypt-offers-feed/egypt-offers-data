#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٦٥ (أحذية) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأحذية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أحذية'
CAT = 'ملابس'

COLS = [2.2, 34.4, 66.6]
CW = 31.0

# (col, name, size, price, old, note, y, h)
CARDS = [
    (2, 'سكيتشر بنص حريمي', '38 - 41', 299.0, 499.0, 'ألوان مختلفة — مقاس ٣٨ : ٤١', 13.0, 19.5),
    (1, 'كونشي حريمي', '37 - 41', 249.0, 399.0, 'موديلات مختلفة وألوان — مقاس ٣٧ : ٤١', 13.0, 19.5),
    (0, 'سليبر حريمي', '37 - 41', 129.0, 179.0, 'ألوان — مقاس ٣٧ : ٤١', 13.0, 19.5),
    (2, 'سكيتشر بنص رجالي', '41 - 45', 299.0, 499.0, 'ألوان مختلفة — مقاس ٤١ : ٤٥', 33.5, 19.5),
    (1, 'كونشي رجالي تريكو', '41 - 45', 249.0, 499.0, 'موديلات مختلفة وألوان — مقاس ٤١ : ٤٥', 33.5, 19.5),
    (0, 'سليبر رجالي', '42 - 45', 129.0, 199.0, 'ألوان — مقاس ٤٢ : ٤٥', 33.5, 19.5),
    (2, 'كوتشي رجالي بنص', '41 - 46', 499.0, 799.0, 'نعل إيفا — بني — مقاس ٤١ : ٤٦', 54.5, 19.5),
    (1, 'كوتشي حريمي جلد', '37 - 41', 249.0, 499.0, 'مقاس ٣٧ : ٤١', 54.5, 19.5),
    (0, 'سليبر حريمي', '37 - 40', 129.0, 199.0, 'ألوان — مقاس ٣٧ : ٤٠ — كارت تاني بنفس الاسم بمقاس ٣٧ : ٤١ وسعر ١٧٩', 54.5, 19.5),
    (2, 'كوتشي رجالي', '41 - 46', 499.0, 799.0, 'نعل إيفا — ألوان — مقاس من ٤١ : ٤٦', 75.3, 19.5),
    (1, 'كوتشي رجالي جلد', '41 - 45', 249.0, 549.0, 'مقاس ٤١ : ٤٥', 75.3, 19.5),
    (0, 'سليبر رجالي', '41 - 45', 129.0, 249.0, 'مقاس ٤١ : ٤٥ — كارت تاني بنفس الاسم بمقاس ٤٢ : ٤٥ وسعر ١٩٩', 75.3, 19.5),
]


def rows():
    out = []
    for i, (col, name, size, price, old, note, y, h) in enumerate(CARDS, 1):
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p65', 'flyerFile': DIR + '/p65.jpg',
            'srcBox': [COLS[col], y, CW, h], 'pageNo': 65, 'srcWeb': WEB,
            'id': 'raneen-cb1-p65-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': None,
            'sizeValue': None, 'sizeUnit': None,
            'unitBasis': None, 'unitType': None,
            'unitPrice': None,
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
            print(r['id'], r['name'], '|', r['size'], '|', r['price'], '/', r['oldPrice'], r['srcBox'])
