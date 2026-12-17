#!/usr/bin/env python3
"""BIM — عرض تلات تيام / نهاية الأسبوع ١٧ حتى ١٩ ديسمبر ٢٠٢٦ (١٠ صفحات).
المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/three-day-weekend-offers-17-to-19-december
الصفحة ١ مفرّغة بالكامل (٧ صفوف). الصفحات ٢–١٠ لسه.
"""
import json

ED = 'three-day-weekend-offers-17-to-19-december'
SRC = f'bim/{ED}'
WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/three-day-weekend-offers-17-to-19-december'
DATE_TEXT = 'عرض تلات تيام — عرض نهاية الأسبوع، ابتداءً من الخميس ١٧ ديسمبر وحتى ١٩ ديسمبر ٢٠٢٦'
START, END = '2026-12-17', '2026-12-19'

def row(page, n, box, name, price, old, cat, size, sv, su, up, basis, utype):
    return {
        'id': f'bim-3d17-p{page:02d}-{n:02d}',
        'store': 'بيم',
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
        'flyerFile': f'magazines/bim/{ED}/p{page:02d}.jpg',
        'pageNo': page,
        'srcWeb': WEB,
        'sizeValue': sv,
        'sizeUnit': su,
        'unitPrice': up,
        'unitBasis': basis,
        'unitType': utype,
    }

rows = [
    row(1, 1, [4, 10, 45, 31], 'تايد مسحوق غسيل اتوماتيك 4 كجم', 259.95, 279.95, 'منظفات المنزل', '4 كجم', 4000, 'g', 64.99, 'كجم', 'وزن'),
    row(1, 2, [52, 10, 45, 31], 'تايد جل غسيل اتوماتيك 3 لتر', 249.95, 264.95, 'منظفات المنزل', '3 لتر', 3000, 'ml', 83.32, 'لتر', 'حجم'),
    row(1, 3, [4, 46, 24, 30], 'بيل ماتيك مسحوق غسيل يدوي 2 كجم', 89.95, 99.95, 'منظفات المنزل', '2 كجم', 2000, 'g', 44.98, 'كجم', 'وزن'),
    row(1, 4, [30, 46, 26, 30], 'كلوريل كلور 4 لتر', 79.95, 84.95, 'منظفات المنزل', '4 لتر', 4000, 'ml', 19.99, 'لتر', 'حجم'),
    row(1, 5, [52, 46, 45, 30], 'جومدال مزيل بقع للملابس الالوان 900 مل', 44.95, 49.95, 'منظفات المنزل', '900 مل', 900, 'ml', 49.94, 'لتر', 'حجم'),
    row(1, 6, [4, 74, 45, 24], 'داوني منعم ملابس 1 لتر', 109.75, 118.45, 'منظفات المنزل', '1 لتر', 1000, 'ml', 109.75, 'لتر', 'حجم'),
    row(1, 7, [52, 74, 45, 24], 'ديستو منظف أطباق 4 لتر', 99.95, 114.95, 'منظفات المنزل', '4 لتر', 4000, 'ml', 24.99, 'لتر', 'حجم'),
]

if __name__ == '__main__':
    print(json.dumps(rows, ensure_ascii=False, indent=1))
