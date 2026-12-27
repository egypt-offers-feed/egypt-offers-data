#!/usr/bin/env python3
"""عروض رأس السنة — أبو صالح ماركت (٢٤ ديسمبر ٢٠٢٦ – ٧ يناير ٢٠٢٧)."""
import json, re

STORE = 'أبو صالح ماركت'
DIR = 'magazines/abu-saleh-market/happy-new-year-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/abu-saleh-market/catalogs/happy-new-year-offers'
START, END = '2026-12-24', '2027-01-07'
DATE_TEXT = '٢٤ ديسمبر ٢٠٢٦ إلى ٧ يناير ٢٠٢٧'
NOTE = 'حتى نفاد الكمية'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

XS3 = [13, 37, 64]
W3 = 23
YS = {3: [19, 39, 58, 77]}
H = {3: 18}
BOX = {p: [(x, y, W3, H[p]) for y in ys for x in XS3] for p, ys in YS.items()}
# p03 row 4: the first column slot holds two small cards
BOX[3] = [(x, y, W3, H[3]) for y in YS[3][:3] for x in XS3] + [
    (13.5, 77, 11.5, H[3]), (25, 77, 11.5, H[3]), (37, 77, W3, H[3]), (64, 77, W3, H[3])]

CARDS = [
    (3, 1, 'جبنة براميلي ٢٥٠ جم', 39.95, 48.75, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 2, 'جينا جبنه مليح طبيعي ١٠٠٪ ٢٥٠ جم', 54.95, 59.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 3, 'جبنة رومي بطارخ ٢٥٠ جم', 92.45, 99.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 4, 'شيدر مستورد ٢٥٠ جم', 94.95, 117.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 5, 'جودة جبنة مستورد ٢٥٠ جم', 104.95, 118.75, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 6, 'تتززا فلمنك ٢٥٠ جم', 119.95, 131.25, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 7, 'حلاوه بلدي ٢٥٠ جم', 32.45, 37.45, '٢٥٠ جم', 'حلويات'),
    (3, 8, 'بسطرمه بلدي بالثوم ٢٥٠ جم', 154.95, 172.45, '٢٥٠ جم', 'لحوم باردة'),
    (3, 9, 'اطياب لانشون انواع ٢٥٠ جم', 79.95, 84.95, '٢٥٠ جم', 'لحوم باردة'),
    (3, 10, 'زيتون اخضر جامبو ٢٥٠ جم', 24.95, 31.00, '٢٥٠ جم', 'مخللات وزيتون'),
    (3, 11, 'شيبجون مخلل بوليف وزن', 19.95, 24.95, '', 'مخللات وزيتون'),
    (3, 12, 'سلطه رنجه ٢٥٠ جم', 62.45, 75.00, '٢٥٠ جم', 'مخللات وزيتون'),
    (3, 13, 'سلطة لانشون ٢٥٠ جم', 54.95, 57.45, '٢٥٠ جم', 'لحوم باردة'),
]


def units(size, price):
    t = size.translate(AR2LAT).replace('\u066b', '.').strip()
    m = re.match(r'^([0-9]+(?:[.,][0-9]+)?)\s*(جم|جرام|كجم|كيلو|كيلوجرام|مل|لتر|ل)$', t)
    if not m:
        return None, '', '', '', None
    v = float(m.group(1).replace(',', '.'))
    u = m.group(2)
    if u in ('جم', 'جرام'):
        return v, 'g', 'كجم', 'وزن', round(price * 1000.0 / v, 2)
    if u in ('كجم', 'كيلو', 'كيلوجرام'):
        return v * 1000.0, 'g', 'كجم', 'وزن', round(price / v, 2)
    if u == 'مل':
        return v, 'ml', 'لتر', 'حجم', round(price * 1000.0 / v, 2)
    return v * 1000.0, 'ml', 'لتر', 'حجم', round(price / v, 2)


def norm(s):
    s = s.translate(AR2LAT)
    s = re.sub(r'[\u064b-\u0652\u0640]', '', s)
    s = s.replace('ـ', '').replace('أ', 'ا').replace('إ', 'ا').replace('آ', 'ا')
    s = s.replace('ى', 'ي').replace('ة', 'ه')
    s = re.sub(r'[^0-9A-Za-z\u0621-\u064a]+', ' ', s)
    return re.sub(r'\s+', ' ', s).strip().lower()


def main():
    out = []
    for p, n, name, pr, op, size, cat in CARDS:
        b = BOX[p][n - 1]
        sv, su, ub, ut, up = units(size, pr)
        out.append({
            'id': 'abu-saleh-ny-p%02d-%02d' % (p, n), 'store': STORE, 'name': name,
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
    print('abu-saleh rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
