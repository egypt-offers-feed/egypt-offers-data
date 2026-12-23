#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل: christmas-offers — الصفحات ١١ إلى ١٤ (الكتالوج ٢١ صفحة).

المصدر: https://www.wowdeals.me/eg/hyper-eagle/catalogs/christmas-offers
العرض من ١٨/١٢/٢٠٢٦ حتى ٣١/١٢/٢٠٢٦ أو حتى نفاد الكمية.

قرارات:
- الكروت اللي بتطبع أكتر من سعر لنفس الاسم ومقاساتها مش مقروءة على التاج
  (لامي عسل اسود ص١١ · النحلاوية عسل ص١١ · تاف مينتس مشروب كاكاو ص١١ ·
  تارزي شيكولاته ص١١ · إينيس أعشاب ص١١ · فايف مينتس ايس كريم ص١٢ ·
  دريا تونه ص١٢): مفيش صفوف — مفيش تخمين لمقاس مقابل سعر.
- لاتيريا نسكافيه ٢+١ علبة ١٨ ظرف ص١١ مطبوع ٣٤٫٩٩ وص١٠ مطبوع ٤٤٫٩٩:
  مش مضاف صف تاني، محتاج قرار.
- توليدو تونه قطعة واحدة ص١٣: المقاس على التاج مش مقروء → المقاس فاضي.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر إيجل'
SLUG = 'hyper-eagle/christmas-offers'
DIR = 'magazines/' + SLUG
START = '2026-12-18'
END = '2026-12-31'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-eagle/catalogs/christmas-offers'
DT = 'العروض سارية خلال الفترة من ١٨/١٢/٢٠٢٦ حتى ٣١/١٢/٢٠٢٦ أو حتى نفاد الكمية'

