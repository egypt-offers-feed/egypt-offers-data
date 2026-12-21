#!/usr/bin/env python3
"""تصحيح سعر صفين ليطابق الفلاير الأحدث (أمر main ٢١ ديسمبر ٢:٥٣).

الكارتين في إصدار المفروشات ٢٢–٢٣ ديسمبر بيطبعوا 4,699 و 10,099 بوضوح (زووم ٣x،
مفيش تشويش)، والسعر المشطوب 5,880 و 12,773 زي ما هو في الصفين. الفرق ١٠٠ جنيه عن
الداتا كان قراءة غلط مش تغيير سعر من المتجر.

raneen-frm20-p45: 4599 → 4699 (مصدر الصف بقى كارت ص٢ بليس في الفلاير الجديد)
raneen-frm20-p35: 9999 → 10099 (كارت ص٤ بليس)
"""
import json, os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = 'raneen/furniture-rugs-and-mattress-deals'
DIR = 'magazines/' + SRC
WEB = 'https://www.wowdeals.me/eg/raneen/catalogs/furniture-rugs-and-mattress-deals'
FIX = [
    ('raneen-frm20-p45', 4699.0, 2, [0.5, 50.0, 49.0, 48.5]),
    ('raneen-frm20-p35', 10099.0, 4, [0.5, 50.0, 49.0, 48.5]),
]

path = os.path.join(HERE, 'offers.json')
offers = json.load(open(path, encoding='utf-8'))
by = {o['id']: o for o in offers}
for oid, price, page, box in FIX:
    o = by[oid]
    print('%s: %s -> %s (oldPrice %s)' % (oid, o['price'], price, o['oldPrice']), file=__import__('sys').stderr)
    o['price'] = price
    o['discountCalc'] = round((o['oldPrice'] - price) * 100.0 / o['oldPrice'], 1)
    o['srcPage'] = '%s/p%02d' % (SRC, page)
    o['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
    o['pageNo'] = page
    o['srcBox'] = box
    o['srcWeb'] = WEB
with open(path, 'w', encoding='utf-8') as f:
    f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
