#!/usr/bin/env python3
"""BIM — عروض احتياجات البيت ١٧ حتى ٢٠ ديسمبر ٢٠٢٦ (صفحتان، ٩ صفوف).
المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/home-essentials-offers-17-to-20-december
صف واحد مستبعد: برايفت فوط نسائية (العدد المطبوع غير مقروء بثقة) — يتبعت لـmain، ما ينزلش.
"""
import json

ED = 'home-essentials-offers-17-to-20-december'
SRC = f'bim/{ED}'
WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/home-essentials-offers-17-to-20-december'
DATE_TEXT = 'العرض ساري من الخميس ١٧ ديسمبر حتى الأحد ٢٠ ديسمبر ٢٠٢٦'
START, END = '2026-12-17', '2026-12-20'

def row(page, n, box, name, price, old, cat, size, sv, su, up, basis, utype):
    return {
        'id': f'bim-he17-p{page:02d}-{n:02d}',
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
    row(1, 1, [8, 11, 40, 41], 'جهينة حليب كامل الدسم 1 لتر', 48.95, 52.95, 'ألبان وأجبان', '1 لتر', 1000, 'ml', 48.95, 'لتر', 'حجم'),
    row(1, 2, [50, 11, 45, 41], 'كريستال سمن 1 كجم', 189.95, 201.5, 'زيوت وسمن', '1 كجم', 1000, 'g', 189.95, 'كجم', 'وزن'),
    row(1, 3, [8, 56, 40, 43], 'حلواني لمة بانيه دجاج عادي 1 كجم', 149.95, 199.95, 'مجمدات', '1 كجم', 1000, 'g', 149.95, 'كجم', 'وزن'),
    row(1, 4, [50, 56, 45, 43], 'دومتي جبنة فيتا 500 جم', 47.95, 51.45, 'ألبان وأجبان', '500 جم', 500, 'g', 95.9, 'كجم', 'وزن'),
    row(2, 1, [8, 11, 24, 42], 'اريال مسحوق للغسالات الاوتوماتيك 4 كجم', 278.95, 299.95, 'منظفات المنزل', '4 كجم', 4000, 'g', 69.74, 'كجم', 'وزن'),
    row(2, 2, [34, 11, 28, 42], 'رووم ستار بخور فاخر 10 اعواد', 29.95, 34.95, 'عروض متنوعة', '10 اعواد', 10, 'pcs', 3.0, 'قطعة', 'عدد'),
    row(2, 3, [63, 11, 31, 42], 'دوش صابون للوجة الاجسام 4 ق', 55.95, 57.5, 'العناية الشخصية', '4 ق', 4, 'pcs', 13.99, 'قطعة', 'عدد'),
    row(2, 4, [33, 56, 29, 43], 'جيليت ماكينة حلاقة بلو ثري 3 ق', 119.95, 154.95, 'العناية الشخصية', '3 ق', 3, 'pcs', 39.98, 'قطعة', 'عدد'),
    row(2, 5, [63, 56, 31, 43], 'سباركل شامبو 700 مل', 89.95, 99.95, 'العناية الشخصية', '700 مل', 700, 'ml', 128.5, 'لتر', 'حجم'),
]

if __name__ == '__main__':
    print(json.dumps(rows, ensure_ascii=False, indent=1))
