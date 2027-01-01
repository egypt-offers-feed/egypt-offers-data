#!/usr/bin/env python3
"""كازيون — «عرض اليوم الواحد» برسيل وزيت وبيض (one-day-offers-persil-oil-eggs)، ٤ صفحات، السبت ٢ يناير ٢٠٢٧ فقط."""
import json, re, sys

DIR = 'magazines/kazyon/one-day-offers-persil-oil-eggs'
WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offers-persil-oil-eggs'
START, END = '2027-01-02', '2027-01-02'
DATETEXT = 'العرض ساري يوم السبت ٢ يناير فقط وحتى نفاد الكمية (الكمية محدودة)'
BOX = [6.0, 8.0, 88.0, 80.0]

# page, name, size, price, old, sv, su, ub, ut, pack, printedDiscount, printedSavings, category, note
CARDS = [
    (1, 'برسيل مسحوق أوتوماتيك أنواع مختلفة ١ ك', '١ ك', 349.95, 399.95, 1, 'kg', 'كجم', 'وزن', None,
     13, 50.0, 'منظفات', 'الطباعة: برسيل مسحوق أوتوماتيك أنواع مختلفة ١ ك — بادج مطبوع -13%'),
    (2, 'الممتاز أو هدية زيت خليط ١ ل', '١ ل', 91.95, 97.95, 1, 'l', 'لتر', 'حجم', None,
     None, 6.0, 'زيوت وسمن', 'الطباعة: الممتاز أو هدية — زيت خليط ١ ل — سعر واحد للبديلين على الكارت'),
    (3, 'بيض أبيض ٣٠ ق', '٣٠ ق', 129.25, 141.95, 30, 'pcs', 'قطعة', 'عدد', 30,
     None, 12.7, 'بيض', 'الطباعة: بيض أبيض ٣٠ ق'),
    (4, 'بيض أحمر ٣٠ ق', '٣٠ ق', 138.25, 149.95, 30, 'pcs', 'قطعة', 'عدد', 30,
     None, 11.7, 'بيض', 'الطباعة: بيض أحمر ٣٠ ق'),
]


def norm(s):
    s = s.replace('ة', 'ه').replace('ى', 'ي').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    s = s.translate(str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789'))
    return re.sub(r'\s+', '', s)


def rows():
    out = []
    for page, name, size, price, old, sv, su, ub, ut, pack, pd, ps, cat, note in CARDS:
        out.append({
            'id': 'kazyon-odpje-p%02d-01' % page, 'store': 'كازيون', 'name': name,
            'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size, 'sizeValue': sv, 'sizeUnit': su,
            'unitBasis': ub, 'unitType': ut, 'unitPrice': round(price / sv, 2), 'alsoAt': [],
            'srcPage': 'kazyon/one-day-offers-persil-oil-eggs/p%02d' % page, 'pageNo': page,
            'flyerFile': DIR + '/p%02d.jpg' % page, 'srcBox': BOX, 'srcWeb': WEB,
            'qtyText': None, 'qtyBasis': None, 'pricePerPiece': None, 'packCount': pack,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': 'حتى نفاد الكمية', 'branchNote': None,
            'printedDiscount': pd, 'printedSavings': ps,
            'discountCalc': round((old - price) / old * 100, 1),
            'sizeNote': note,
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
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| unit', r['unitPrice'],
                  '| disc', r['discountCalc'], 'vs printed', r['printedDiscount'])
