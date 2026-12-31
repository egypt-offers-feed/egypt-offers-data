#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رويال هاوس — Weekend Offers (٣١ ديسمبر ٢٠٢٦ ← ٩ يناير ٢٠٢٧) — ٣٧ صفحة، كارت واحد لكل صفحة."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رويال هاوس'
SLUG = 'royal-house-supermarket/weekend-offers-1'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/royal-house-supermarket/catalogs/weekend-offers-1'
START, END = '2026-12-31', '2027-01-09'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٩ يناير ٢٠٢٧'
F = [12.4, 11.4, 75.1, 79.6]
L = [12.4, 11.4, 37.5, 79.6]
R = [50.0, 11.4, 37.5, 79.6]
SW = 'سكر وحلويات'; GRO = 'بقالة'; DRINK = 'مشروبات'; DAIRY = 'ألبان وأجبان'
OIL = 'زيوت وسمن'; TIS = 'مناديل وورقيات'; CARE = 'العناية الشخصية'; HOME = 'منزل وأجهزة'

def strips(n, x0, w, y, h):
    return [[x0 + w * i, y, w, h] for i in range(n)]

P = [
 (2, [(F, 'فيريرو روشيه ٢٤ قطعة ٣٠٠ جم', 579.00, 679.00, SW, None)]),
 (3, [(R, 'فيريرو روشيه شوكولاتة ١٦ قطعة ٢٠٠ جم', 337.75, 409.75, SW, None),
      (L, 'فيريرو روشيه شوكولاتة ٣ قطع ٣٧.٥ جم', 64.25, 74.25, SW, 3)]),
 (4, [(F, 'أبو عوف سوداني شوكولاتة/إم آند إم ٢٥٠ جم', 70.00, 87.50, SW, None)]),
 (5, [(F, 'أبو عوف مكسرات مشكلة ٢٧٥ جم', 320.00, 365.00, GRO, None)]),
 (6, [(F, 'رويال كاجو محمص مملح ٩٠ جم', 98.75, 120.00, GRO, None)]),
 (7, [(F, 'أبو عوف توستينو مقرمشات جبنة/كاتشب ٢٥٠ جم', 22.50, 30.00, GRO, None)]),
 (8, [(F, 'كوكاكولا بلاصتيك ١.٤٥ لتر', 35.00, 39.50, DRINK, None)]),
 (9, [(b, 'مشروب غازي ' + f + ' ٣٠٠ مل', 11.00, 12.75, DRINK, None) for b, f in zip(
      strips(6, 18.0, 10.0, 18.0, 45.0),
      ['كوكاكولا زيرو', 'فانتا برتقال', 'كوكاكولا', 'سبرايت', 'فانتا تفاح', 'فانتا ليمون'])]),
 (10, [(F, 'RedBull جولد ٢٥٠ مل', 100.00, 148.45, DRINK, None)]),
 (11, [(b, 'M cola ' + f + ' ٢٥٠ مل', 11.75, 15.00, DRINK, None) for b, f in zip(
      strips(7, 22.0, 8.0, 34.0, 32.0),
      ['كولا', 'برتقال', 'كولا دايت', 'رمان', 'تفاح', 'ليمون', 'ليمون بالنعناع'])]),
 (12, [(b, 'GORILLA ألتميت مشروب طاقة ' + f + ' ٥٠٠ مل', 30.25, 39.75, DRINK, None) for b, f in zip(
      strips(3, 22.0, 18.0, 32.0, 38.0), ['مانجو', 'بطيخ', 'شعير'])]),
 (13, [(F, 'تورابيكا (كابتشينو - قهوة إسبريسو - كابتشينو بدون سكر) ٢٠ ظرف', 376.00, 447.00, GRO, 20)]),
 (14, [(L, 'لافازا كبسولات كريما جوستو ١٠ كبسولات', 235.00, 284.95, GRO, 10),
       (R, 'لافازا كبسولات روسا ١٠ كبسولات', 235.00, 284.95, GRO, 10)]),
 (15, [(F, 'أكوا دلتا جالون ١٩ لتر', 97.00, 115.00, DRINK, None)]),
 (16, [(L, 'إيفا مياه معدنية ٣٣٠ مل', 25.00, 46.00, DRINK, None),
       (R, 'إيفا مياه معدنية ٥٠٠ مل', 30.00, 52.00, DRINK, None)]),
 (17, [(F, 'بسكويت كوفي جوي ٣٩ جم', 22.75, 24.95, SW, None)]),
 (18, [(F, 'جبنة فريكو ايدام قطع ٣٠٠ جم', 205.00, 437.00, DAIRY, None)]),
 (19, [(F, 'طحينة حلواني ٤٧٥ جم', 105.95, 143.75, GRO, None)]),
 (20, [(F, 'فيلادلفيا جبنة لايت قابلة للدهن ١٨٠ جم', 190.00, 256.50, DAIRY, None)]),
 (21, [(F, 'تمر سكري رطب روعة النخيل ٣ كجم', 450.00, 500.00, GRO, None)]),
 (22, [(L, 'عسل كنوز حضرمي ٢٥٠ جم', 420.00, 540.75, GRO, None),
       (R, 'عسل كنوز نوارة البرسيم ٥٠٠ جم', 88.45, 111.75, GRO, None)]),
 (23, [(F, 'اليدا زيت زيتون اكسترا ١ لتر', 475.00, 915.00, OIL, None)]),
 (24, [(F, 'زينة مناديل تواليت تريو ٦+٢ بكرة', 66.50, 94.95, TIS, 8)]),
 (25, [(L, 'زينة رول مطبخ ٤ رول مشغوط', 51.00, 73.00, TIS, 4),
       (R, 'زينة فوط تنشيف متعددة الاستخدام ٣٠٠ منديل', 27.95, 39.95, TIS, None)]),
 (26, [(F, 'لوريال هايلارون اكسبيرت كريم (نهار-ليل) ٥٠ مل', 379.95, 512.50, CARE, None)]),
 (27, [(F, 'مقلاية جرانيت روكي ٢٠ سم', 462.00, 520.00, HOME, None)]),
 (28, [(F, 'شواية جريل أشكال متنوعة ٣٦ سم', 388.00, 434.00, HOME, None)]),
 (29, [(F, 'مج شاي حافظ للحرارة ألوان ٢٥٠ مل', 128.50, 210.00, HOME, None)]),
 (30, [(F, 'مج قهوة حافظ للحرارة ألوان ١٥٠ مل', 114.00, 175.00, HOME, None)]),
 (31, [(F, 'شواية روكي كبيرة أشكال متنوعة', 544.00, 630.00, HOME, None)]),
 (32, [(F, 'طقم ٣ قطع صينية بيتزا تروفال مقاسات', 629.00, 799.00, HOME, 3)]),
 (33, [(F, 'طقم عشاء بورسلين ٣٠ قطعة أشكال متنوعة', 2750.00, 3190.00, HOME, 30)]),
 (34, [(F, 'مج بورسلين أشكال متنوعة', 115.00, 135.00, HOME, None)]),
 (35, [(L, 'مج بلانك زجاج بيد شاي', 42.00, 50.00, HOME, None),
       (R, 'مج بلانك زجاج بيد قهوة', 28.00, 33.00, HOME, None)]),
 (36, [(F, 'مقلاية تروفال غويلة ٢٨ سم', 499.00, 650.00, HOME, None)]),
 (37, [(F, 'مقلاية سوتيز ٢٤ سم + شبكة تحمير', 399.00, 499.00, HOME, None)]),
]

def build():
    out = []
    for page, cards in P:
        for i, (box, name, price, old, cat, pack) in enumerate(cards):
            r = OrderedDict()
            r['store'] = STORE; r['name'] = name
            r['price'] = float(price); r['oldPrice'] = float(old) if old else None
            r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
            r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
            r['size'] = ''; r['alsoAt'] = []
            r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
            r['srcBox'] = list(box); r['pageNo'] = page; r['srcWeb'] = URL
            r['id'] = 'rh-wknd-p%02d-c%d' % (page, i + 1); r['flyer'] = 'royal-house-weekend-offers-1'
            calc = round((old - price) * 100.0 / old, 1) if old else None
            r['printedDiscount'] = None
            r['packCount'] = pack; r['unitPrice'] = None; r['discountCalc'] = calc
            out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('rh-wknd-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
