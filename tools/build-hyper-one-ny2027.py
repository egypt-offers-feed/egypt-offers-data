#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر وان — «عروض رأس السنة ٢٠٢٧» (hyper-one/new-year-offers-2027).
٢٤ صفحة · ١–١٠ يناير ٢٠٢٧ أو حتى نفاد الكمية.
ص١ الغلاف · ص٢ صفحة ياميش رمضان (براند بدون أسعار) · ص٣ كرتونتي الخير · ص٤ بقالة.
كل كارت مطبوع = صف. --apply يضيف الجديد بس (مفيش full replacement)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'هايبر وان'
DIR = 'magazines/hyper-one/new-year-offers-2027'
URL = 'https://www.wowdeals.me/eg/hyper-one/catalogs/new-year-offers-2027'
START, END = '2027-01-01', '2027-01-10'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٠ يناير ٢٠٢٧ أو حتى نفاد الكمية'
FLYER = 'عروض رأس السنة ٢٠٢٧'
DAIRY = 'ألبان وأجبان'
MEAT = 'لحوم ودواجن وأسماك'
VEG = 'خضار وفاكهة'
OIL = 'زيوت وسمن'
GROC = 'بقالة'
FROZ = 'مجمدات'
SWEET = 'حلويات'
CANNED = 'معلبات وعطارة'
CLEAN = 'منظفات'
MISC = 'عروض متنوعة'
PAPER = 'مناديل وورقيات'
PERSONAL = 'العناية الشخصية'
HOUSE = 'منزل وأجهزة'
BAKERY = 'مخبوزات'
AVAIL = 'متاح فى بعض الفروع'

