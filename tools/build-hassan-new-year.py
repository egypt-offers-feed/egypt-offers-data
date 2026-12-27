#!/usr/bin/env python3
"""عروض رأس السنة — حسن وأولاده، الحوامدية (٢٥ ديسمبر ٢٠٢٦ – ٦ يناير ٢٠٢٧)."""
import json, re

STORE = 'حسن وأولاده'
DIR = 'magazines/hassan-sons-markets/new-year-offers-el-hawamidiya'
SRC_WEB = 'https://www.wowdeals.me/eg/hassan-sons-markets/catalogs/new-year-offers-el-hawamidiya'
START, END = '2026-12-25', '2027-01-06'
DATE_TEXT = '٢٥ ديسمبر ٢٠٢٦ إلى ٦ يناير ٢٠٢٧'
NOTE = 'حتى نفاد الكمية'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

XS = [1, 17, 33, 49, 65, 81]
YS = [5, 29, 53, 77]
BOX = {3: [(x, y, 15, 22) for y in YS for x in XS]}

CARDS = [
    (3, 1, 'جبنة قشطة / اسطنبولى براميلى ٢٥٠ جم', 100.00, 110.00, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 2, 'قتيلو رومي مغلف ٢٠٠ جم', 105.00, 120.00, '٢٠٠ جم', 'ألبان وأجبان'),
    (3, 3, 'قتيلو مش دمياطي ٢٥٠ جم', 38.00, 45.00, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 4, 'حلواتي لانشون لمه وزن', 180.00, 260.00, '', 'لحوم ودواجن وأسماك'),
    (3, 5, 'أفاتي جبنة شيدر ساده / كمون / فلفل / جبنة البركة', 300.00, 360.00, '', 'ألبان وأجبان'),
    (3, 6, 'فريكو فلمنك وزن ٢٥٠ جم', 150.00, 180.00, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 7, 'قتيلو جبنة ملح خفيف / كريمي ٥٠٠ جم', 150.00, 170.00, '٥٠٠ جم', 'ألبان وأجبان'),
    (3, 8, 'قتيلو جبنة ملح خفيف طبيعي وزن', 300.00, 350.00, '', 'ألبان وأجبان'),
    (3, 9, 'قتيلو جبنة ملح خفيف وزن', 170.00, 190.00, '', 'ألبان وأجبان'),
    (3, 10, 'ريكفور دينماركي وزن ٢٥٠ جم', 150.00, 180.00, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 11, 'شيدر مستورد نيوزيلاندي', 430.00, 580.00, '', 'ألبان وأجبان'),
    (3, 12, 'جبنة جودا وزن', 480.00, 550.00, '', 'ألبان وأجبان'),
    (3, 13, 'ماينز جبنة شيدر أحمر وزن', 280.00, 320.00, '', 'ألبان وأجبان'),
    (3, 14, 'ماينز جبنة شيدر أنواع وزن', 260.00, 300.00, '', 'ألبان وأجبان'),
    (3, 15, 'سلطة كيري رومي / بيوناني / بسطرمة وزن', 160.00, 210.00, '', 'ألبان وأجبان'),
    (3, 16, 'جهينة حليب ١ لتر', 50.00, 60.00, '١ لتر', 'ألبان وأجبان'),
    (3, 17, 'بيتي حليب ١ لتر', 44.00, 48.00, '١ لتر', 'ألبان وأجبان'),
    (3, 18, 'زيتون دولسي وزن', 80.00, 90.00, '', 'معلبات وعطارة'),
    (3, 19, 'سلطة جبنة كيري لانشون / بياتي / سوسيس وزن', 160.00, 200.00, '', 'ألبان وأجبان'),
    (3, 20, 'سلطة جبنة قريش وزن', 110.00, 140.00, '', 'ألبان وأجبان'),
    (3, 21, 'حلواتي حلاوه ساده', 120.00, 140.00, '', 'سكر وحلويات'),
    (3, 22, 'وادي فودز مخلل وزن', 30.00, 36.00, '', 'معلبات وعطارة'),
    (3, 23, 'لانشون ساده وزن', 100.00, 110.00, '', 'لحوم ودواجن وأسماك'),
    (3, 24, 'زبدة نيوزلاندي وزن', 400.00, 600.00, '', 'ألبان وأجبان'),
]


def units(size, price):
    t = size.translate(AR2LAT).strip()
    m = re.match(r'^([0-9]+(?:[.,][0-9]+)?)\s*(جم|جرام|كجم|كيلو|كيلوجرام|مل|لتر|ل)$', t)
    if not m:
        return None, '', '', '', None
    v = float(m.group(1).replace(',', '.'))
    u = m.group(2)
    if u in ('جم', 'جرام'):
        return v, 'g', 'كجم', 'وزن', round(price * 1000.0 / v, 2)
    if u in ('كجم', 'كيلو', 'كيلوجرام'):
        return v * 1000.0, 'g', 'كجم', 'وزن', round(price / v, 2)
    return v * 1000.0, 'ml', 'لتر', 'حجم', round(price / v, 2)


def norm(s):
    s = s.translate(AR2LAT)
    s = re.sub(r'[\u064b-\u0652]', '', s)
    s = re.sub(r'[^\w\u0621-\u064a0-9]+', '', s)
    return s.lower()


def main():
    out = []
    for p, n, name, pr, op, size, cat in CARDS:
        b = BOX[p][n - 1]
        sv, su, ub, ut, up = units(size, pr)
        out.append({
            'id': 'hassan-sons-ny-p%02d-%02d' % (p, n), 'store': STORE, 'name': name,
            'price': pr, 'oldPrice': op, 'startDate': START, 'endDate': END,
            'dateText': DATE_TEXT, 'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'alsoAt': [], 'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p), 'srcBox': list(b), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': NOTE, 'branchNote': '', 'packCount': None,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    offers = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in out}
    offers = [r for r in offers if r['id'] not in ids] + out
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print('hassan rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
