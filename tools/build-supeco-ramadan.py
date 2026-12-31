#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""سوپيكو — عروض رمضان (ramadan-savings) — ١ ← ١٧ يناير ٢٠٢٧ — ٩ صفحات.
كل كارت: شارة «وفر ٪NN» + سعر قديم أحمر مشطوب + سعر كبير + الاسم والمقاس تحته."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'سوپيكو'
SLUG = 'supeco-egypt/ramadan-savings'
DIR = 'magazines/' + SLUG
URL = 'https://www.wowdeals.me/eg/supeco-egypt/catalogs/ramadan-savings'
START, END = '2027-01-01', '2027-01-17'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٧ يناير ٢٠٢٧ أو حتى نفاد الكمية'

DAIRY = 'ألبان وأجبان'; MEAT = 'لحوم ودواجن وأسماك'; FROZEN = 'مجمدات'
GROC = 'معلبات وعطارة'; OIL = 'زيوت وسمن'; RICE = 'مكرونة وأرز ودقيق'
COLD = 'لحوم باردة'

# (name, price, oldPrice, category, size, printedDiscount%)
P = {
 (1,1): ('هارفست صلصة طماطم ٣٢٠ جم ×٢', 49.99, 64.50, GROC, '٣٢٠ جم ×٢', 22),
 (1,2): ('سهر زيت خليط ٦٥٠ مل + الخير ملح ٢٠٠ جم هدية', 53.99, 62.99, OIL, '٦٥٠ مل + ٢٠٠ جم', 14),
 (1,3): ('غالية أرز رفيع ١ كجم', 23.50, 29.99, RICE, '١ كجم', 21),
 (1,4): ('زبيب (أحمر-أبيض) ١ ك', 148.99, 199.99, GROC, '١ ك', 25),
 (1,5): ('زبيب أسود ١ ك', 104.99, None, GROC, '١ ك', None),
 (1,6): ('بي ام تمر سيوي ٤٠٠ جم + قطعة مجانًا', 126.99, 154.99, GROC, '٤٠٠ جم + قطعة', 18),
 (1,7): ('جبنة رومي بطارخ سادة-فلفل ٢٠٠ جم', 76.99, 78.99, DAIRY, '٢٠٠ جم', None),
 (1,8): ('أبو ماجد لحم مفروم ١ ك', 199.99, 249.99, FROZEN, '١ ك', 20),
 (1,9): ('أبو ماجد برجر ١ ك', 177.99, 210.99, FROZEN, '١ ك', None),
 (2,1): ('شتورا جبنة كريمي بسطرمة-شيدر-رومي ٢٠٠ جم', 29.99, 34.99, DAIRY, '٢٠٠ جم', 14),
 (2,2): ('شتورا جبنة ملح خفيف/فيتا سادة ٢٠٠ جم', 31.99, 36.99, DAIRY, '٢٠٠ جم', 13),
 (2,3): ('بي ام تمر سيوي ٤٠٠ جم + قطعة مجانًا', 78.99, 92.99, GROC, '٤٠٠ جم + قطعة', None),
 (2,4): ('شتورا موتزاريلا ١ ك', 109.99, 120.99, DAIRY, '١ ك', None),
 (2,5): ('كوكي لانشون بقري سادة-فلفل-زيتون ٢٠٠ جم', 43.00, 50.00, COLD, '٢٠٠ جم', 14),
 (2,6): ('أبو ماجد كفتة سجق ١ ك', 174.99, 223.99, FROZEN, '١ ك', None),
 (2,7): ('أرز كبسة بسمتي ١ ك', 63.99, 79.99, RICE, '١ ك', 20),
 (2,8): ('أبو ماجد سجق شرقي ١ ك', 198.99, 249.99, FROZEN, '١ ك', None),
 (2,9): ('زبدة ياسمينا صوابع/كورة (بيضاء-صفراء) ١ ك', 119.99, 149.99, OIL, '١ ك', 20),
 (2,10): ('بهية زبدة مكس ١ ك', 99.99, 124.99, OIL, '١ ك', 20),
 (3,1): ('رويال مكرونة ١ ك أنواع', 29.99, 39.99, RICE, '١ ك', None),
 (3,2): ('المطبخ مكرونة أنواع ٤٠٠ جم', 12.50, 14.99, RICE, '٤٠٠ جم', 16),
 (3,3): ('الزعيم أرز ١ كجم ٣٪', 88.99, 124.99, RICE, '١ كجم', 28),
 (3,4): ('ناردينو صلصة طماطم ٣٠٠ جم', 10.99, 18.99, GROC, '٣٠٠ جم', None),
 (3,5): ('إيطاليانو مكرونة أنواع ٤٠٠ جم', 23.50, 27.99, RICE, '٤٠٠ جم', 16),
 (3,6): ('عافية زيت بلس ٢٫٢ لتر', 303.99, 319.99, OIL, '٢٫٢ لتر', None),
 (3,7): ('روابي سمن قشطة أو جنة نيوزلندي ١٫٥ كجم', 190.00, 214.99, OIL, '١٫٥ كجم', None),
 (4,1): ('أفندي عدس أصفر ٢٥٠ جم', 17.99, 19.99, GROC, '٢٥٠ جم', 10),
 (4,2): ('هالي أو الأصيل دقيق ١ ك', 23.99, 29.00, RICE, '١ ك', 17),
 (4,3): ('هارفست فول ٤٠٠ جم ×٢', 32.99, 43.99, GROC, '٤٠٠ جم ×٢', 25),
 (4,4): ('سولانو تونة مفتتة ١٤٠ جم', 20.99, 39.99, GROC, '١٤٠ جم', None),
 (4,5): ('هارفست خل ١ لتر', 10.00, 17.99, GROC, '١ لتر', None),
}
NO_UNIT = {(2,9)}  # كارت بديلين (صوابع/كورة) — مفيش سعر وحدة
# [x, y, w, h] نسب مئوية
BOXES = {
 (1,1): [2.0, 36.0, 32.0, 24.0], (1,2): [34.0, 36.0, 30.0, 24.0], (1,3): [65.0, 36.0, 33.0, 24.0],
 (1,4): [2.0, 58.0, 32.0, 24.0], (1,5): [2.0, 58.0, 32.0, 24.0], (1,6): [34.0, 58.0, 30.0, 24.0],
 (1,7): [65.0, 58.0, 33.0, 24.0], (1,8): [2.0, 80.0, 47.0, 18.0], (1,9): [50.0, 80.0, 48.0, 18.0],
 (2,1): [2.9, 0.0, 23.6, 23.5], (2,2): [26.5, 0.0, 24.0, 23.5], (2,3): [50.5, 0.0, 49.0, 23.5],
 (2,4): [2.9, 23.5, 23.6, 23.5], (2,5): [50.5, 23.5, 49.0, 23.5],
 (2,6): [2.9, 47.0, 47.6, 23.5], (2,7): [50.5, 47.0, 49.0, 23.5],
 (2,8): [2.9, 70.5, 47.6, 24.5], (2,9): [50.5, 70.5, 24.0, 24.5], (2,10): [74.5, 70.5, 25.0, 24.5],
 (3,1): [2.9, 0.0, 23.6, 23.5], (3,2): [26.5, 0.0, 24.0, 23.5], (3,3): [50.5, 0.0, 49.0, 47.0],
 (3,4): [2.9, 23.5, 23.6, 23.5], (3,5): [26.5, 23.5, 24.0, 23.5],
 (3,6): [2.9, 47.0, 47.6, 48.0], (3,7): [50.5, 47.0, 49.0, 48.0],
 (4,1): [2.9, 0.0, 46.1, 24.0], (4,2): [2.9, 24.0, 46.1, 24.0], (4,3): [50.5, 0.0, 46.5, 48.0],
 (4,4): [2.9, 48.0, 46.1, 46.0], (4,5): [50.5, 48.0, 46.5, 46.0],
}

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, cat, size, pdisc = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = list(BOXES[(page, idx)]); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'supeco-ram-p%02d-%02d' % (page, idx)
        r['flyer'] = 'ramadan-savings'
        r['namePrinted'] = ''
        r['printedDiscount'] = pdisc
        r['printedSavings'] = None
        r['packCount'] = None; r['unitPrice'] = None
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        r['availabilityNote'] = 'حتى نفاد الكمية'
        compact = size.replace(' ', '').replace('\u00a0', '')
        if compact in ('١كجم', '١ك') and (page, idx) not in NO_UNIT:
            r['unitPrice'] = float(price); r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
            r['sizeUnit'] = 'g'; r['sizeValue'] = 1000.0
        elif compact in ('١لتر',) and (page, idx) not in NO_UNIT:
            r['unitPrice'] = float(price); r['unitBasis'] = 'لتر'; r['unitType'] = 'حجم'
            r['sizeUnit'] = 'ml'; r['sizeValue'] = 1000.0
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('supeco-ram-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['printedDiscount'], r.get('unitPrice'))
