#!/usr/bin/env python3
"""هايبر بنده — عروض نهاية الأسبوع ١٧ حتى ١٩ ديسمبر ٢٠٢٦ (١٧ صفحة).
المصدر: https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-17-to-19-december
"""
import json

ED = 'weekend-offers-17-to-19-december'
SRC = f'hyper-panda/{ED}'
WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/weekend-offers-17-to-19-december'
DATE_TEXT = 'العروض سارية من ١٧ ديسمبر ٢٠٢٦ وحتى ١٩ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية'
START, END = '2026-12-17', '2026-12-19'

def row(page, n, box, name, price, old, cat, size, sv, su, up, basis, utype):
    return {
        'id': f'panda-we17-p{page:02d}-{n:02d}',
        'store': 'هايبر بنده',
        'name': name,
        'price': price,
        'oldPrice': old,
        'startDate': START,
        'endDate': END,
        'dateText': DATE_TEXT,
        'category': cat,
        'size': size,
        'image': '',
        'alsoAt': [],
        'srcPage': f'{SRC}/p{page:02d}',
        'srcBox': box,
        'flyerFile': f'magazines/{SRC}/p{page:02d}.jpg',
        'pageNo': page,
        'srcWeb': WEB,
        'sizeValue': sv,
        'sizeUnit': su,
        'unitPrice': up,
        'unitBasis': basis,
        'unitType': utype,
    }

KG = ('١ كجم', 1000, 'g', 'كجم', 'وزن')

def kg(page, n, box, name, price, old, cat):
    size, sv, su, basis, utype = KG
    return row(page, n, box, name, price, old, cat, size, sv, su, price, basis, utype)

rows = [
    # ---- صفحة ٢ ----
    kg(2, 1, [4, 24, 49, 29], 'أوراك دجاج احجم', 99.95, 109.95, 'لحوم ودواجن وأسماك'),
    kg(2, 2, [53, 24, 42, 29], 'صدور بانيه دجاج احجم', 199.95, 229.95, 'لحوم ودواجن وأسماك'),
    kg(2, 3, [4, 55, 31, 34], 'شيش دجاج احجم', 169.95, 199.95, 'لحوم ودواجن وأسماك'),
    kg(2, 4, [35, 55, 29, 34], 'اجنحه دجاج احجم', 59.95, 73.95, 'لحوم ودواجن وأسماك'),
    kg(2, 5, [64, 55, 31, 34], 'دبوس دجاج احجم', 119.95, 129.95, 'لحوم ودواجن وأسماك'),    # ---- صفحة ٣ ----
    kg(3, 1, [4, 25, 45, 65], 'كندوز لحم كتف احجم', 349.95, 429.95, 'لحوم ودواجن وأسماك'),
    kg(3, 2, [52, 25, 42, 29], 'كندوز وش فخده احجم', 449.95, 549.95, 'لحوم ودواجن وأسماك'),
    kg(3, 3, [52, 55, 42, 35], 'كندوز موزه بلدى احجم', 399.95, 544.95, 'لحوم ودواجن وأسماك'),    # ---- صفحة ٤ ----
    kg(4, 1, [6, 24, 42, 65], 'كندوز مكعبات قليل الدسم احجم', 399.95, 489.95, 'لحوم ودواجن وأسماك'),
    kg(4, 2, [52, 24, 42, 30], 'كندوز لحم مفروم احجم', 349.95, 449.95, 'لحوم ودواجن وأسماك'),
    kg(4, 3, [52, 57, 42, 33], 'كندوز مكعبات بقري للخضار احجم', 339.95, 424.95, 'لحوم ودواجن وأسماك'),    # ---- صفحة ٥ ----
    kg(5, 1, [5, 24, 88, 63], 'جمبري قشر وسط ٦٠/٧٠ احجم', 399.95, 699.95, 'لحوم ودواجن وأسماك'),    # ---- صفحة ٦ ----
    row(6, 1, [5, 24, 44, 31], 'يوبوليس جيل زيرو ١٠٠ جرام انواع', 29.95, 50.95, 'ألبان وأجبان', '١٠٠ جرام', 100, 'g', 299.5, 'كجم', 'وزن'),
    row(6, 2, [52, 24, 42, 31], 'يوبوليس جينة كريمة بالطماطم المجففة ٢٥٠ جم', 69.95, 118.95, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 279.8, 'كجم', 'وزن'),
    row(6, 3, [5, 57, 30, 30], 'جبنة رومى وسط ٢٥٠ جم', 82.5, 92.5, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 330.0, 'كجم', 'وزن'),
    row(6, 4, [36, 57, 28, 30], 'بيروتو شيدر احمر ايرلندى ٢٥٠ جم', 112.5, 141.5, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 450.0, 'كجم', 'وزن'),
    row(6, 5, [65, 57, 29, 30], 'فريكو جبنة ايدام ٢٥٠ جم', 149.95, 187.5, 'ألبان وأجبان', '٢٥٠ جم', 250, 'g', 599.8, 'كجم', 'وزن'),
]

if __name__ == '__main__':
    data = json.load(open('offers.json', encoding='utf-8'))
    ids = {r['id'] for r in rows}
    out = [r for r in data if r['id'] not in ids] + rows
    out.sort(key=lambda r: (r.get('store', ''), r.get('id', '')))
    open('offers.json', 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    print('total', len(out), 'rows_in_builder', len(rows))
