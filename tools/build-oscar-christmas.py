#!/usr/bin/env python3
"""عروض كاش باك الكريسماس — أوسكار جراند (٢٦–٢٩ ديسمبر ٢٠٢٦). صفحة واحدة."""
import json, re

STORE = 'أوسكار جراند'
DIR = 'magazines/oscar-grand-stores/christmas-cashback-offers-nasr-city-etapa-mall'
SRC_WEB = 'https://www.wowdeals.me/eg/oscar-grand-stores/catalogs/christmas-cashback-offers-nasr-city-etapa-mall'
START, END = '2026-12-26', '2026-12-29'
DATE_TEXT = '٢٦ ديسمبر ٢٠٢٦ إلى ٢٩ ديسمبر ٢٠٢٦'
NOTE = '١٠٪ خصم على كل المنتجات + كاش باك على تطبيق أوسكار'
AR2LAT = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')

BOX = ([(x, 24, 24, 10) for x in (1, 25, 50, 75)] +
       [(x, 37, 24, 10) for x in (1, 50)] +
       [(x, 50, 24, 10) for x in (1, 25, 50, 75)] +
       [(x, 62, 24, 10) for x in (1, 25, 50, 75)] +
       [(x, 75, 24, 11) for x in (1, 25, 50, 75)])

CARDS = [
    ('مفروم بقري بلدي ١ كجم', 434.95, None, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('أستيك أنتروكوت بقري ١ كجم', 519.95, None, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('موزة بقري بالعظم ١ كجم', 489.95, None, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('رومي كامل ١ كجم', 279.95, None, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('إسكالوب / ستيك سمانة بقري برازيلي ١ كجم', 479.95, None, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('مكعبات لحم بقري برازيلي قليل الدسم ١ كجم', 389.95, None, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('فراولة ١ كجم', 74.95, 84.95, '١ كجم', 'خضار وفاكهة'),
    ('يوسفي بلدي ١ كجم', 34.95, 44.95, '١ كجم', 'خضار وفاكهة'),
    ('ليمون بلدي ١ كجم', 34.95, 44.95, '١ كجم', 'خضار وفاكهة'),
    ('فلفل ألوان ١ كجم', 54.95, 64.45, '١ كجم', 'خضار وفاكهة'),
    ('المراعي حليب طويل الأجل ١ لتر', 54.95, 59.75, '١ لتر', 'ألبان وأجبان'),
    ('دومتي موتزاريلا مبشور ٢٨٠ جم', 94.95, 104.95, '٢٨٠ جم', 'ألبان وأجبان'),
    ('لانشون تيوب تاست ٢٥٠ جم', 66.45, 72.95, '٢٥٠ جم', 'لحوم ودواجن وأسماك'),
    ('جبنة شيدر إيرلندي ٢٥٠ جم', 92.45, 102.45, '٢٥٠ جم', 'ألبان وأجبان'),
    ('منكو هوت دوج بقري ١٢ قطعة ١ كجم', 229.95, 248.95, '١ كجم', 'لحوم ودواجن وأسماك'),
    ('منكو برجر بقري ١٦ قطعة ٨٠٠ جم', 209.95, 223.95, '٨٠٠ جم', 'لحوم ودواجن وأسماك'),
    ('لامير شريحة سلمون مدخن ٢٠٠ جم', 426.95, 430.95, '٢٠٠ جم', 'لحوم ودواجن وأسماك'),
    ('لامير شريحة سلمون مدخن ١٠٠ جم', 229.95, 263.95, '١٠٠ جم', 'لحوم ودواجن وأسماك'),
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
    for i, (name, pr, op, size, cat) in enumerate(CARDS, 1):
        b = BOX[i - 1]
        sv, su, ub, ut, up = units(size, pr)
        out.append({
            'id': 'oscar-xmas-p01-%02d' % i, 'store': STORE, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut, 'unitPrice': up,
            'alsoAt': [], 'srcPage': '%s/p01' % DIR, 'pageNo': 1, 'flyerFile': '%s/p01.jpg' % DIR,
            'srcBox': list(b), 'srcWeb': SRC_WEB, 'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': norm(name) + '|' + norm(size),
            'availabilityNote': NOTE, 'branchNote': '', 'packCount': None,
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
        })
    offers = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in out}
    offers = [r for r in offers if r['id'] not in ids] + out
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
    print('oscar rows', len(out), 'total', len(offers))


if __name__ == '__main__':
    main()
