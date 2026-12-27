#!/usr/bin/env python3
"""عروض رأس السنة — مكاوي ماركت (٢٥ ديسمبر ٢٠٢٦ – ١٠ يناير ٢٠٢٧)."""
import json, re

STORE = 'مكاوي ماركت'
DIR = 'magazines/mekawy-market/happy-new-year-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/mekawy-market/catalogs/happy-new-year-offers'
START, END = '2026-12-25', '2027-01-10'
DATE_TEXT = '٢٥ ديسمبر ٢٠٢٦ إلى ١٠ يناير ٢٠٢٧'
NOTE = 'حتى نفاد الكمية - فرع ترسا (الهرم) وفرع عز الدين عمر'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

BOX = {}

# p02: cheese & olives — 3 x 3 grid (regular template)
G = [(7.5, 19.4, 26.6, 23.2), (37.0, 19.4, 26.3, 23.2), (66.7, 19.4, 26.3, 23.2)]
BOX[2] = [G[0], G[1], G[2],
          (7.5, 43.4, 26.6, 23.2), (37.0, 43.4, 26.3, 23.2), (66.7, 43.4, 26.3, 23.2),
          (7.5, 67.1, 26.6, 23.2), (37.0, 67.1, 26.3, 23.2), (66.7, 67.1, 26.3, 23.2)]

# p03: Domty cheese — 3 x 4 grid + one centred card at the bottom
D = [(0.3, 29.1, 31.7, 13.0), (32.9, 29.1, 31.9, 13.0), (65.0, 29.1, 33.4, 13.0)]
BOX[3] = [D[0], D[1], D[2],
          (0.3, 43.1, 31.7, 13.0), (32.9, 43.1, 31.9, 13.0), (65.0, 43.1, 33.4, 13.0),
          (0.3, 57.2, 31.7, 13.0), (32.9, 57.2, 31.9, 13.0), (65.0, 57.2, 33.4, 13.0),
          (0.3, 71.6, 31.7, 13.0), (32.9, 71.6, 31.9, 13.0), (65.0, 71.6, 33.4, 13.0),
          (27.0, 85.9, 38.5, 12.9)]

CARDS = [
    (2, 1, 'خشتالة ريكفورد هولندي ٢٥٠ جم', 139.95, 149.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 2, 'جبنة براميلي ساحة ٢٥٠ جم', 48.95, 52.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 3, 'جبن رومي قديم ٢٥٠ جم', 101.95, 104.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 4, 'جبنة فلمنك وست زن مستورد ٢٥٠ جم', 134.95, 147.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 5, 'جبنة فلمنك تشيزا ٢٥٠ جم', 127.95, 137.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 6, 'خشتالة شيدر طبيعي ٢٥٠ جم', 103.95, 114.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 7, 'زيتون مشوي ٢٥٠ جم', 39.95, 44.95, '٢٥٠ جم', 'مخللات وزيتون'),
    (2, 8, 'قيتلو جبنة رومي شمع ٢٥٠ جم', 128.95, 133.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (2, 9, 'خشتالة جبنة جوده ٢٥٠ جم', 109.95, 131.95, '٢٥٠ جم', 'ألبان وأجبان'),

    (3, 1, 'دومتي ملح خفيف طبيعي ٢٥٠ جم', 74.95, 78.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 2, 'دومتي فيتا براميلي اسطنبولي طبيعي ٢٥٠ جم', 67.95, 74.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 3, 'دومتي ملح خفيف ٢٥٠ جم', 31.95, 37.95, '٢٥٠ جم', 'ألبان وأجبان'),
    (3, 4, 'دومتي ملح خفيف ٤٠٠ جم طبيعي', 127.95, 132.95, '٤٠٠ جم', 'ألبان وأجبان'),
    (3, 5, 'دومتي عبوات طبيعي', 117.95, 127.95, '', 'ألبان وأجبان'),
    (3, 6, 'دومتي كريمي ٤٠٠ جم', 84.95, 92.95, '٤٠٠ جم', 'ألبان وأجبان'),
    (3, 7, 'دومتي موزاريلا جولد ٤٠٠ جم طبيعي', 139.95, 149.95, '٤٠٠ جم', 'ألبان وأجبان'),
    (3, 8, 'دومتي موزاريلا ٤٠٠ جم', 84.95, 93.95, '٤٠٠ جم', 'ألبان وأجبان'),
    (3, 9, 'دومتي و هيرو ديليسي كريمي ٢٢٠ جم', 116.95, 124.95, '٢٢٠ جم', 'ألبان وأجبان'),
    (3, 10, 'دومتي جولد ٥٠٠ جم', 79.95, 86.95, '٥٠٠ جم', 'ألبان وأجبان'),
    (3, 11, 'دومتي جولد', 38.95, 41.95, '', 'ألبان وأجبان'),
    (3, 12, 'دومتي موزاريلا ٥٠٠ جم', 174.95, 184.95, '٥٠٠ جم', 'ألبان وأجبان'),
    (3, 13, 'دومتي بلس ٥٠٠ جم', 54.95, 59.95, '٥٠٠ جم', 'ألبان وأجبان'),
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


# rows whose print states a piece count the guard must see (e.g. "90+70")
PACK = {'doha-hb-p04-11': 30, 'doha-hb-p04-14': 2, 'doha-hb-p04-15': 20,
        'doha-hb-p05-2': 2, 'doha-hb-p05-6': 2, 'doha-hb-p05-12': 2, 'doha-hb-p05-15': 2, 'doha-hb-p05-16': 2,
        'doha-hb-p06-5': 12, 'doha-hb-p06-6': 4, 'doha-hb-p06-8': 12,
        'doha-hb-p06-10': 12, 'doha-hb-p06-12': 6, 'doha-hb-p06-13': 3, 'doha-hb-p06-18': 20,
        'doha-hb-p07-5': 4, 'doha-hb-p07-6': 4, 'doha-hb-p07-13': 2,
        'doha-hb-p08-3': 2, 'doha-hb-p08-4': 6, 'doha-hb-p08-07': 6, 'doha-hb-p08-10': 6, 'doha-hb-p08-8': 58,
        'doha-hb-p08-13': 3, 'doha-hb-p08-14': 3, 'doha-hb-p08-16': 3, 'doha-hb-p08-21': 2}


def main():
    out = []
    for p, n, name, pr, op, size, cat in CARDS:
        b = BOX[p][n - 1]
        sv, su, ub, ut, up = units(size, pr)
        # non-food at 50 ml/g or less carries no unit price (size-ranges rule)
        if cat in ('تجميل', 'عناية شخصية') and sv is not None and su in ('ml', 'g') and sv <= 50:
            up, ub, ut = None, '', ''
        out.append({
            'id': 'mekawy-hny-p%02d-%02d' % (p, n), 'store': STORE, 'name': name,
            'price': pr, 'oldPrice': (op if op else None), 'startDate': START, 'endDate': END,
            'dateText': DATE_TEXT, 'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'alsoAt': [], 'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p), 'srcBox': list(b), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': NOTE, 'branchNote': '',
            'packCount': PACK.get('mekawy-hny-p%02d-%02d' % (p, n)),
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    offers = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in out}
    offers = [r for r in offers if r['id'] not in ids] + out
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print('mekawy rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
