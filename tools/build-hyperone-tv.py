#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر وان — عروض رأس السنة تلفزيونات ١ – ١٠ يناير ٢٠٢٧ (١٢ صفحة)."""
import json, os, sys
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر وان'
DIR = 'magazines/hyper-one/new-year-tv-offers'
START, END = '2027-01-01', '2027-01-10'
DATETEXT = '١ يناير – ١٠ يناير ٢٠٢٧'
SRCWEB = 'https://www.wowdeals.me/eg/hyper-one/catalogs/new-year-tv-offers'
FLYER = 'new-year-tv-offers'
CAT = 'إلكترونيات'

# شبكة الكروت لكل صفحة: (صفوف [(y, h)], أعمدة [(x, w)])
GRID = {
    2: ([(14.5, 25.2), (42.5, 25.2), (71.5, 25.2)], [(3.0, 45.0), (50.5, 45.5)]),
    3: ([(14.2, 38.0), (61.2, 37.2)], [(3.0, 45.0), (50.5, 45.5)]),
}

GIFT = 'مع الشاشة قسيمة شراء ١٥٠٠ جنيه + ريموتين وملحقات'

# كروت مخصصة (مش شبكة): [x, y, w, h]
BOXES = {
    (4, 1): [2.0, 14.0, 96.0, 26.0],
    (4, 2): [2.0, 41.0, 96.0, 25.0],
    (4, 3): [2.0, 68.5, 96.0, 25.5],
    (5, 1): [2.0, 11.5, 96.0, 30.0],
    (5, 2): [2.0, 43.0, 47.0, 27.0],
    (5, 3): [51.0, 43.0, 47.0, 27.0],
    (5, 4): [2.0, 71.8, 47.0, 25.0],
    (5, 5): [51.0, 71.8, 47.0, 25.0],
}

