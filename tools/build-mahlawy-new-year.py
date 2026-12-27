#!/usr/bin/env python3
"""عروض رأس السنة — الملاوي ستورز (٢٢–٢٨ ديسمبر ٢٠٢٦). الصفوف من الطباعة."""
import json, re, sys

STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/new-year-electrical-appliance-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/new-year-electrical-appliance-offers'
START, END = '2026-12-22', '2026-12-28'
DATE_TEXT = '٢٢ ديسمبر ٢٠٢٦ إلى ٢٨ ديسمبر ٢٠٢٦'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

BOX = {
    2: [(x, y, 31, 17) for y in (11, 30, 49, 68) for x in (1, 34, 67)][:11],
    3: [(2, 8, 96, 27), (2, 36, 96, 27), (2, 65, 96, 30)],
    4: [(2, 8, 96, 27), (2, 36, 96, 27), (2, 65, 96, 30)],
}

# (page, n, name, price, oldPrice, size, category)
CARDS = [
    (2, 1, 'مقلاة هوائية ديجيتال ٤ لتر ١٥٠٠ وات MF-CN4002', 2500.00, 4499.00, '٤ لتر', 'منزل وأجهزة'),
    (2, 2, 'مقلاة هوائية ديجيتال ٤ لتر AF-7450V', 6999.00, 7499.00, '٤ لتر', 'منزل وأجهزة'),
    (2, 3, 'مفرمة لحم ١٥٠٠ وات GT-AF1200', 2999.00, 3999.00, '', 'منزل وأجهزة'),
    (2, 4, 'ميكروويف ديجيتال ٢٠ لتر ٢٨ برنامج', 7499.00, 7999.00, '٢٠ لتر', 'منزل وأجهزة'),
    (2, 5, 'ميكروويف ستانلس ستيل ٢٠ لتر ٧٠٠ وات', 5499.00, 5999.00, '٢٠ لتر', 'منزل وأجهزة'),
    (2, 6, 'ميكروويف ٢٠ لتر بالجريل', 3750.00, 3850.00, '٢٠ لتر', 'منزل وأجهزة'),
    (2, 7, 'فرن كهربائي ٤٥ لتر', 4800.00, 5261.00, '٤٥ لتر', 'منزل وأجهزة'),
    (2, 8, 'ميكروويف شواية ٣٠ لتر', 9099.00, 9448.00, '٣٠ لتر', 'منزل وأجهزة'),
    (2, 9, 'ميكروويف شواية ٢٥ لتر', 7249.00, 7899.00, '٢٥ لتر', 'منزل وأجهزة'),
    (2, 10, 'بوتاجاز ٥٠×٥٠', 2449.00, 2678.00, '', 'منزل وأجهزة'),
    (2, 11, 'ميكروويف ٢٠ لتر', 7599.00, 7899.00, '٢٠ لتر', 'منزل وأجهزة'),
    (3, 1, 'ATA شاشة ٣٢ عادة', 4555.00, 5045.00, '٣٢ بوصة', 'إلكترونيات'),
    (3, 2, 'ATA شاشة ٤٣ عادة', 8000.00, 8899.00, '٤٣ بوصة', 'إلكترونيات'),
    (3, 3, 'تورنادو شاشة ٣٢ بوصة 32EL8250EB', 7500.00, 8620.00, '٣٢ بوصة', 'إلكترونيات'),
    (4, 1, 'ATA شاشة ٣٢ سمارت', 6200.00, 6870.00, '٣٢ بوصة', 'إلكترونيات'),
    (4, 2, 'تورنادو شاشة ٥٠ بوصة 4K سمارت 50UA3300E', 18950.00, 21850.00, '٥٠ بوصة', 'إلكترونيات'),
    (4, 3, 'ATA شاشة ٥٥ سمارت 4K', 15700.00, 17399.00, '٥٥ بوصة', 'إلكترونيات'),
]


def norm(s):
    s = s.translate(AR2LAT)
    s = re.sub(r'[\u064b-\u0652]', '', s)
    s = re.sub(r'[^\w\u0621-\u064a0-9]+', '', s)
    return s.lower()


def main():
    out = []
    for p, n, name, pr, op, size, cat in CARDS:
        b = BOX[p][n - 1]
        out.append({
            'id': 'el-mahlawy-ny-p%02d-%02d' % (p, n),
            'store': STORE, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': None, 'sizeUnit': '', 'unitBasis': '', 'unitType': '', 'unitPrice': None,
            'alsoAt': [], 'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p), 'srcBox': list(b), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': '', 'branchNote': '', 'packCount': None,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    offers = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in out}
    offers = [r for r in offers if r['id'] not in ids] + out
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print('mahlawy rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
