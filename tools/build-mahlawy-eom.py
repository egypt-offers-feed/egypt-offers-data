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
    6: [(x, y, 23, 16) for y in (30, 46, 62) for x in (1, 26, 50.5, 75)][:10],
    7: [(1, 34, 46, 12), (50, 34, 46, 12), (1, 50, 46, 12), (50, 50, 46, 12), (1, 66, 96, 12)],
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
    (6, 1, 'كير اند مور سائل استحمام ٥٠٠ مل انواع', 89.99, '٥٠٠ مل', 'العناية الشخصية'),
    (6, 2, 'كير اند مور مزيل عرق ٥٠ مل', 79.99, '٥٠ مل', 'العناية الشخصية'),
    (6, 3, 'كير اند مور طقم ٢٥٠ مل + ١٠٠ مل', 174.99, '', 'العناية الشخصية'),
    (6, 4, 'كير اند مور طقم ٣٠٠ مل + ١٠٠ مل', 59.99, '', 'العناية الشخصية'),
    (6, 5, 'كير اند مور مزيل عرق ٥٠ مل انواع', 59.99, '٥٠ مل', 'العناية الشخصية'),
    (6, 6, 'كير اند مور مزيل عرق ٥٠ مل رجالي', 66.99, '٥٠ مل', 'العناية الشخصية'),
    (6, 7, 'جاردن اوليان صابون ١٢٠ جم', 61.99, '١٢٠ جم', 'العناية الشخصية'),
    (6, 8, 'كير اند مور غسول ١٠٠ مل', 41.99, '١٠٠ مل', 'العناية الشخصية'),
    (6, 9, 'كير اند مور ماسك شعر ٢٥٠ مل', 77.99, '٢٥٠ مل', 'العناية الشخصية'),
    (6, 10, 'كير اند مور شامبو ٤٠٠ مل + بلسم', 104.99, '٤٠٠ مل', 'العناية الشخصية'),
    (7, 1, 'كلوروكس منظف ومطهر ١٫٥ لتر + ٧٠٠ مل ٣ قطع بالروائح المختلفة', 134.99, '', 'منظفات'),
    (7, 2, 'منظف للحمام بخاخ ٥٠٠ مل + منظف للحمام بجاز ٥٠٠ مل ٢ قطع', 189.99, '', 'منظفات'),
    (7, 3, 'كلوروكس منعم خفيف ٢ لتر', 41.99, '٢ لتر', 'منظفات'),
    (7, 4, 'كلوروكس جيف ٥٠٠ مل + كلوروكس أوانى ٥٠٠ مل', 81.99, '', 'منظفات'),
    (7, 5, 'كلوروكس ٥ قطع ٤٥٠ مل + ٥٠٠ مل', 111.99, '', 'منظفات'),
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
