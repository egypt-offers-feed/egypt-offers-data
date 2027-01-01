#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""خير زمان — عروض رأس السنة (kheir-zaman/new-year-savings) — ١←١٥ يناير ٢٠٢٧ — ٧ صفحات.
فورمات الكارت: دايرة حمرا «وفّر X ج» + صورة + الاسم والمقاس + السعر القديم مشطوب + سعر كبير.
الشارة بالجنيه (مش نسبة) → printedSavings، وprintedDiscount فاضي."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'خير زمان'
DIR = 'magazines/kheir-zaman/new-year-savings'
URL = 'https://www.wowdeals.me/eg/kheir-zaman/catalogs/new-year-savings'
START, END = '2027-01-01', '2027-01-15'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٥ يناير ٢٠٢٧'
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

# (name, price, oldPrice, saveEGP, category, size, sizeValue, sizeUnit, unitPrice)
P = {
 (1,1): ('جبن جوده ماينز ٢٥٠ جرام', 105.00, 138.25, 33.25, DAIRY, '٢٥٠ جرام', 250.0, 'g', 420.00),
 (1,2): ('سمن الأسكندريه ٧٠٠ جرام', 40.99, 640.99, 600.00, DAIRY, '٧٠٠ جرام', 700.0, 'g', 58.56),
 (1,3): ('زبدة جاموسى ألبانا ٤٠٠ جرام', 184.99, 234.99, 50.00, DAIRY, '٤٠٠ جرام', 400.0, 'g', 462.48),
 (1,4): ('جبن مطبوخة كاريبي بالشيدر - قشطة - بالرومى كوب ٥٠٠ جرام', 120.00, 154.99, 34.99, DAIRY, '٥٠٠ جرام', 500.0, 'g', 240.00),
 (1,5): ('جبن شيدر أحمر ٢٥٠ جرام', 123.75, 200.00, 76.25, DAIRY, '٢٥٠ جرام', 250.0, 'g', 495.00),
 (1,6): ('جبن شيدر أفانتى أنواع ٢٥٠ جرام', 77.25, 94.50, 17.25, DAIRY, '٢٥٠ جرام', 250.0, 'g', 309.00),
 (2,1): ('جبن أبيض افانتي تتراباك فيتا طبيعي ٥٠٠ جرام', 74.99, 104.99, 30.00, DAIRY, '٥٠٠ جرام', 500.0, 'g', 149.98),
 (2,2): ('جبن فلمنك فريكو ٢٥٠ جرام', 100.00, 175.00, 75.00, DAIRY, '٢٥٠ جرام', 250.0, 'g', 400.00),
 (2,3): ('جبن أبيض يوبوليس أنواع ٤٥٠ جرام', 94.99, 129.99, 35.00, DAIRY, '٤٥٠ جرام', 450.0, 'g', 211.09),
 (2,4): ('استربيس دجاج اطياب عادي - حار ١ كيلو', 288.99, 357.00, None, MEAT, '١ كيلو', 1000.0, 'g', 288.99),
 (2,5): ('بسلة خضراء فود جاردن ٤٠٠ جرام × ٢ قطعة', 50.00, 69.99, 19.99, FROZ, '٤٠٠ جرام × ٢ قطعة', None, None, None),
 (2,6): ('جلاش آلى ستاپيا ٦٠٠ جرام × ٢ قطعة', 34.99, 44.99, 10.00, SWEET, '٦٠٠ جرام × ٢ قطعة', None, None, None),
 (3,1): ('خس كابوتشا ١ قطعة', 9.95, 19.99, 10.00, VEG, '١ قطعة', None, None, None),
 (3,2): ('بيف برجر حلوالي ٨ قطع', 139.99, 157.99, 18.00, MEAT, '٨ قطع', None, None, None),
 (3,3): ('برجر التوايل الشرقيه ١ كيلو ٢٠ قطعه', 116.99, 150.99, 34.00, MEAT, '١ كيلو', 1000.0, 'g', 116.99),
 (3,4): ('زيت خليط الممتاز ١ لتر', 75.00, 95.99, 20.99, OIL, '١ لتر', 1.0, 'l', 75.00),
 (3,5): ('أرز مصرى المطبخ ٥ كيلو', 155.00, 174.99, 19.99, GROC, '٥ كيلو', 5.0, 'kg', 31.00),
 (3,6): ('برتقال بصرة شبكة ٢ كيلو', 24.99, 29.99, 5.00, VEG, '٢ كيلو', None, None, None),
 (4,1): ('سمن بست شيراتون ٨٠٠ جرام', 430.00, 463.99, 33.99, OIL, '٨٠٠ جرام', 800.0, 'g', 537.50),
 (4,2): ('زيت عباد الشمس ينجا ٣ لتر', 300.00, 384.99, 84.99, OIL, '٣ لتر', 3.0, 'l', 100.00),
 (4,3): ('زيت ذرة كريستال ١٫٦ لتر', 209.99, 253.00, 43.00, OIL, '١٫٦ لتر', 1.6, 'l', 131.24),
 (4,4): ('تونة صن شاين قطع سهلة الفتح ١٨٠ جرام', 64.99, 74.99, 10.00, CANNED, '١٨٠ جرام', 180.0, 'g', 361.06),
 (4,5): ('دقيق ريتش لاند متعدد الاستخدامات ١ كيلو', 65.00, 75.99, 10.99, GROC, '١ كيلو', 1000.0, 'g', 65.00),
 (4,6): ('صلصة طماطم فود لين ٢٨٠ جرام × ٢ قطعة', 30.00, 39.99, 9.99, GROC, '٢٨٠ جرام × ٢ قطعة', None, None, None),
 (5,1): ('بونبون سولا', 44.99, 57.00, None, SWEET, '', None, None, None),
 (5,2): ('لبن بيتي كامل الدسم كرتون ٩٠٠ ملل', 43.99, 47.50, None, DAIRY, '٩٠٠ ملل', 900.0, 'ml', 48.88),
 (5,3): ('تمر سيوي الطحان ٧٠٠ جرام × ٢ قطعة', 100.00, 149.99, 49.99, GROC, '٧٠٠ جرام × ٢ قطعة', None, None, None),
 (5,4): ('مسحوق غسالات اتوماتيك أوكسى ٤ كيلو + ٢ كيلو هدية', 353.00, 449.95, 96.95, CLEAN, '٤ كيلو + ٢ كيلو هدية', None, None, None),
 (5,5): ('جل غسالات اتوماتيك بليتشي لافندر - أسود ٢٫٥ لتر', 119.99, 175.00, 55.00, CLEAN, '٢٫٥ لتر', 2.5, 'l', 48.00),
 (5,6): ('مسحوق غسالات اتوماتيك بليتشي ٨ كيلو + ١ كيلو', 339.99, 409.99, 70.00, CLEAN, '٨ كيلو + ١ كيلو', None, None, None),
 (6,1): ('معطر هواء رشاش جليد ٤٦٠ ملل', 53.95, 63.95, 10.00, MISC, '٤٦٠ ملل', 460.0, 'ml', 117.28),
 (6,2): ('منظف سائل فيبا ليمون ٤ كيلو + ماكسيل ارضيات ١ لتر', 100.00, 189.95, 89.95, CLEAN, '٤ كيلو + ماكسيل ١ لتر', None, None, None),
 (6,3): ('جل غسالات اتوماتيك برسيل ٢٫٦ لتر', 209.95, 259.95, 50.00, CLEAN, '٢٫٦ لتر', 2.6, 'l', 80.75),
 (6,4): ('كيلوت موليفكس مقاس (٣ - ٤) ٥٦ حفاضة', 379.99, 429.95, 49.95, MISC, '', None, None, None),
 (6,5): ('مناديل مطبخ فاين تاتش رول ٥ + ١ هدية', 50.00, 84.95, 34.95, PAPER, '٥ رول + ١ هدية', None, None, None),
 (6,6): ('مناديل وايت ٤ طبقات ٥٠ منديل × ٣ عبوات', 44.95, 69.95, 25.00, PAPER, '٥٠ منديل × ٣ عبوات', None, None, None),
 (7,1): ('صابون أيدى فريدال ٥٠٠ ملل × ٢ قطعه', 99.95, 114.95, None, PERSONAL, '٥٠٠ ملل × ٢ قطعه', None, None, None),
 (7,2): ('سائل للاستحمام دوش ١٫٨ لتر', 109.99, 129.95, 19.95, PERSONAL, '١٫٨ لتر', 1.8, 'l', 61.11),
 (7,3): ('حفاضات نسائية الويز الترا طويله جدا ١٤ حفاضة - طويله ١٠ حفاضة', 69.95, 84.95, None, PERSONAL, '', None, None, None),
 (7,4): ('طقم ١٤ قطعه ديكاست مربع ٤ حلل (٦×٢٠ سم + ٢٤ + ٢٦) + جريل ٢٨ + ٤ ماسك + ١ لوفة', 3499.00, 3999.00, 500.00, HOUSE, '', None, None, None),
 (7,5): ('فرن كوميتال ٦٣ لتر ١ صنية ٣٦ مفتاح', 1099.00, 1499.00, 400.00, HOUSE, '٦٣ لتر', None, None, None),
}
OVR = {(2,5): {'packCount': 2},
       (2,6): {'packCount': 2},
       (3,1): {'packCount': 1, 'availabilityNote': 'متاح فى بعض الفروع'},
       (3,2): {'packCount': 8},
       (3,3): {'packCount': 20},
       (3,4): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (3,6): {'availabilityNote': 'متاح فى بعض الفروع'},
       (4,2): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (4,3): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (4,6): {'packCount': 2},
       (5,2): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (5,3): {'packCount': 2},
       (5,5): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (6,1): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (6,3): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (6,6): {'packCount': 3},
       (7,1): {'packCount': 2},
       (7,2): {'unitBasis': 'لتر', 'unitType': 'حجم'},
       (7,4): {'srcBox': [18.1, 52.1, 33.2, 34.5]},
       (7,5): {'srcBox': [54.1, 52.1, 32.3, 34.5]}}
