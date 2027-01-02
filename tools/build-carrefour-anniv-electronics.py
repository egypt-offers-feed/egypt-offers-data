#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور — «عيد ميلاد كارفور ٢٤ سنة: Electronics & Appliances» (٦٢ صفحة) ١٢ يناير ٢٠٢٧.
الصفحة فيها ٤ أو ٨ كروت: شيب عدد القطع فوق شمال، سعر قديم في مستطيل أحمر وسعر البيع في
مستطيل أصفر، بادج نسبة فوق يمين، والاسم العربي + الإنجليزي يمين السعر.
--apply يضيف الجديد بس (مفيش full replacement)."""
import json, sys

DIR = 'magazines/carrefour/24th-anniversary-electronics-appliances-offers'
WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/24th-anniversary-electronics-appliances-offers'
START, END = '2027-01-01', '2027-01-12'
DATETEXT = 'عروض عيد ميلاد كارفور ٢٤ سنة — من ١ يناير ٢٠٢٧ حتى ١٢ يناير ٢٠٢٧'
FLYER = 'عيد ميلاد كارفور ٢٤ سنة — إلكترونيات وأجهزة منزلية'
CAT = 'إلكترونيات وأجهزة منزلية'

# (page, idx, name, namePrinted, size, pack, price, old, badge, box[x,y,w,h], note)
P = [
 # ص١ — الغلاف وفي آخره ٦ كروت
 (1, 1, 'تليفزيون هاير OLED ٥٥ بوصة', 'تليفزيون كامل / OLED TV 55" — Haier', '٥٥ بوصة', 1,
  17499.0, 33999.0, 48, [1, 49, 32, 22], 'الطباعة: 4K UHD — 120Hz — Google TV — Dolby — موديل H55S80GUX'),
 (1, 2, 'تليفزيون إل جي نانو ٦٥ بوصة', 'تليفزيون فائق الكفاءة / NANO TV 65" — LG', '٦٥ بوصة', 1,
  22999.0, 40999.0, 43, [34, 49, 32, 22], 'الطباعة: 4K UHD — موديل 65NANO8260B6'),
 (1, 3, 'تليفزيون سامسونج ميني ليد ٥٥ بوصة', 'تليفزيون مينى ليد / MINI LED TV 55" — Samsung', '٥٥ بوصة', 1,
  20999.0, 35999.0, 41, [67, 49, 32, 22], 'الطباعة: Mini LED RGB — موديل M70H'),
 (1, 4, 'ميكروويف فريش ٢٥ لتر', 'ميكروويف / Microwave — FRESH', '٢٥ لتر', 1,
  4399.0, 5499.0, 20, [1, 73, 32, 20], 'الطباعة: 25L — 850W — 5 Heating — 2 Years warranty — FRESH'),
 (1, 5, 'غسالة زانوسي ٨ كجم', 'غسالة الملابس / Washing Machine — ZANUSSI', '٨ كجم', 1,
  14999.0, 17900.0, 16, [34, 73, 32, 20], 'الطباعة: 8 KG — 1200RPM — 12 Programmes — Perla Max — ZANUSSI'),
 (1, 6, 'غسالة أطباق بيكو ١٤ فرد', 'غسالة أطباق / Dishwasher — beko', '١٤ فرد', 1,
  17999.0, 19999.0, 10, [67, 73, 32, 20], 'الطباعة: 14 Person — 5 Programmes — 5 Years Warranty — beko'),
]


def row(page, idx, name, printed, size, pack, price, old, badge, box, note):
    return {
        'store': 'كارفور', 'name': name, 'price': price, 'oldPrice': old,
        'startDate': START, 'endDate': END, 'dateText': DATETEXT, 'endType': 'date',
        'category': CAT, 'image': '', 'size': size, 'alsoAt': [],
        'srcPage': '%s/p%02d' % (DIR, page), 'flyerFile': '%s/p%02d.jpg' % (DIR, page),
        'srcBox': box, 'pageNo': page, 'srcWeb': WEB,
        'id': 'carrefour-aae-p%02d-%02d' % (page, idx), 'flyer': FLYER,
        'namePrinted': printed, 'printedDiscount': badge, 'printedSavings': None,
        'sizeNote': note, 'packCount': pack,
        'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
        'unitPrice': None,
        'discountCalc': (round((old - price) / old * 100, 1) if old else None),
    }


def rows():
    return [row(*p) for p in P]


if __name__ == '__main__':
    new = rows()
    if '--apply' in sys.argv:
        data = json.load(open('offers.json', encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(r.get('id', '')) for r in offers}
        fresh = [r for r in new if r['id'] not in have]
        print('skipped', len(new) - len(fresh), 'already present')
        offers.extend(fresh)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open('offers.json', 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(fresh), 'total', len(offers))
    else:
        for r in new:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '| disc', r['discountCalc'], '| badge', r['printedDiscount'])
