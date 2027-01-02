#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — عروض متتفوتش (فرع الشيخ زايد) — صفحات ٠٤←… : أطقم مطبخ وسفرة، كارت واحد لكل صفحة.
الكتالوج: ٣←٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement).
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
DIR = 'magazines/raneen/january-exclusive-offers-sheikh-zayed'
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/january-exclusive-offers-sheikh-zayed'
START, END = '2027-01-03', '2027-01-06'
DATE_TEXT = 'عروض يناير — عروض متتفوتش فرع الشيخ زايد · ٣–٦ يناير ٢٠٢٧'
FLYER = 'عروض متتفوتش — فرع الشيخ زايد'
CAT = 'أدوات منزلية'
BOX = [2.0, 6.0, 96.0, 90.0]   # كارت واحد بعرض الصفحة (المنتج + السعر)

# (pageNo, name, price, oldPrice, size, packCount, note)
ROWS = [
    (4, 'أرشيا طقم مشكل تيتانيوم ٢٢ قطعة', 9999.0, 13340.0, '٢٢ قطعة', 22,
     'الطباعة: ٤ حلل (٢٠-٢٨-٢٤-٣٢ سم) + كسرولة ١٦ سم + ووك ٣٢ سم + مقلاية ٢٤ سم + سوتيز + ٢ قطعة توزيع + ٢ ماسك + مريلة + سبونشة + غطاء زجاج + يد بلاكات = ٢٢ قطعة'),
    (5, 'كوركماز طقم ستانلس تركي ١١ قطعة', 9999.0, 12690.0, '١١ قطعة', 11,
     'الطباعة: XL ألفا — ٤ حلل مقاس ١٨-٢٢-٢٦-٣٠ سم + سوتيز ٢٦ سم + مقلاية ٢٤ سم = ١١ قطعة'),
    (6, 'طقم سفرة بورسلين ٦٢ قطعة فيوليت كوريا', 5999.0, 8170.0, '٦٢ قطعة', 62,
     'الطباعة: طقم سفرة ٦٢ قطعة — بورسلين · مستدير · فيوليت كوريا'),
    (7, 'جراندي طقم جرانيت مشكل ١٧ قطعة', 4999.0, 6025.0, '١٧ قطعة', 17,
     'الطباعة: ٥ حلل مقاسات ١٨-٢٠-٢٢-٢٦-٢٨ سم + ٥ مقلاية مقاسات ١٨-٢٢-٢٤-٢٦-٢٨ سم + صينية ٢٦ سم + جريل ٢٨ سم = ١٧ قطعة'),
    (8, 'طقم ميلامين ٣٨ قطعة السفير بريميم أرابيسك أخضر', 3999.0, 5500.0, '٣٨ قطعة', 38,
     'الطباعة: طقم ميلامين ٣٨ قطعة — بريميم أرابيسك · مستدير · أخضر (السفير ميلامين)'),
    (9, 'تروفل طقم مشكل تيفلون ٢٠ قطعة', 2999.0, 5080.0, '٢٠ قطعة', 20,
     'الطباعة: ٤ حلل مقاس ١٦-١٨-٢٠-٢٦ سم + طاجن ٢٥ سم + مقلاية ١٦-٢٢ سم + صينية ٢٤ سم + صينية بيتزا ٢٨ سم + قالب شكل قلب أو قالب تورتة + بريوش ١٤ سم + طقم توزيع ٥ قطع = ٢٠ قطعة'),
    (10, 'الأهرام طقم حلل ألومنيوم ١٠ قطع ويركت كلاسيك ١٦-٢٨ سم', 2999.0, 3935.0, '١٠ قطع', 10,
     'الطباعة: طقم حلل ألومنيوم ١٠ قطع — ويركت · كلاسيك · مقاس (١٦-١٨-٢٠-٢٤-٢٨) سم · غطاء ألومنيوم'),
    (11, 'لومينارك طقم أركوبال إماراتي ٢٦ قطعة سادة', 1199.0, 1805.0, '٢٦ قطعة', 26,
     'الطباعة: طقم أركوبال إماراتي ٢٦ قطعة — سادة (Luminarc)'),
    (12, 'لوتس طقم عشاء بورسلين ١٨ قطعة مستدير كوب ألوان', 999.0, 1433.0, '١٨ قطعة', 18,
     'الطباعة: طقم عشاء بورسلين ١٨ قطعة — مستدير · كوب · ألوان (Lotus Porcelain)'),
]


def norm(t):
    return ''.join(str(t or '').split())


def build():
    out = []
    for (pg, nm, pr, old, sz, pack, note) in ROWS:
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = nm
        r['price'] = float(pr)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = CAT
        r['image'] = ''
        r['size'] = sz
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, pg)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, pg)
        r['srcBox'] = BOX
        r['pageNo'] = pg
        r['srcWeb'] = URL
        r['id'] = 'raneen-zayed-p%02d-01' % pg
        r['flyer'] = FLYER
        r['printedDiscount'] = None
        r['unitPrice'] = None
        r['discountCalc'] = round((old - pr) / old * 100, 1) if old else None
        r['sizeNote'] = note
        r['packCount'] = pack
        r['productKey'] = norm(nm) + '|' + norm(sz)
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    p = os.path.join(HERE, 'offers.json')
    if '--apply' in sys.argv:
        data = json.load(open(p, encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(o.get('id', '')) for o in offers}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            sys.exit('refused: ids already present %s' % clash)
        offers.extend(rows)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open(p, 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(rows), 'total', len(offers))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['packCount'])