# (page, idx) -> (name, price, oldPrice, saveEGP, category, size, sizeValue, sizeUnit, unitPrice)
P = {
 # ---- ص٣ — كرتونتا الخير (باقة = صف واحد، المقاس مش مجموع) ----
 (3,1): ('كرتونة الخير الوسط', 230.00, None, None, GROC, '', None, None, None),
 (3,2): ('كرتونة الخير الكبيرة', 355.00, None, None, GROC, '', None, None, None),
 # ---- ص٤ — بقالة (٦ كروت، ٢×٣) ----
 (4,1): ('بن سحابة ابو عوف ٢٠٠ جم أنواع', 198.95, 260.45, None, GROC, '٢٠٠ جم', 200.0, 'g', 994.75),
 (4,2): ('شاي ناعم الكبوس ٢٠٠ جم', 65.00, 98.95, None, GROC, '٢٠٠ جم', 200.0, 'g', 325.00),
 (4,3): ('شاي كرك مورا سريع الذوبان كيس ٣٠ جم ١٠ ق', 137.95, 154.95, None, GROC, '٣٠ جم', None, None, None),
 (4,4): ('سحلب فاخر فايف مينيتس ١٦٥ جم', 22.45, 32.95, None, GROC, '١٦٥ جم', 165.0, 'g', 136.06),
 (4,5): ('هوت شوكليت يلا شوكو كلاسيك بندق ساشيت ٣٠ جم', 15.95, 18.95, None, GROC, '٣٠ جم', None, None, None),
 (4,6): ('قهوة ميكس ريدي كاب ٣*١ ١٢ ظرف', 69.95, 82.95, None, GROC, '١٢ ظرف', None, None, None),
 # ---- ص٥ — بقالة/حلويات (٦ كروت، ٢×٣) — برنجلز ٣ نكهات بالاسم → ٣ صفوف ----
 (5,1): ('شيكولاتة سبريد بونو بونو ١ كجم', 204.00, 252.00, None, SWEET, '١ كجم', 1000.0, 'g', 204.00),
 (5,2): ('عسل نجل مرام زهور برسيم ٩٥٠ جم + عسل اسود ٣٥٠ جم', 201.95, 219.95, None, GROC, '٩٥٠ جم + ٣٥٠ جم', None, None, None),
 (5,3): ('شيكولاتة ميرسي ٤٠٠ جم', 625.00, 799.95, None, SWEET, '٤٠٠ جم', 400.0, 'g', 1562.50),
 (5,4): ('شيكولاتة ماجيك كامارا ٥٥٠ جم', 150.00, 194.95, None, SWEET, '٥٥٠ جم', 550.0, 'g', 272.73),
 (5,5,1): ('بطاطس برنجلز جبنة ١٦٥ جم', 139.95, 154.95, None, GROC, '١٦٥ جم', 165.0, 'g', 848.18),
 (5,5,2): ('بطاطس برنجلز كاتشب ١٦٥ جم', 139.95, 154.95, None, GROC, '١٦٥ جم', 165.0, 'g', 848.18),
 (5,5,3): ('بطاطس برنجلز سبايسي ١٦٥ جم', 139.95, 154.95, None, GROC, '١٦٥ جم', 165.0, 'g', 848.18),
 (5,6): ('شيكولاتة ميلكا ٨٥ جم أنواع', 89.95, 108.95, None, SWEET, '٨٥ جم', 85.0, 'g', 1058.24),
 # ---- ص٦ — بقالة (٦ كروت، ٢×٣) ----
 (6,1): ('زيت زيتون بكر ممتاز حامي ١ لتر', 549.95, 577.50, None, OIL, '١ لتر', 1000.0, 'ml', 549.95),
 (6,2): ('دقيق الفنان ١ كيلو', 25.75, 27.75, None, GROC, '١ كيلو', 1000.0, 'g', 25.75),
 (6,3): ('تونة تي سي بوي مفتت سهل الفتح ١٨٥ جم', 34.45, 39.95, None, CANNED, '١٨٥ جم', 185.0, 'g', 186.22),
 (6,4): ('مخلل مشكل تشويس ٣٧٠٠ جم + ١ كجم هدية', 106.50, 126.50, None, CANNED, '٤٧٠٠ جم', 4700.0, 'g', 22.66),
 (6,5): ('طحينة حلواني ٤٧٥ جم', 108.00, 119.95, None, CANNED, '٤٧٥ جم', 475.0, 'g', 227.37),
 (6,6): ('مياه بيور لايف ١.٥ لتر', 9.95, 16.50, None, MISC, '١.٥ لتر', 1500.0, 'ml', 6.63),
 # ---- ص٧ — مشروبات (٦ كروت، ٢×٣) ----
 (7,1): ('مشروب الطاقة غازي ريد بول ٢٥٠ مل *٤ ق فورباك أنواع', 204.95, 220.00, None, MISC, '٤ × ٢٥٠ مل', 1000.0, 'ml', 204.95),
 (7,2): ('شراب شعير ساده بيريل ٢٧٥ مل + شراب شعير فيروز أناناس ٢٧٥ مل زجاج', 15.20, 16.75, None, MISC, '٢ × ٢٧٥ مل', None, None, None),
 (7,3): ('بودر مركز فروتي ديم ٧٥٠ جم أنواع', 67.95, 74.96, None, MISC, '٧٥٠ جم', 750.0, 'g', 90.60),
 (7,4): ('عصير جهينة بور ١ لتر أنواع', 65.95, 74.96, None, MISC, '١ لتر', 1000.0, 'ml', 65.95),
 (7,5): ('مشروب طاقة غازي غوريلا ٥٠٠ مل أنواع', 29.95, 39.95, None, MISC, '٥٠٠ مل', 500.0, 'ml', 59.90),
 (7,6): ('مياه طبيعية لافي ٦٠٠ مل *٢٠', 95.00, 105.95, None, MISC, '٢٠ × ٦٠٠ مل', 12000.0, 'ml', 7.92),
 # ---- ص٨ — بقالة (٥ كروت: ٣ شمال + ٢ يمين) ----
 (8,1): ('مكرونة الماكة ١ كيلو أنواع', 35.50, 40.00, None, GROC, '١ كيلو', 1000.0, 'g', 35.50),
 (8,2): ('أرز عريض لمتنا ٥ كجم', 160.00, 175.00, None, GROC, '٥ كجم', 5000.0, 'g', 32.00),
 (8,3): ('ذرة فيشار العجمي ١ كجم', 66.95, 72.50, None, GROC, '١ كجم', 1000.0, 'g', 66.95),
 (8,4): ('صلصة معجون طماطم هايفست ٨٠٠ جم', 73.50, 78.95, None, CANNED, '٨٠٠ جم', 800.0, 'g', 91.88),
 (8,5): ('كاتشب هاينز دويباك ٢٨٥ جم ٢ ق', 76.50, 79.95, None, CANNED, '٢ × ٢٨٥ جم', 570.0, 'g', 134.21),
}

