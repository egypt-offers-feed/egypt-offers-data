#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٦٤ (ملابس) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الملابس — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — ملابس'
CAT = 'ملابس'

COLS = [2.2, 34.4, 66.6]
CW = 31.0
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')

# (col, name, size, price, old, note, packCount, y, h)
CARDS = [
    (2, 'بنجلون ليجن حريمي ليكرا', 'S - XL - 2XL', 219.0, 240.0, 'لاكوستين Lacostein — ألوان متعددة — مقاس S ، XL ، 2XL', None, 13.0, 19.6),
    (1, 'شورت حريمي ليكرا', 'S - XL - 2XL', 149.0, 175.0, 'لاكوستين Lacostein — ألوان متعددة — مقاس S ، XL ، 2XL', None, 13.0, 19.6),
    (0, 'سويت برا حريمي ليكرا', 'S - XL - 2XL', 159.0, 180.0, 'لاكوستين Lacostein — ألوان متعددة — مقاس S ، XL ، 2XL', None, 13.0, 19.6),
    (2, 'بدي كم ليكرا حريمي', 'S - XL - 2XL', 199.0, 230.0, 'لاكوستين Lacostein — ألوان متعددة — مقاس S ، XL ، 2XL', None, 34.0, 19.6),
    (1, 'هاي كول كم ليكرا حريمي', 'S - XL - 2XL', 219.0, 250.0, 'لاكوستين Lacostein — ألوان متعددة — مقاس S ، XL ، 2XL', None, 34.0, 19.6),
    (0, 'بنتلون حريمي', 'XL - 3XL', 249.0, 399.0, 'ميلتون — وايد ليج — مقاس من XL ، 3XL', None, 34.0, 19.6),
    (2, 'شال موهير', '', 149.0, 199.0, 'أشكال وألوان مختلفة — مقاس غير مطبوع', None, 54.0, 20.0),
    (1, 'طرحة شيفون ديجيتال', '', 129.0, 149.0, 'ألوان مختلفة — قطعة واحدة — مقاس غير مطبوع', None, 54.0, 20.0),
    (0, 'بنتلون بيزك أطفال', '4 - 10 سنة', 349.0, 449.0, 'قطن بيزك — كحلي — مقاس ٤ : ١٠', None, 54.0, 20.0),
    (2, 'هودي بيزك أطفال', '4 - 10 سنة', 349.0, 499.0, 'أسود — مقاس ٤ إلى ١٠', None, 75.3, 19.2),
    (1, 'باك سبور رجالي 3 قطع', 'S - XL - 3XL', 359.0, 389.0, 'جيل — أبيض — مقاس S ، XL ، 3XL', 3, 75.3, 19.2),
    (0, 'باك بوكسر رجالي 3 قطع', 'S - XL - 3XL', 259.0, 279.0, 'جيل — أشكال وألوان مختلفة — مقاس S ، XL ، 3XL', 3, 75.3, 19.2),
]


def rows():
    out = []
    for i, (col, name, size, price, old, note, pack, y, h) in enumerate(CARDS, 1):
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p64', 'flyerFile': DIR + '/p64.jpg',
            'srcBox': [COLS[col], y, CW, h], 'pageNo': 64, 'srcWeb': WEB,
            'id': 'raneen-cb1-p64-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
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
