#!/usr/bin/env python3
"""عروض السعادة في سلة — أسواق الضحى (٢٥ ديسمبر ٢٠٢٦ – ٩ يناير ٢٠٢٧)."""
import json, re

STORE = 'أسواق الضحى'
DIR = 'magazines/al-doha-market/happiness-in-a-basket'
SRC_WEB = 'https://www.wowdeals.me/eg/al-doha-market/catalogs/happiness-in-a-basket'
START, END = '2026-12-25', '2027-01-09'
DATE_TEXT = '٢٥ ديسمبر ٢٠٢٦ إلى ٩ يناير ٢٠٢٧'
NOTE = 'حتى نفاد الكمية - المعادي الجديدة، ١٢٨ شارع البحث الجنائي / صقر قريش'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

BOX = {}
# p02: cheese/pickles page — 4 + 2 + 3 + 2 + 4 + 2 + 4 cards
BOX[2] = [(5, 12, 27, 15), (34, 12, 21, 15), (57, 15, 19, 12), (78, 15, 20, 12),
          (5, 28, 27, 12), (34, 28, 21, 12),
          (5, 40, 27, 11), (38, 38, 24, 13), (72, 40, 26, 11),
          (5, 52, 27, 11), (72, 52, 26, 11),
          (5, 64, 26, 12), (32, 64, 22, 12), (55, 64, 22, 12), (78, 64, 20, 12),
          (32, 77, 22, 10), (55, 77, 22, 10),
          (5, 88, 27, 11), (33, 88, 22, 11), (56, 88, 21, 11), (78, 88, 21, 11)]

CARDS = [
    (2, 1, 'أفاتي شيدر أنواع أولاد فان (عدا البسطرمة)', 364.80, 389.80, '', 'ألبان وأجبان'),
    (2, 2, 'أفاتي فلمنك هولندي وزن', 579.80, 649.80, '', 'ألبان وأجبان'),
    (2, 3, 'رويال جودة هولندي وزن', 489.80, 599.80, '', 'ألبان وأجبان'),
    (2, 4, 'رويال شيدر إيرلندي وزن', 399.80, 489.80, '', 'ألبان وأجبان'),
    (2, 5, 'رومي بطارخ وزن', 419.80, 439.80, '', 'ألبان وأجبان'),
    (2, 6, 'رويال جبنة مدخنة هولندي وزن', 599.80, 700.00, '', 'ألبان وأجبان'),
    (2, 7, 'جبنة براميلي وزن', 199.80, 219.80, '', 'ألبان وأجبان'),
    (2, 8, 'الأضحى كوكتيل مخللات وزن', 74.80, 89.80, '', 'مخللات وزيتون'),
    (2, 9, 'زيتون كالاماتا سوبر وزن', 199.80, 274.80, '', 'مخللات وزيتون'),
    (2, 10, 'دومتي جبنة ملح خفيف وزن', 154.80, 184.80, '', 'ألبان وأجبان'),
    (2, 11, 'شوكولاتة سبريد بيضاء أو بني وزن', 214.80, 234.80, '', 'معلبات وعطارة'),
    (2, 12, 'الأضحى سلطة لانشون فاخرة وزن', 249.80, 269.80, '', 'لحوم باردة'),
    (2, 13, 'الأضحى سلطة جبنة بالبسطرمة وزن', 274.80, 299.80, '', 'لحوم باردة'),
    (2, 14, 'أفاتي فيتا طبيعي تتراباك ٥٠٠ جم', 79.95, 108.00, '٥٠٠ جم', 'ألبان وأجبان'),
    (2, 15, 'جريت فود قشطة دجاج مدخن وزن', 349.80, 419.80, '', 'لحوم باردة'),
    (2, 16, 'جريت فود صدور رومي مدخن وزن', 369.80, 469.80, '', 'لحوم باردة'),
    (2, 17, 'ميكسيس مشبور للبيتزا وزن', 369.80, 399.80, '', 'ألبان وأجبان'),
    (2, 18, 'هنا لانشون دجاج سادة أو مقل أو ريتون وزن', 239.80, 299.80, '', 'لحوم باردة'),
    (2, 19, 'حلواني لانشون سادة أو ريتون أو مقل وزن', 359.80, 434.80, '', 'لحوم باردة'),
    (2, 20, 'اللحيمي روز بيف وزن', 379.80, 499.80, '', 'لحوم باردة'),
    (2, 21, 'بسطرمة بلدي بالثوم وزن', 599.80, 649.80, '', 'لحوم باردة'),]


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
PACK = {}


def main():
    out = []
    for p, n, name, pr, op, size, cat in CARDS:
        b = BOX[p][n - 1]
        sv, su, ub, ut, up = units(size, pr)
        out.append({
            'id': 'doha-hb-p%02d-%02d' % (p, n), 'store': STORE, 'name': name,
            'price': pr, 'oldPrice': (op if op else None), 'startDate': START, 'endDate': END,
            'dateText': DATE_TEXT, 'endType': 'date', 'category': cat, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'alsoAt': [], 'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p), 'srcBox': list(b), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': NOTE, 'branchNote': '',
            'packCount': PACK.get('doha-hb-p%02d-%02d' % (p, n)),
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    offers = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in out}
    offers = [r for r in offers if r['id'] not in ids] + out
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print('doha rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
