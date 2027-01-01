#!/usr/bin/env python3
"""رنين كاش باك يناير — ص٤٦ (الأهرام ألومنيوم) — ١ إلى ٦ يناير ٢٠٢٧."""
import json, sys

DIR = 'magazines/raneen/january-savings-cashback'
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/january-savings-cashback'
START, END = '2027-01-01', '2027-01-06'
DATETEXT = 'عروض يناير — الأدوات المنزلية — من ١ حتى ٦ يناير ٢٠٢٧ — في جميع فروع رنين'
FLYER = 'عروض يناير — أدوات منزلية'
CAT = 'منزل وأجهزة'

# (box[x,y,w,h], name, size, sizeValue, sizeUnit, packCount, price, old, note)
P46 = [
    ([65.5, 26.5, 33.5, 15.0], 'الأهرام طقم طاجن فرن ألومنيوم كلاسيك ٣ قطع (30/35/40)', '٣ قطع', 3, 'pcs', 3, 1425.0, 1890.0,
     'مقاسات الطباعة: 30/35/40'),
    ([33.0, 26.5, 32.0, 15.0], 'الأهرام طقم الأهرام ماكس ألومنيوم كلاسيك ٣٠ قطعة', '٣٠ قطعة', 30, 'pcs', 30, 9525.0, 12750.0,
     'الطباعة: طقم الأهرام ماكس 30 قطعة، من غير مقاسات مكتوبة'),
    ([0.5, 26.5, 32.0, 15.0], 'الأهرام طقم طاجن فرن ألومنيوم كلاسيك ٣ قطع (25/35/40)', '٣ قطع', 3, 'pcs', 3, 1325.0, 1755.0,
     'مقاسات الطباعة: 25/35/40'),
    ([65.5, 45.8, 33.5, 16.2], 'الأهرام صينية بيتزا ألومنيوم كلاسيك ٣٦', '٣٦ سم', 36, 'cm', 1, 280.0, 387.0,
     'الطباعة: 36 — قطعة واحدة'),
    ([33.0, 45.8, 32.0, 16.2], 'الأهرام طقم حلة ضحي و مفيد ألومنيوم كلاسيك ١٠ قطع (16/18/20/24/28)', '١٠ قطع', 10, 'pcs', 10, 3325.0, 4440.0,
     'مقاسات الطباعة: 16/18/20/24/28'),
    ([0.5, 45.8, 32.0, 16.2], 'الأهرام طقم صينية بيتزا ألومنيوم كلاسيك ٣ قطع (26/30/34)', '٣ قطع', 3, 'pcs', 3, 605.0, 813.0,
     'مقاسات الطباعة: 26/30/34'),
    ([65.5, 60.8, 33.5, 16.2], 'الأهرام قالب كيك مستطيل ألومنيوم كلاسيك مقاس ٣٢', '٣٢ سم', 32, 'cm', 1, 295.0, 408.0,
     'الطباعة: مقاس 32 — قطعة واحدة'),
    ([33.0, 60.8, 32.0, 16.2], 'الأهرام طقم قوالب حلويات ماكس ألومنيوم كلاسيك ٥ قطع (تارت 30 + قلب 30 + قالب مستطيل 27 + تورتة 26 + بريوش 22)',
     '٥ قطع', 5, 'pcs', 5, 1100.0, 1473.0,
     'الطباعة: تارت 30 + قلب 30 + قالب مستطيل 27 + تورتة 26 + بريوش 22'),
    ([0.5, 60.8, 32.0, 16.2], 'الأهرام قالب كيك مستطيل ألومنيوم كلاسيك مقاس ٢٧', '٢٧ سم', 27, 'cm', 1, 250.0, 342.0,
     'الطباعة: مقاس 27 — قطعة واحدة'),
    ([65.5, 77.2, 33.5, 16.0], 'الأهرام قالب تورتة مضخ ألومنيوم كلاسيك ٢٦', '٢٦ سم', 26, 'cm', 1, 220.0, 292.0,
     'الطباعة: 26 — قطعة واحدة'),
    ([33.0, 77.2, 32.0, 16.0], 'الأهرام طقم حلة ضحي و مفيد ألومنيوم كلاسيك ١٦ قطعة (16/30)', '١٦ قطعة', 16, 'pcs', 16, 6655.0, 8900.0,
     'مقاسات الطباعة: 16/30'),
    ([0.5, 77.2, 32.0, 16.0], 'الأهرام صينية فرن ألومنيوم كلاسيك ٢٠', '٢٠ سم', 20, 'cm', 1, 250.0, 312.0,
     'الطباعة: 20 — قطعة واحدة'),
]


def rows():
    out = []
    for i, (box, name, size, sv, su, pack, price, old, note) in enumerate(P46, 1):
        out.append({
            'store': 'رنين', 'name': name, 'price': price, 'oldPrice': old,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
            'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
            'srcPage': DIR + '/p46', 'flyerFile': DIR + '/p46.jpg',
            'srcBox': box, 'pageNo': 46, 'srcWeb': WEB,
            'id': 'raneen-cb1-p46-%02d' % i, 'flyer': FLYER,
            'namePrinted': '', 'printedDiscount': None, 'printedSavings': None,
            'sizeNote': note, 'packCount': pack,
            'sizeValue': float(sv), 'sizeUnit': su,
            'unitBasis': 'قطعة', 'unitType': 'عدد',
            'unitPrice': round(price / (pack if su == 'pcs' else 1), 2),
            'discountCalc': round((old - price) / old * 100, 1),
        })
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
            print(r['id'], r['name'][:60], r['price'], '/', r['oldPrice'], '|', r['size'], '| unit', r['unitPrice'])
