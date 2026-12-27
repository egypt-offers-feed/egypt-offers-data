#!/usr/bin/env python3
"""عروض آخر الشهر — الملاوي ستورز (٢٤–٣٠ ديسمبر ٢٠٢٦). الصفوف من الطباعة."""
import json, re, os

STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/end-of-month-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/end-of-month-offers'
START, END = '2026-12-24', '2026-12-30'
DATE_TEXT = '٢٤ ديسمبر ٢٠٢٦ إلى ٣٠ ديسمبر ٢٠٢٦'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

BOX = {
    3: [(2, 72, 31, 20), (34, 72, 31, 20), (67, 72, 31, 20)],
    4: [(x, y, 31, 22) for y in (22, 60) for x in (1, 34, 67)],
}

CARDS = [
    (3, 1, 'ريفولي صابون سائل للاستحمام ٣ لتر (أنواع)', 216.99, '٣ لتر', 'العناية الشخصية'),
    (3, 2, 'ريفولي صابون سائل للاستحمام ٢ لتر (أنواع)', 164.99, '٢ لتر', 'العناية الشخصية'),
    (3, 3, 'ريفولي صابون سائل للاستحمام ١ لتر (أنواع)', 91.99, '١ لتر', 'العناية الشخصية'),
    (4, 1, 'باهي أوتوماتيك ٨ كيلو + ١ كيلو', 436.99, '٨ كجم', 'منظفات'),
    (4, 2, 'باهي أوتوماتيك ٤ كيلو + ٥٠٠ جم', 239.99, '٤ كجم', 'منظفات'),
    (4, 3, 'باهي أوتوماتيك ٢٫٥ كيلو + ٢٠٠ جم', 154.99, '٢.٥ كجم', 'منظفات'),
    (4, 4, 'باهي مسحوق يدوي ٢ كيلو + ٢٠٠ جم', 139.99, '٢ كجم', 'منظفات'),
    (4, 5, 'باهي مسحوق يدوي ١٫٥ كيلو + ٢٠٠ جم', 106.99, '١.٥ كجم', 'منظفات'),
    (4, 6, 'باهي مسحوق يدوي ١ كيلو + ١١٥ جم', 71.99, '١ كجم', 'منظفات'),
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
    if u in ('مل', 'لتر', 'ل'):
        return v * 1000.0, 'ml', 'لتر', 'حجم', round(price / v, 2)
    return v, 'ml', 'لتر', 'حجم', round(price * 1000.0 / v, 2)


def norm(s):
    s = s.translate(AR2LAT)
    s = re.sub(r'[\u064b-\u0652]', '', s)
    s = re.sub(r'[^\w\u0621-\u064a0-9]+', '', s)
    return s.lower()


def main():
    out = []
    for p, n, name, pr, size, cat in CARDS:
        b = BOX[p][n - 1]
        sv, su, ub, ut, up = units(size, pr)
        out.append({
            'id': 'el-mahlawy-eom-p%02d-%02d' % (p, n), 'store': STORE, 'name': name,
            'price': pr, 'oldPrice': None, 'startDate': START, 'endDate': END,
            'dateText': DATE_TEXT, 'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'alsoAt': [], 'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p), 'srcBox': list(b), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': '', 'branchNote': '', 'packCount': None,
            'printedDiscount': None, 'printedSavings': None, 'discountCalc': None,
        })
    offers = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in out}
    offers = [r for r in offers if r['id'] not in ids] + out
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print('eom rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