# (page, name, size, price, old, category, (col,row), unit)
CARDS = [
    # ---- ص١١ ----
    (11, 'الأحفاد حلاوة', '', 84.99, 100, 'سكر وحلويات', (0, 0), None),
    (11, 'الفردوس عسل أسود', '', 99.99, 120, 'بقالة', (2, 0), None),
    (11, 'إينيس بارلي كافيه ٤٥٠ جم + مج', '٤٥٠ جم', 119.99, 140, 'مشروبات', (1, 1), (450.0, 'g', 'كجم', 'وزن', None)),
    (11, 'إيفان شيكولاته ٥٤٠ جم', '٥٤٠ جم', 74.99, 90, 'سكر وحلويات', (3, 1), (540.0, 'g', 'كجم', 'وزن', None)),
    (11, 'الفالج نسكافيه بلاك ٥٠ ظرف', '٥٠ ظرف', 59.99, 70, 'مشروبات', (0, 2), None),
    (11, 'الفالج نسكافيه ٢+١ علبة ٢٤ ظرف', '٢٤ ظرف', 74.99, 90, 'مشروبات', (1, 2), None),
    (11, 'الفالج نسكافيه ٢+١ علبة ١٨ ظرف', '١٨ ظرف', 49.99, 55, 'مشروبات', (2, 2), None),
    (11, 'إينيس شاي كرك ٤٥ فلتر', '٤٥ فلتر', 99.99, 125, 'مشروبات', (1, 3), None),
    (11, 'مصر كافيه شاي كرك ٤٥ ظرف', '٤٥ ظرف', 84.99, 100, 'مشروبات', (2, 3), None),
    (11, 'الكبوس شاي ناعم ٤٠٠ جم', '٤٠٠ جم', 64.99, 75, 'مشروبات', (3, 3), (400.0, 'g', 'كجم', 'وزن', None)),
    # ---- ص١٢ ----
    (12, 'توليدو فول ٤٠٠ جم × ٣', '٤٠٠ جم × ٣', 39.99, 60, 'بقالة', (0, 0), (400.0, 'g', 'كجم', 'وزن', 3)),
    (12, 'ملاذي فول مدمس ٤٠٠ جم', '٤٠٠ جم', 13.99, 16, 'بقالة', (1, 0), (400.0, 'g', 'كجم', 'وزن', None)),
    (12, 'جاردينو كاتشب حار ٣٢٠ جم', '٣٢٠ جم', 29.99, 35, 'بقالة', (2, 0), (320.0, 'g', 'كجم', 'وزن', None)),
    (12, 'جاردينو كاتشب سكور ٤٠٠ جم', '٤٠٠ جم', 34.99, 40, 'بقالة', (3, 0), (400.0, 'g', 'كجم', 'وزن', None)),
    (12, 'لاتيريا جيلي ١٠٠ جم ٤ أنواع', '١٠٠ جم', 9.99, 15, 'سكر وحلويات', (1, 1), (100.0, 'g', 'كجم', 'وزن', None)),
    (12, 'توليدو تونه مفتتة ١٢٠ جم × ٣', '١٢٠ جم × ٣', 74.99, 90, 'بقالة', (3, 1), (120.0, 'g', 'كجم', 'وزن', 3)),
    # ---- ص١٣ ----
    (13, 'توليدو تونه مفتتة ٤٠ جم', '٤٠ جم', 24.99, 28, 'بقالة', (0, 0), (40.0, 'g', 'كجم', 'وزن', None)),
    (13, 'توليدو تونه قطعة واحدة', '', 69.99, 75, 'بقالة', (1, 0), None),
    (13, 'توليدو كمبوت خوخ ٨٢٠ جم', '٨٢٠ جم', 89.99, 110, 'بقالة', (2, 0), (820.0, 'g', 'كجم', 'وزن', None)),
    (13, 'فايف مينتس سحلب ٥٠ جم', '٥٠ جم', 16.99, 25, 'مشروبات', (0, 1), (50.0, 'g', 'كجم', 'وزن', None)),
    (13, 'فايف مينتس أم علي قشطة مكسرات ٤٠ جم', '٤٠ جم', 31.99, 50, 'سكر وحلويات', (1, 1), (40.0, 'g', 'كجم', 'وزن', None)),
    (13, 'فايف مينتس بسبوسة ٣٠٠ جم', '٣٠٠ جم', 18.50, 23, 'سكر وحلويات', (2, 1), (300.0, 'g', 'كجم', 'وزن', None)),
    # ---- ص١٤ ----
    (14, 'شيف ماما بسكوت ٣٥٠ جم', '٣٥٠ جم', 24.99, 30, 'سكر وحلويات', (0, 0), (350.0, 'g', 'كجم', 'وزن', None)),
    (14, 'فوكس شيبسي ٣ قطع', '٣ قطع', 9.99, 15, 'بقالة', (1, 0), (3.0, 'pcs', 'قطعة', 'عدد', 3)),
]

GRID = {11: (4, 4), 12: (4, 2), 13: (3, 2), 14: (2, 1)}


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out, seen = [], {}
    for page, name, size, price, old, cat, cell, u in CARDS:
        cols, rows = GRID[page]
        w, h = round(100.0 / cols, 1), round(100.0 / rows, 1)
        box = [round(cell[0] * w, 1), round(cell[1] * h, 1), w, h]
        n = seen.get(page, 0) + 1
        seen[page] = n
        row = {
            'id': 'hyper-eagle-5a81b-p%02d-%02d' % (page, n),
            'store': STORE,
            'name': name,
            'price': float(price),
            'oldPrice': float(old),
            'startDate': START,
            'endDate': END,
            'dateText': DT,
            'endType': 'date',
            'category': cat,
            'image': '',
            'size': size,
            'sizeValue': u[0] if u else None,
            'sizeUnit': u[1] if u else None,
            'unitBasis': u[2] if u else None,
            'unitType': u[3] if u else None,
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml')
                          else (round(price / u[0], 2) if u else None)),
            'packCount': u[4] if u else None,
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page),
            'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page),
            'srcBox': box,
            'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية',
            'productKey': pkey(name, size),
        }
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash)
            sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['srcBox'], r['name'], r['price'], r['oldPrice'], r['sizeValue'], r['unitPrice'])
