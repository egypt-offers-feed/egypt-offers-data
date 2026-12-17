#!/usr/bin/env python3
"""كازيون — عرض اليوم الواحد ١٧ ديسمبر ٢٠٢٦ (٤ صفحات، كل صفحة منتج واحد).
المصدر: https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer-17-december
الأسعار والأحجام مقروءة من الصفحة نفسها؛ كل صفحة: منتج + سعر + كابشن مطبوع.
"""
import json

ED = 'one-day-offer-17-december'
SRC = f'kazyon/{ED}'
WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/one-day-offer-17-december'
DATE_TEXT = 'العرض ساري يوم الخميس ١٧ ديسمبر فقط وحتى نفاد الكمية "الكمية محدودة"'
START = END = '2026-12-17'

def row(page, box, name, price, old, cat, size, sv, su, up, basis, utype, pack=None, ppp=None):
    r = {
        'id': f'kazyon-od17-p{page:02d}-01',
        'store': 'كازيون',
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
        'flyerFile': f'magazines/kazyon/{ED}/p{page:02d}.jpg',
        'pageNo': page,
        'srcWeb': WEB,
        'promoNote': 'العرض ساري حتى نفاد الكمية.',
        'sizeValue': sv,
        'sizeUnit': su,
        'unitPrice': up,
        'unitBasis': basis,
        'unitType': utype,
    }
    if pack is not None:
        r['packCount'] = pack
    if ppp is not None:
        r['pricePerPiece'] = ppp
    return r

rows = [
    row(1, [7, 25, 90, 59], 'شهد بانيه دجاج عادي 1 ك', 209.95, 279.95, 'مجمدات',
        '1 ك', 1000, 'g', 209.95, 'كجم', 'وزن'),
    row(2, [7, 38, 90, 50], 'نسكافيه كلاسيك عبوة التوفير 200 جم', 249.95, 264.95, 'مشروبات',
        '200 جم', 200, 'g', 1249.75, 'كجم', 'وزن'),
    row(3, [7, 42, 90, 42], 'بابيا مناديل سحب 3 طبقات 500 × 6 ق', 169.95, 199.95, 'مناديل وورقيات',
        '500 × 6 ق', 3000, 'pcs', 0.06, 'قطعة', 'عدد', pack=6, ppp=0.06),
    row(4, [7, 42, 90, 42], 'اوكسي مسحوق أوتوماتيك 4 كجم + 2 كجم', 347.95, 379.95, 'منظفات المنزل',
        '4 كجم + 2 كجم', 6000, 'g', 57.99, 'كجم', 'وزن'),
]

if __name__ == '__main__':
    print(json.dumps(rows, ensure_ascii=False, indent=1))
