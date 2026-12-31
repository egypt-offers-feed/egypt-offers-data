#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""رنين — Flash Sale عروض الساعة، الخميس ٣١ ديسمبر ٢٠٢٦ (٤٢ صفحة).

الفلاير ٣ بلوكات ساعية: ص١ فاصل «٣–٤ مساءً» (ص٢–ص١٦)، ص١٧ فاصل «٦–٧ مساءً»
(ص١٨–ص٣١)، ص٣٢ فاصل «٩–١٠ مساءً» (ص٣٣–ص٤٢).
البلوك الأول (٣–٤ مساءً) اتخطّى: وقته بيخلص الساعة ٤ ووقت النشر كان بعد كده،
والصفحات الباقية أغلبها صفحات عروض سلة (خصم ٢٥٪ / اشتري واحدة والتانية…) من غير سعر مفرد.
"""
import json, os, sys
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from importlib.machinery import SourceFileLoader
pkey = SourceFileLoader('m', os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                          'build-el-mahlawy-eom.py')).load_module().pkey

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'رنين'
SLUG = 'raneen/flash-sale-thursday-hourly-deals'
DAY = '2026-12-31'
DATETEXT = '٣١ ديسمبر ٢٠٢٦'
CAIRO = timezone(timedelta(hours=2))
SRCWEB = 'https://www.wowdeals.me/eg/raneen/catalogs/flash-sale-thursday-hourly-deals'
BOX = [3, 3, 94, 94]
BRANCH = '٤٩ فرع من رنين'
W = {'b': 'عرض الساعة ٦–٧ مساءً — الخميس ٣١ ديسمبر',
     'c': 'عرض الساعة ٩–١٠ مساءً — الخميس ٣١ ديسمبر'}
# عرض بساعة: endType=datetime وبيختفي في نفس الدقيقة (ميكانيزم الساعة من ٢٣ ديسمبر)
T = {'b': ('18:00', '19:00'), 'c': ('21:00', '22:00')}

# (page, name, price, old, category, window)
ROWS = [
 (18, 'طقم جرانيت ٩ قطع Trueval دايموند برو — ٤ حلل مقاس ١٦-١٨-٢٠-٢٤ سم + مقلاية ٢٠ سم يد ستانلس', 1999, 3435, 'منزل وأجهزة', 'b'),
 (19, 'Itel A200 Plus 3GB / 128GB', 6899, 8299, 'إلكترونيات', 'b'),
 (24, 'مرتبة جولد هايباتت Habitat متصلة مقاس ١٢٠×١٩٥ سم ارتفاع ٢٣ سم', 3999, 5470, 'مفروشات', 'b'),
 (29, 'طقم بولة زجاج بالغطاء ٥ قطع مقاسات ١٧٥ / ٢٧٥ / ٤٧٠ / ٧٠٠ / ١٢٥٠ مللي', 149, 222, 'منزل وأجهزة', 'b'),
 (30, 'سبووفر QAMMA GT-8010', 499, 707, 'إلكترونيات', 'b'),
 (31, 'سكوتر جامبو معدني بفرامل قدم مسند جانبي — أشكال وألوان مختلفة قطعة واحدة', 1299, 1919, 'منزل وأجهزة', 'b'),
 (34, 'Oraimo Earbuds Neo ENC — حتى ٤٠ ساعة — OTW-324', 625, 780, 'إلكترونيات', 'c'),
 (39, 'مرتبة انجلندر كلاسيك Englander متصلة مقاس ١٢٠×١٩٥ سم ارتفاع ٢٤ سم', 5099, 5765, 'مفروشات', 'c'),
]


def build():
    out = []
    for page, name, price, old, cat, w in ROWS:
        end_dt = datetime.strptime(DAY + ' ' + T[w][1], '%Y-%m-%d %H:%M').replace(tzinfo=CAIRO)
        if end_dt <= datetime.now(CAIRO):
            continue
        disc = round((old - price) / old * 100, 1) if old and old > price else None
        out.append({
            'id': f'raneen-flash-thu-p{page:02d}', 'store': STORE, 'name': name,
            'price': float(price), 'oldPrice': float(old) if old else None,
            'startDate': DAY, 'endDate': DAY, 'dateText': DATETEXT, 'endType': 'datetime',
            'startTime': T[w][0], 'endTime': T[w][1],
            'category': cat, 'image': '', 'size': '', 'alsoAt': [],
            'srcPage': f'{SLUG}/p{page:02d}', 'flyerFile': f'magazines/{SLUG}/p{page:02d}.jpg',
            'pageNo': page, 'srcWeb': SRCWEB, 'srcBox': list(BOX),
            'discountCalc': disc, 'packCount': None,
            'productKey': pkey(name, ''),
            'availabilityNote': W[w], 'branchNote': BRANCH,
        })
    return out


def main():
    rows = build()
    for r in rows:
        print(f"{r['id']:22s} {r['price']:>9.2f} old={str(r['oldPrice']):>8s} disc={r['discountCalc']} {r['name'][:44]}")
    print('total', len(rows))
    if '--apply' in sys.argv:
        path = os.path.join(ROOT, 'offers.json')
        data = json.load(open(path, encoding='utf-8'))
        data = [r for r in data if not str(r.get('id','')).startswith('raneen-flash-thu-')] + rows
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied -> total', len(data))


if __name__ == '__main__':
    main()
