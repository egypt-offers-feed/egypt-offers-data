#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٤٢ (تروفال أطقم) وص٤٣ (تروفال قطع) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, re, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأدوات المنزلية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أدوات منزلية'
CAT = 'منزل وأجهزة'

# (page, idx, name, size, sizeValue, packCount, price, old, box[x,y,w,h])
P42 = [
    (1, 'تروفال داياموند برو طقم ٩ ق', '٩ قطع', 9, 9, 2759.0, 3249.0, [3.5, 23.5, 46.6, 22.6]),
    (2, 'تروفال ميلانو طقم ١٠ ق', '١٠ قطع', 10, 10, 2439.0, 2849.0, [51.0, 23.5, 46.6, 22.6]),
    (3, 'تروفال جولد طقم ٩ ق', '٩ قطع', 9, 9, 3449.0, 4139.0, [3.5, 46.9, 46.6, 22.6]),
    (4, 'تروفال بريميم طقم ١٠ ق', '١٠ قطع', 10, 10, 4099.0, 4799.0, [51.0, 46.9, 46.6, 22.6]),
    (5, 'تروفال طقم ٢٠ ق', '٢٠ قطعة', 20, 20, 3999.0, 4799.0, [3.5, 70.3, 46.6, 15.5]),
    (6, 'تروفال طقم ١٢ ق', '١٢ قطعة', 12, 12, 2479.0, 2975.0, [51.0, 70.3, 46.6, 15.5]),
]

COLS43 = [(1.41, 23.65), (26.0, 23.6), (50.5, 23.6), (74.9, 23.6)]
ROWS43 = [(26.7, 13.7), (41.5, 13.7), (55.9, 13.5), (69.9, 13.7)]
# (name, size, sizeValue, packCount, price, old) in reading order (row-major, RTL: right→left)
CARDS43 = [
    ('تروفال داياموند برو طاجن ٣ ق', '٣ قطع', 3, 3, 1649.0, 1999.0),
    ('تروفال داياموند برو مقلاية ٣ ق', '٣ قطع', 3, 3, 1349.0, 1699.0),
    ('تروفال داياموند برو طقم صينية ٣ ق', '٣ قطع', 3, 3, 1649.0, 1999.0),
    ('تروفال داياموند برو شواية', '', None, None, 599.0, 799.0),
    ('تروفال بريميم مقلاية ٢ ق', '٢ قطع', 2, 2, 755.0, 909.0),
    ('تروفال بريميم مقلاية ٣ ق', '٣ قطع', 3, 3, 1169.0, 1369.0),
    ('تروفال بريميم صينية ٢ ق', '٢ قطع', 2, 2, 1049.0, 1259.0),
    ('تروفال بريميم طاجن ٢ ق', '٢ قطع', 2, 2, 1799.0, 2159.0),
    ('تروفال جولد مقلاية ٣ ق', '٣ قطع', 3, 3, 1139.0, 1369.0),
    ('تروفال جولد طقم صينية ٢ ق', '٢ قطع', 2, 2, 899.0, 1079.0),
    ('تروفال جولد طاجن ٢ ق', '٢ قطع', 2, 2, 939.0, 1129.0),
    ('تروفال جولد مقلاية ٢ ق', '٢ قطع', 2, 2, 899.0, 1079.0),
    ('تروفال طقم مقلاية ٢ ق', '٢ قطع', 2, 2, 755.0, 889.0),
    ('تروفال مقلاية كريب', '', None, None, 375.0, 439.0),
    ('تروفال طقم طاجن ٢ ق', '٢ قطع', 2, 2, 949.0, 1139.0),
    ('تروفال طقم صينية بيتزا ٣ ق', '٣ قطع', 3, 3, 629.0, 739.0),
]


def row(pid, page, name, size, sv, pack, price, old, box, note):
    r = {
        'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': DIR + '/p%02d' % page, 'flyerFile': DIR + '/p%02d.jpg' % page,
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB, 'id': pid, 'flyer': FLYER,
        'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': (float(sv) if sv is not None else None),
        'sizeUnit': ('pcs' if sv is not None else None),
        'unitBasis': ('قطعة' if sv is not None else None),
        'unitType': ('عدد' if sv is not None else None),
        'unitPrice': (round(price / sv, 2) if sv else None),
        'discountCalc': (round((old - price) / old * 100, 1) if old else None),
    }
    return r


def rows():
    out = []
    for idx, name, size, sv, pack, price, old, box in P42:
        note = 'الطباعة: %s — ترويسة الكارت: Trueval' % name
        out.append(row('raneen-cb1-p42-%02d' % idx, 42, name, size, sv, pack, price, old, box, note))
    for i, (name, size, sv, pack, price, old) in enumerate(CARDS43, 1):
        c = (i - 1) % 4
        r = (i - 1) // 4
        x, w = COLS43[c]
        y, h = ROWS43[r]
        if sv is None:
            note = ('الطباعة: %s — الكارت مطبوع عليه قطر من غير عدد قطع، فالمقاس فاضي وسعر الوحدة فاضي' % name)
        else:
            note = 'الطباعة: %s — ترويسة الكارت: Trueval' % name
        out.append(row('raneen-cb1-p43-%02d' % i, 43, name, size, sv, pack, price, old,
                       [x, y, w, h], note))
    return out


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        have = {r['id'] for r in data}
        for r in new:
            assert r['id'] not in have, r['id']
        data.extend(new)
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(new), 'total', len(data))
    else:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| size', r['size'],
                  '| unit', r['unitPrice'], '| disc', r['discountCalc'])
