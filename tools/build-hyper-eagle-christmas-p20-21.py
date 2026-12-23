#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر إيجل: christmas-offers — الصفحتان ٢٠ و٢١ (مناديل ومنظفات وحفاضات).

قرارات:
- ص٢٠ الكارت التاني «سافير فنبك»: الاسم على الكارت مش مقروء → مفيش صف.
- ص٢١ «مزيكا مناديل» (اسم مش مقروء) و«بيبي ليدو» (٣ أسعار بمقاسات مش مقروءة) →
  مفيش صفوف.
- كروت المناديل: العدد المطبوع مش مقروء → الاسم بالمقاس الواضح («٣ قطع»/«٦ رول»).
- «هابي داي» و«سانيتا هابي دريمز»: الحفاضات بعدد غير مقروء → المقاس المطبوع بس.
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

CARDS = [
    # ---- ص٢٠ ----
    (20, 'سانيتا دريمز مناديل ٣ قطع', '٣ قطع', 68.99, 75, 'مناديل وورقيات', (0, 0), (3.0, 'pcs', 'قطعة', 'عدد', 3)),
    # ---- ص٢١ ----
    (21, 'فاين مناديل توليت ٦ رول', '٦ رول', 54.99, 60, 'مناديل وورقيات', (0, 0), (6.0, 'pcs', 'قطعة', 'عدد', 6)),
    (21, 'فاين ديل مناديل ٣ قطع', '٣ قطع', 61.99, 70, 'مناديل وورقيات', (1, 0), (3.0, 'pcs', 'قطعة', 'عدد', 3)),
    (21, 'سواقي مناديل ٣ قطع', '٣ قطع', 61.99, 75, 'مناديل وورقيات', (3, 0), (3.0, 'pcs', 'قطعة', 'عدد', 3)),
    (21, 'بيل ٥ لتر + جينرال ٥٠٠ مل', '', 129.99, 150, 'منظفات', (0, 1), None),
    (21, 'دريج مجموعة غسالات أطباق + ملح + مساعد الشطف', '', 249.99, 275, 'منظفات', (1, 1), None),
    (21, 'دريج جل أوتوماتيك ٣ لتر + سائل تنظيف هدية', '٣ لتر', 189.99, 200, 'منظفات', (2, 1), (3000.0, 'ml', 'لتر', 'حجم', None)),
    (21, 'ماديرا مطهر ومعقم', '', 64.99, 80, 'منظفات', (3, 1), None),
    (21, 'أورفا مسحوق أوتوماتيك ٩ كجم + جل أسود ٩٠٠ مل', '٩ كجم', 384.99, 415, 'منظفات', (0, 2), (9000.0, 'g', 'كجم', 'وزن', None)),
    (21, 'هابي داي حفاضات مقاس ١', 'مقاس ١', 254.99, 270, 'حاجات الأطفال', (1, 2), None),
    (21, 'هابي داي حفاضات مقاس ٣', 'مقاس ٣', 289.99, 320, 'حاجات الأطفال', (1, 2), None),
    (21, 'هابي داي حفاضات مقاس ٥', 'مقاس ٥', 329.99, 350, 'حاجات الأطفال', (1, 2), None),
    (21, 'سانيتا هابي دريمز حفاضات مقاس ٤', 'مقاس ٤', 184.99, 205, 'حاجات الأطفال', (3, 2), None),
]

GRID = {20: (1, 2), 21: (4, 3)}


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
        out.append({
            'id': 'hyper-eagle-5a81b-p%02d-%02d' % (page, n),
            'store': STORE, 'name': name, 'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DT, 'endType': 'date',
            'category': cat, 'image': '', 'size': size,
            'sizeValue': u[0] if u else None, 'sizeUnit': u[1] if u else None,
            'unitBasis': u[2] if u else None, 'unitType': u[3] if u else None,
            'unitPrice': (round(price * 1000.0 / u[0], 2) if u and u[1] in ('g', 'ml')
                          else (round(price / u[0], 2) if u else None)),
            'packCount': u[4] if u else None, 'alsoAt': [],
            'srcPage': '%s/p%02d' % (SLUG, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': box, 'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'discountCalc': round((old - price) * 100.0 / old, 1) if old else None,
            'availabilityNote': 'حتى نفاد الكمية', 'productKey': pkey(name, size),
        })
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(rows), len(data)))
    else:
        print('dry run: %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['srcBox'], r['name'], r['price'], r['size'], r['unitPrice'])
