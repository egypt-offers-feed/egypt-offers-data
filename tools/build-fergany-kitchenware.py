#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rows for الفرجاني «عروض أدوات المطبخ والمنزل» (13 صفحة، 1–12 يناير 2027).
الأسعار على الفلاير بأرقام لاتينية، ومفيش بادجات نسبة — بس سعر قديم مشطوب.
كل كارت مطبوع = صف. القيم مقروءة من تكبير الصفحة."""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = 'magazines/el-fergany-market/household-kitchenware-offers'
STORE = 'الفرجاني'
START, END = '2027-01-01', '2027-01-12'
DATE_TEXT = 'من ١ يناير – ١٢ يناير ٢٠٢٧'
FLYER = 'عروض أدوات المطبخ والمنزل — يناير'
CAT = 'منزل وأجهزة'
URL = 'https://www.wowdeals.me/eg/el-fergany-market/catalogs/household-kitchenware-offers'

# (page, col, row, name, price, oldPrice, size, packCount, note)
ROWS = [
    (1, 1, 0, 'دورق ميني الهلال', 54.99, 64.09, '', None,
     'الطباعة: دورق ميني — الهلال. السعر القديم المطبوع 64.09'),
    (1, 2, 0, 'طقم مج موكا لاتيه مطبوع ٢ قطعة', 55.0, 65.0, '', 2,
     'الطباعة: طقم مج موكا لاتيه مطبوع ٢ ق'),
    (1, 3, 0, 'فرشة تيتانيوم الهلال والنجمة', 55.0, 65.0, '', None,
     'الطباعة: الهلال والنجمة فرشة تيتانيوم'),
    (1, 1, 1, 'كاندي مع شاي', 59.99, 69.99, '', None,
     'الطباعة: كاندي مع شاي'),
    (1, 2, 1, 'فرشة بالجاروف توأم الهلال والنجمة', 59.99, 69.99, '', None,
     'الطباعة: الهلال والنجمة فرشة بالجاروف توأم'),
    (1, 3, 1, 'مج كرنفال ٢ قطعة', 60.0, 70.0, '', 2,
     'الطباعة: مج كرنفال ٢ ق'),
    (1, 1, 2, 'ورق زبدة بني ٥٠ قطعة', 64.99, 74.99, '', 50,
     'الطباعة: ورق زبدة بني قطع ٥٠ ق'),
    (1, 2, 2, 'مقلاية استيل ٢ يد مقاس ١٧', 64.99, 74.99, '', None,
     'الطباعة: مقلاية استيل ٢ يد مقاس ١٧ (المقاس مطبوع من غير وحدة)'),
    (1, 3, 2, 'برطمان بيركس غطاء ستالس ٥٠٠ مل', 64.99, 74.99, '٥٠٠ مل', None,
     'الطباعة: برطمان بيركس غطاء ستالس ٥٠٠ مل'),

    (2, 1, 0, 'مج شاي بوبا ٦ قطع', 99.99, 109.99, '', 6,
     'الطباعة: مج شاي بوبا ٦ ق'),
    (2, 2, 0, 'شفشق تندرا زجاج', 109.99, 119.99, '', None,
     'الطباعة: شفشق تندرا زجاج'),
    (2, 3, 0, 'مصفاة استانلس ٢ يد مقاس ٢٢', 110.0, 120.0, '', None,
     'الطباعة: مصفاه استانلس ٢ يد مقاس ٢٢ (المقاس مطبوع من غير وحدة)'),
    (2, 1, 1, 'مقلاية استيل ٢ يد مقاس ٢٤', 119.99, 129.99, '', None,
     'الطباعة: مقلاية استيل ٢ يد مقاس ٢٤ (المقاس مطبوع من غير وحدة)'),
    (2, 2, 1, 'علبة ثلاجة كلاسيك مربع كبير ٣ قطع ١٫٧٠٠ لتر', 119.99, 129.99, '١٫٧٠٠ لتر', 3,
     'الطباعة: علبة ثلاجة كلاسيك مربع كبير ٣ ق ١٫٧٠٠ لتر'),
    (2, 3, 1, 'رافال كوب شاي مربع ٦ قطع', 125.0, 135.0, '', 6,
     'الطباعة: رافال كوب شاي مربع ٦ ق'),
    (2, 1, 2, 'مصفاة استيل يد سيليكون مقاس ١', 130.0, 140.0, '', None,
     'الطباعة: مصفاه استيل يد سيليكون مقاس ١ (المقاس مطبوع من غير وحدة)'),
    (2, 2, 2, 'فرشة بالجاروف منجز الهلال والنجمة', 130.0, 140.0, '', None,
     'الطباعة: الهلال والنجمة فرشة بالجاروف منجز'),
    (2, 3, 2, 'مقلاية استيل ٢ يد مقاس ٢٦', 134.99, 144.99, '', None,
     'الطباعة: مقلاية استيل ٢ يد مقاس ٢٦ (المقاس مطبوع من غير وحدة)'),

    (3, 1, 0, 'طقم ثلاجة ماتريكس مستطيل ٤ قطع', 164.99, 174.99, '', 4,
     'الطباعة: ماتريكس طقم ثلاجة مستطيل ٤ ق'),
    (3, 2, 0, 'طاجن استيل ذهبي ٣٠ سم', 174.99, 184.99, '٣٠ سم', None,
     'الطباعة: طاجن استيل ذهبي ٣٠ سم'),
    (3, 3, 0, 'طاجن استيل ذهبي ٣٥ سم', 179.99, 189.99, '٣٥ سم', None,
     'الطباعة: طاجن استيل ذهبي ٣٥ سم'),
    (3, 1, 1, 'كنكة قهوة استيل', 185.0, 195.0, '', None,
     'الطباعة: كنكة قهوة استيل ك'),
    (3, 2, 1, 'مايوركا كاس ٦ قطع', 190.0, 200.0, '', 6,
     'الطباعة: مايوركا كاس ٦ ق'),
    (3, 3, 1, 'غلاية ويبو استانلس ١٫٥ لتر', 194.99, 204.99, '١٫٥ لتر', None,
     'الطباعة: ويبو غلايه استانلس ١٫٥ لتر'),
    (3, 1, 2, 'شوب كاندي ٦ قطع', 199.0, 209.0, '', 6,
     'الطباعة: شوب كاندي ٦ ق'),
    (3, 2, 2, 'صينية عشاء ملامين أشكال رمضان', 199.99, 209.99, '', None,
     'الطباعة: صينية عشاء ملامين اشكال رمضان'),
    (3, 3, 2, 'صينية خشب إندونيسي ٣+١', 199.99, 209.99, '', 4,
     'الطباعة: صينية خشب اندونيسي ٣+١ (٤ قطع إجمالًا)'),
]

COL_X = {1: (1.2, 31.5), 2: (33.7, 31.5), 3: (66.1, 32.7)}
ROW_Y = {0: (41.6, 17.5), 1: (60.2, 17.5), 2: (78.9, 17.6)}


def norm(t):
    return ''.join(str(t or '').split())


def build():
    out, seen = [], {}
    for (pg, col, ri, nm, pr, old, sz, pack, note) in ROWS:
        seen[pg] = seen.get(pg, 0) + 1
        x, w = COL_X[col]
        y, h = ROW_Y[ri]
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
        r['srcBox'] = [round(x, 1), round(y, 1), round(w, 1), round(h, 1)]
        r['pageNo'] = pg
        r['srcWeb'] = URL
        r['id'] = 'fergany-kit-p%02d-%02d' % (pg, seen[pg])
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
        fresh = [r for r in rows if r['id'] not in have]
        print('skipped', len(rows) - len(fresh), 'already present')
        offers.extend(fresh)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open(p, 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(fresh), 'total', len(offers))
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['packCount'], r['srcBox'])
