#!/usr/bin/env python3
"""كازيون — «فرش كازيون» (fresh-fruit-vegetable-offers-dec27)، صفحة واحدة، ٢٧–٢٨ ديسمبر ٢٠٢٦."""
import json, re

DIR = 'magazines/kazyon/fresh-fruit-vegetable-offers-dec27'
WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/fresh-fruit-vegetable-offers-dec27'
START, END = '2026-12-27', '2026-12-28'
DATETEXT = 'العرض ساري يوم الأحد ٢٧ ديسمبر ويوم الاثنين ٢٨ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية (الكمية محدودة)'

# name, size, price, old, sizeValue, box, printedDiscount, printedSavings
CARDS = [
    ('بطاطا ١ ك',                 '١ ك', 11.95, 14.95, 1, (32.5, 13.0, 50.0, 40.0), 20, 3.0),
    ('برتقال بسرة ١ ك',           '١ ك', 19.95, 24.95, 1, (64.0, 13.0, 93.5, 39.0), 20, 5.0),
    ('يوسفي ١ ك',                 '١ ك', 19.95, 24.95, 1, (4.5, 32.0, 30.5, 61.0), 20, 5.0),
    ('شيكارة بصل أحمر ٣ ك',       '٣ ك', 79.95, 92.95, 3, (32.0, 40.5, 60.5, 68.0), 14, 13.0),
    ('شيكارة بطاطس ٣ ك',          '٣ ك', 74.95, 89.95, 3, (62.0, 40.5, 93.5, 68.0), 17, 15.0),
    ('تفاح أحمر ١ ك',             '١ ك', 59.95, 86.95, 1, (4.5, 64.0, 30.0, 92.0), 31, 27.0),
    ('تفاح اصفر ١ ك',             '١ ك', 59.95, 84.95, 1, (31.0, 70.0, 58.5, 93.0), 29, 25.0),
    ('تفاح سكري ١ ك',             '١ ك', 59.95, 86.95, 1, (60.0, 69.0, 93.5, 91.0), 31, 27.0),
]

def norm(s):
    s = s.replace('ة', 'ه').replace('ى', 'ي').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    s = s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
    return re.sub(r'\s+', '', s)

def main():
    rows = json.load(open('offers.json', encoding='utf-8'))
    have = {r['id'] for r in rows}
    new = []
    for i, (name, size, price, old, sv, box, pd, ps) in enumerate(CARDS, 1):
        rid = 'kazyon-ffvo-p01-%02d' % i
        assert rid not in have, rid
        new.append({
            'id': rid, 'store': 'كازيون', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': 'خضار وفاكهة', 'image': '', 'size': size, 'sizeValue': sv,
            'sizeUnit': 'kg', 'unitBasis': 'كجم', 'unitType': 'وزن',
            'unitPrice': round(price / sv, 2), 'alsoAt': [],
            'srcPage': 'kazyon/fresh-fruit-vegetable-offers-dec27/p01', 'pageNo': 1,
            'flyerFile': DIR + '/p01.jpg', 'srcBox': [box[0], box[1], round(box[2] - box[0], 1), round(box[3] - box[1], 1)], 'srcWeb': WEB,
            'qtyText': None, 'qtyBasis': None, 'pricePerPiece': None, 'packCount': None,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'printedDiscount': pd, 'printedSavings': ps,
            'discountCalc': round((old - price) / old * 100, 1),
        })
    rows.extend(new)
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))

    idx = json.load(open('magazines/index.json', encoding='utf-8'))
    idx['kazyon/fresh-fruit-vegetable-offers-dec27'] = {
        'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': 1,
        'srcWeb': WEB, 'start': START, 'store': 'كازيون', 'title': 'فرش كازيون',
    }
    open('magazines/index.json', 'w', encoding='utf-8').write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
    print('rows now', len(rows), '| index keys', len(idx))
    for r in new:
        print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'], '| disc', r['discountCalc'], 'vs', r['printedDiscount'])

if __name__ == '__main__':
    main()