COLS = [(1.0, 32.0), (34.0, 32.0), (66.5, 31.5)]
ROWS = [(18.5, 31.0), (51.0, 30.0)]

def box(idx):
    # idx = position on the 3x2 grid (1..6)
    c = (idx - 1) % 3; r = (idx - 1) // 3
    x, w = COLS[c]; y, h = ROWS[r]
    return [x, y, w, h]

def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, save, cat, size, sv, su, up = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = START; r['endDate'] = END; r['dateText'] = DATE_TEXT
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page); r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(idx); r['pageNo'] = page; r['srcWeb'] = URL
        r['id'] = 'kz-ny-p%02d-%02d' % (page, idx)
        r['flyer'] = 'new-year-savings'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = float(save) if save else None
        r['packCount'] = None
        r['unitPrice'] = float(up) if up else None
        if up:
            r['sizeValue'] = sv; r['sizeUnit'] = su; r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
        o = OVR.get((page, idx), {})
        if o:
            r.update(o)
            if o.get('sizeValue') and not r.get('unitBasis'):
                r['unitBasis'] = 'كجم'; r['unitType'] = 'وزن'
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        out.append(r)
    return out

if __name__ == '__main__':
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        data = [o for o in data if not str(o.get('id', '')).startswith('kz-ny-')] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        for r in rows: print(r['id'], r['name'], r['price'], r['oldPrice'], r['printedSavings'], r['unitPrice'], r['srcBox'])
