#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""العثيم «عروض ٢١ ديسمبر – ٢ يناير» ص٢٥ — صفحة «أقوى العروض» (هالي + شير).
الكارت اللي بسعر مطبوع = صف. الصفحة فيها ١٢ كارت، وكارت أكياس النفايات فيه مقاسين → صفين.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'abdullah-alothaim-markets/new-year-21-december-2-january'
WEB = 'https://3orood.info/%d8%b9%d8%b1%d9%88%d8%b6-%d8%a7%d9%84%d8%b9%d8%ab%d9%8a%d9%85-%d9%85%d8%b5%d8%b1-%d8%a7%d9%84%d9%8a%d9%88%d9%85-21-%d8%af%d9%8a%d8%b3%d9%85%d8%a8%d8%b1-2-%d9%8a%d9%86%d8%a7%d9%8a%d8%b1-2027/'
START, END = '2026-12-21', '2027-01-02'
DATETEXT = 'عروض رأس السنة — من ٢١ ديسمبر ٢٠٢٦ إلى ٢ يناير ٢٠٢٧'
PAGE = 25

AR = '٠١٢٣٤٥٦٧٨٩'


def nkey(t):
    t = ''.join(str(AR.index(c)) if c in AR else c for c in t)
    for ch in (' ', '\u060c', ',', '\u00d7', '*', '/', '-', '\u0640', ':', '\u061b'):
        t = t.replace(ch, '')
    return t


def row(n, name, price, old, size, sv, su, ub, ut, up, cat, box,
        printedDiscount=None, packCount=None, packSize=None, packUnit=None, sizeNote=None):
    r = {
        'id': 'othaim-ny21-p%02d-%02d' % (PAGE, n),
        'store': 'العثيم',
        'name': name,
        'price': price,
        'oldPrice': old,
        'startDate': START,
        'endDate': END,
        'dateText': DATETEXT,
        'endType': 'date',
        'category': cat,
        'image': '',
        'size': size,
        'alsoAt': [],
        'srcPage': '%s/p%02d' % (SLUG, PAGE),
        'flyerFile': 'magazines/%s/p%02d.jpg' % (SLUG, PAGE),
        'srcBox': box,
        'pageNo': PAGE,
        'srcWeb': WEB,
        'sizeValue': sv,
        'sizeUnit': su,
        'unitBasis': ub,
        'unitType': ut,
        'unitPrice': up,
        'printedDiscount': printedDiscount,
        'packCount': packCount,
        'packSize': packSize,
        'packUnit': packUnit,
        'sizeNote': sizeNote,
        'productKey': nkey(name) + '|' + nkey(size),
    }
    if up is None:
        r['no_unit'] = True
    if old and old > price:
        r['discountCalc'] = round((old - price) * 100.0 / old, 1)
    return r


ROWS = [
    # هالي — الصف الأول
    row(1, 'هالي فاصوليا بيضاء ٥٠٠ جرام', 39.95, 42.0, '٥٠٠ جرام', 500.0, 'g', 'كجم', 'وزن', 79.90, 'بقالة', [2, 6, 35, 12]),
    row(2, 'هالي فول مدنس ٥٠٠ جرام', 19.95, 22.0, '٥٠٠ جرام', 500.0, 'g', 'كجم', 'وزن', 39.90, 'بقالة', [61, 6, 38, 12]),
    # هالي — الصف الثاني
    row(3, 'هالي عدس بجبة ٥٠٠ جرام', 24.95, 28.0, '٥٠٠ جرام', 500.0, 'g', 'كجم', 'وزن', 49.90, 'بقالة', [2, 18, 35, 12], printedDiscount=10),
    row(4, 'هالي ذرة فشار ٥٠٠ جرام', 29.95, 33.0, '٥٠٠ جرام', 500.0, 'g', 'كجم', 'وزن', 59.90, 'بقالة', [61, 18, 38, 12]),
    # هالي — الصف الثالث
    row(5, 'هالي عدس أصفر ٥٠٠ جرام', 29.95, 32.0, '٥٠٠ جرام', 500.0, 'g', 'كجم', 'وزن', 59.90, 'بقالة', [2, 30, 35, 13]),
    row(6, 'هالي لوبيا ٥٠٠ جرام', 34.95, 37.0, '٥٠٠ جرام', 500.0, 'g', 'كجم', 'وزن', 69.90, 'بقالة', [61, 30, 38, 13]),
    # شير — الصف الأول
    row(7, 'شير هاندواش انواع ٥٠٠ مل', 39.95, 47.0, '٥٠٠ مل', 500.0, 'ml', 'لتر', 'حجم', 79.90, 'العناية الشخصية', [2, 57, 33, 22], printedDiscount=15),
    row(8, 'شير شاور جيل ١ كجم', 59.95, 70.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 59.95, 'العناية الشخصية', [35, 57, 29, 22], printedDiscount=14),
    row(9, 'شير معطر متعدد الأغراض انواع ١ كجم', 64.95, 75.0, '١ كجم', 1000.0, 'g', 'كجم', 'وزن', 64.95, 'منظفات', [64, 57, 35, 22], printedDiscount=13),
    # شير — الصف الثاني
    row(10, 'شير اكياس نفايات ٧٠٠×٩٠ سم', 49.95, 60.0, '٧٠٠×٩٠ سم', None, None, None, None, None, 'منظفات', [2, 79, 33, 18],
        printedDiscount=16, sizeNote='متوفر ١ كجم / ٢ كجم'),
    row(11, 'شير اكياس نفايات ٦٠٠×٧٠ سم', 49.95, 60.0, '٦٠٠×٧٠ سم', None, None, None, None, None, 'منظفات', [2, 79, 33, 18],
        printedDiscount=16, sizeNote='متوفر ١ كجم / ٢ كجم'),
    row(12, 'شير مفرش سفرة ٩٠×١١٠ سم ٣٥ كيس', 54.95, 60.0, '٩٠×١١٠ سم × ٣٥', None, None, 'قطعة', 'عدد', 1.57, 'مناديل وورقيات', [35, 79, 29, 18],
        packCount=35, packUnit='كيس'),
    row(13, 'شير مطهر ٧٠٠ مل ٢ قطعة', 112.95, 125.0, '٧٠٠ مل × ٢', 1400.0, 'ml', 'لتر', 'حجم', 80.68, 'منظفات', [64, 79, 35, 18],
        printedDiscount=10, packCount=2, packSize=700, packUnit='مل'),
]

if __name__ == '__main__':
    if '--apply' in sys.argv:
        p = os.path.join(ROOT, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {o.get('id') for o in data}
        added = 0
        for r in ROWS:
            if r['id'] in have:
                continue
            data.append(r)
            added += 1
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('added', added, 'total', len(data))
    else:
        for r in ROWS:
            print(json.dumps(r, ensure_ascii=False))