# (page, idx, name, price, old, size, row, col, note)
P68 = [
    (2, 1, 'LG TV NANO 50NU820B6LA.AFU ٥٠ بوصة', 19499, 21499, '٥٠ بوصة', 0, 0,
     'الطباعة: شاشة LG NANO 4K UHD AI 2026 سمارت ٥٠ بوصة — ' + GIFT),
    (2, 2, 'LG TV NANO 43NU820B6LA.AFU ٤٣ بوصة', 17999, 18999, '٤٣ بوصة', 0, 1,
     'الطباعة: شاشة LG NANO 4K UHD AI 2026 سمارت ٤٣ بوصة — ' + GIFT),
    (2, 3, 'LG TV NANO 55NU820B6LA.AFU ٥٥ بوصة', 21499, 23499, '٥٥ بوصة', 1, 0,
     'الطباعة: شاشة LG NANO 4K UHD AI 2026 سمارت ٥٥ بوصة — ' + GIFT),
    (2, 4, 'LG TV NANO 65NU820B6LA.AFU ٦٥ بوصة', 22999, 28299, '٦٥ بوصة', 1, 1,
     'الطباعة: شاشة LG NANO 4K UHD AI 2026 سمارت ٦٥ بوصة — ' + GIFT),
    (2, 5, 'LG TV QNED 55QNED7FB6T.AFU ٥٥ بوصة', 25499, 28499, '٥٥ بوصة', 2, 0,
     'الطباعة: شاشة LG QNED AI 2026 Mini LED ٥٥ بوصة — سطر الموديل مطبوع على الفلاير '
     'LG TV NANO 55QNED7FB6T.AFU (بادئة NANO زيادة) — ' + GIFT),
    (2, 6, 'LG TV QNED 65QNED7FB6T.AFU ٦٥ بوصة', 31599, 34899, '٦٥ بوصة', 2, 1,
     'الطباعة: شاشة LG QNED AI 2026 Mini LED ٦٥ بوصة — ' + GIFT),
    (3, 1, 'LG TV QNED 75QNED7FB6T.AFU ٧٥ بوصة', 47999, 52999, '٧٥ بوصة', 0, 0,
     'الطباعة: شاشة LG QNED AI 2026 Mini LED ٧٥ بوصة — ' + GIFT),
    (3, 2, 'LG TV NANO 75NU820B6LA.AFU ٧٥ بوصة', 34999, 39499, '٧٥ بوصة', 0, 1,
     'الطباعة: شاشة LG NANO 4K UHD AI 2026 سمارت ٧٥ بوصة — ' + GIFT),
    (3, 3, 'LG TV QNED 85QNED7FB6T.AFU ٨٥ بوصة', 67499, 76499, '٨٥ بوصة', 1, 0,
     'الطباعة: شاشة LG QNED AI 2026 Mini LED ٨٥ بوصة — ' + GIFT),
    (3, 4, 'LG TV NANO 85NU820B6LA.AFU ٨٥ بوصة', 63999, 69999, '٨٥ بوصة', 1, 1,
     'الطباعة: شاشة LG NANO 4K UHD AI 2026 سمارت ٨٥ بوصة — ' + GIFT),
    (4, 1, 'LG TV OLED77B66LA.AFU ٧٧ بوصة', 145499, 172499, '٧٧ بوصة', 1, -1,
     'الطباعة: شاشة LG OLED ٧٧ بوصة + شاشة LG QNED ٥٥ بوصة ٢٠٢٥ في نفس الكارت بعلامة + '
     '(الفلاير مش كاتب عليها Free) — سطر الموديل مكتوب LG TV OLED77B66LA.AFU بس'),
    (4, 2, 'LG TV OLED65CS6VA.AFU + LG TV QNED 55QNED72B6T Free ٦٥ بوصة', 94199, 124099, '٦٥ بوصة', 2, -1,
     'الطباعة: باقة شاشة OLED ٦٥ بوصة + شاشة QNED ٥٥ بوصة هدية مجانية — المقاس للشاشة الأساسية'),
    (4, 3, 'LG TV OLED55CS6VA.AFU + LG TV QNED 50QNED72B6T Free ٥٥ بوصة', 76499, 102698, '٥٥ بوصة', 3, -1,
     'الطباعة: باقة شاشة OLED ٥٥ بوصة + شاشة QNED ٥٠ بوصة هدية مجانية — المقاس للشاشة الأساسية'),
    (5, 1, 'LED HAIER H65K85GUX 4K ٦٥ بوصة', 23999, 27499, '٦٥ بوصة', 1, -1,
     'الطباعة: LED HAIER H65K85GUX 4K — AI Picture Quality و Dolby و 2+32G'),
    (5, 2, 'HAIER TV LED H32K70G BASIC ٣٢ بوصة', 5799, 6999, '٣٢ بوصة', 2, -1,
     'الطباعة: HAIER TV LED H32K70G BASIC'),
    (5, 3, 'HAIER TV QLED H43S80GFX ٤٣ بوصة', 13199, 15699, '٤٣ بوصة', 3, -1,
     'الطباعة: HAIER TV QLED H43S80GFX — Google TV و HDR 10 و Dolby'),
    (5, 4, 'HAIER TV LED H50K85GUX ٥٠ بوصة', 17499, 18999, '٥٠ بوصة', 4, -1,
     'الطباعة: HAIER TV LED H50K85GUX'),
    (5, 5, 'HAIER TV LED H55K85GUX ٥٥ بوصة', 18999, 22299, '٥٥ بوصة', 5, -1,
     'الطباعة: HAIER TV LED H55K85GUX — Google TV و AI Picture Quality'),
]


def box_of(page, row, col):
    if (page, row) in BOXES and col == -1:
        return BOXES[(page, row)]
    rows, cols = GRID[page]
    y, h = rows[row]
    x, w = cols[col]
    return [x, y, w, h]


def build():
    out = []
    for (page, idx, nm, pr, old, sz, row, col, note) in P68:
        r = OrderedDict()
        r['store'] = STORE; r['name'] = nm
        r['price'] = float(pr); r['oldPrice'] = float(old)
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATETEXT
        r['endType'] = 'date'; r['category'] = CAT; r['image'] = ''
        r['size'] = sz; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box_of(page, row, col)
        r['pageNo'] = page; r['srcWeb'] = SRCWEB
        r['id'] = 'hyper1-tv-p%02d-%02d' % (page, idx)
        r['flyer'] = FLYER; r['namePrinted'] = ''
        r['printedDiscount'] = None; r['printedSavings'] = None
        r['sizeNote'] = note; r['packCount'] = None
        r['sizeValue'] = None; r['sizeUnit'] = None; r['unitBasis'] = None
        r['unitType'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - pr) * 100.0 / old, 1)
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('hyper1-tv-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['srcBox'])
