#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الفراعنة سنتر — عروض السنة الجديدة أدوات منزلية (شبرا) — ١←٦ يناير ٢٠٢٧ — ٩٣ صفحة، كارت واحد لكل صفحة."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الفراعنة سنتر'
SLUG = 'el-faraana-center/new-year-homeware-offers-shubra'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/el-faraana-center/catalogs/new-year-homeware-offers-shubra'
START, END = '2027-01-01', '2027-01-06'
DATE_TEXT = '١ يناير — ٦ يناير ٢٠٢٧'
F = [2.0, 11.0, 96.0, 84.0]
CLEAN = 'منظفات'; HOME = 'منزل وأجهزة'; CARE = 'العناية الشخصية'
TIS = 'مناديل وورقيات'; ELEC = 'إلكترونيات'; KIDS = 'حاجات الأطفال'
# page: (name, price, old, pack, category)
P = {
 2: ('حقنة تواليت لوكس', 14.99, 22, None, CLEAN),
 3: ('مبشرة + مصفى ستانليس', 79, 99, None, HOME),
 4: ('قهوه شى ان بورسلين', 25.99, 37, None, HOME),
 5: ('رول استيكر فيونكات شى ان', 75, 94, None, HOME),
 6: ('مفرش تلاجة شى ان ٤ قطع', 45, 57, 4, HOME),
 8: ('تسالى شكل فانوس مقسم', 47, 59, None, HOME),
 9: ('تماره بالغطا دهبى', 34, 43, None, HOME),
 10: ('تسالى هلال ونجمه جامبو', 79, 120, None, HOME),
 7: ('رول رمضان', 49, 62, None, HOME),
 11: ('تسالى هلال وفانوس', 35, 60, None, HOME),
 12: ('دواسه شى ان جلد مستورد', 45, 57, None, HOME),
 13: ('علبه فوط مطبخ ٢٠ قطعه', 34.99, 55, 20, HOME),
 14: ('اقراص تواليت كيس', 18.99, 25, None, CLEAN),
 16: ('حامل اثاث شريط', 84.99, 119, None, HOME),
 17: ('اكياس طعام ١٠٠ قطعه باندا', 9.99, 15, 100, HOME),
 18: ('معيار جاروف ٣×١', 19, 24, None, HOME),
 19: ('شرشوبه قطيفه وشين', 12, 15, None, HOME),
 20: ('شرشوبه قطن دوبل', 9, 12, None, HOME),
 21: ('منظم ملابس شاسيه معدن', 44.99, 60, None, HOME),
 15: ('منظف الحوض السحرى ٥ اقطعه', 12, 15, 5, CLEAN),
 22: ('طاسه دهبى مقاس ٢٤', 125, 157, None, HOME),
 23: ('ترابيزه فطار ٣٠×٥٠ سم', 195, 244, None, HOME),
 24: ('مالى فراغات سيراميك', 34.99, 49, None, HOME),
 25: ('معيار بيركس ٥٠٠ مللى مستورد', 85, 110, None, HOME),
}
NOTE = {5: 'الطباعة: ٦٠×٠ متر', 7: 'الطباعة: «رول رمضان ٠ متر» — الرقم غير واضح', 24: 'المقاس من ملصق العبوة: ٢٨٠ مل'}
SIZE = {22: '٢٤ سم', 23: '٣٠×٥٠ سم', 24: '٢٨٠ مل', 25: '٥٠٠ مللى'}

def build():
    out = []
    for page in sorted(P):
        name, price, old, pack, cat = P[page]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = SIZE.get(page, ''); r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = list(F); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'ff-ny-p%02d-c1' % page; r['flyer'] = 'el-faraana-center-new-year-homeware-offers-shubra'
        calc = round((old - price) * 100.0 / old, 1) if old else None
        r['printedDiscount'] = None
        r['packCount'] = pack; r['unitPrice'] = None; r['discountCalc'] = calc
        if page in NOTE: r['sizeNote'] = NOTE[page]
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('ff-ny-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