OVR = {
 # ص٣
 (3,1): {'sizeNote': 'باقة: أرز ١ كجم + سكر ١ كجم + مكرونة ٣٠٠ جم + زيت خليط ٧٠٠ مل + سمن ٣٠٠ جم + فول ٥٠٠ جم + صلصة ٢٨٠ جم + شاي ٤٠ جم'},
 (3,2): {'sizeNote': 'باقة: أرز ٢ كجم + سكر ٢ كجم + مكرونة ٣×٣٠٠ جم + زيت خليط ٧٠٠ مل + سمن ٣٠٠ جم + فول ٥٠٠ جم + عدس ٥٠٠ جم + صلصة ٢٨٠ جم + شاي ٤٠ جم + بلح ناشف ١ كجم'},
 # ص٤
 (4,3): {'packCount': 10, 'sizeNote': 'كيس ٣٠ جم = ١٠ قطع'},
 (4,5): {'sizeNote': '٣٠ جم أقل من ٥٠ جم — من غير سعر وحدة'},
 (4,6): {'packCount': 12, 'sizeNote': '٣×١ — ١٢ ظرف'},
 # ص٥
 (5,2): {'sizeNote': 'باقة: عسل زهور برسيم ٩٥٠ جم + عسل اسود ٣٥٠ جم — منتجان مختلفان فمن غير سعر وحدة'},
 # ص٦
 (6,4): {'sizeNote': '٣٧٠٠ جم + ١ كجم هدية (الهدية محسوبة في المقاس)'},
 # ص٧
 (7,1): {'packCount': 4, 'sizeNote': 'فورباك ٤ × ٢٥٠ مل = ١ لتر'},
 (7,2): {'sizeNote': 'باقة: شراب شعير بيريل ٢٧٥ مل + شراب شعير فيروز أناناس ٢٧٥ مل — منتجان مختلفان فمن غير سعر وحدة'},
 (7,6): {'packCount': 20, 'sizeNote': '٢٠ × ٦٠٠ مل = ١٢ لتر'},
 # ص٨
 (8,5): {'packCount': 2, 'sizeNote': 'دويباك ٢ × ٢٨٥ جم = ٥٧٠ جم — بادج ١٥٪ مطبوع على العلبة نفسها مش على الفلاير'},
}

# صندوق كل كارت: [x, y, w, h] بالنسبة المئوية
COLS = [(2.0, 46.0), (48.0, 50.0)]
ROWS = [(3.0, 30.0), (33.0, 33.0), (66.0, 31.0)]
BOX_PAGE = {
    # ص٣: كرتونتين جنب بعض
    3: {1: [20, 22, 36, 50], 2: [57, 22, 39, 50]},
    # ص٨: ٣ كروت شمال + كرتين يمين (كارت الأرز طويل)
    8: {1: [2, 3, 46, 32], 2: [2, 36, 46, 31], 3: [2, 67, 46, 30], 4: [50, 3, 48, 60], 5: [50, 64, 48, 33]},
}


def box(page, idx):
    if page in BOX_PAGE and idx in BOX_PAGE[page]:
        return BOX_PAGE[page][idx]
    x, w = COLS[(idx - 1) % 2]
    y, h = ROWS[(idx - 1) // 2]
    return [x, y, w, h]


def build():
    out = []
    for key in sorted(P):
        page, idx = key[0], key[1]
        var = key[2] if len(key) > 2 else 1
        name, price, old, save, cat, size, sv, su, up = P[key]
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'until_stock'
        r['category'] = cat
        r['image'] = ''
        r['size'] = size
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(page, idx)
        r['pageNo'] = page
        r['srcWeb'] = URL
        r['id'] = 'ho-ny-p%02d-%02d' % (page, idx) + ('-%d' % var if var > 1 else '')
        r['flyer'] = FLYER
        r['printedDiscount'] = None
        r['printedSavings'] = float(save) if save else None
        r['packCount'] = None
        r['unitPrice'] = float(up) if up else None
        if up:
            r['sizeValue'] = sv
            r['sizeUnit'] = su
            r['unitBasis'] = 'كجم' if su == 'g' else 'لتر'
            r['unitType'] = 'وزن' if su == 'g' else 'حجم'
        o = OVR.get(key, OVR.get((page, idx), {}))
        if o:
            r.update(o)
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['unitPrice'], r['srcBox'])
