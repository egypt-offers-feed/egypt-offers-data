#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""خير زمان — «سوبر توفير» عروض رأس السنة (kheir-zaman/new-year-super-savings).
٢٠ صفحة · ١–١٥ يناير ٢٠٢٧ · شبكة ٤ أعمدة × ٣ صفوف = ١٢ كارت في الصفحة.
فورمات الكارت: دايرة حمرا/صفرا «وفّر X ج» + صورة + الاسم والمقاس + سعر قديم مشطوب + سعر كبير.
الشارة بالجنيه (مش نسبة) → printedSavings، وprintedDiscount فاضي.
كل كارت مطبوع = صف. --apply يضيف الجديد بس (مفيش full replacement)."""
import json, os, sys
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'خير زمان'
DIR = 'magazines/kheir-zaman/new-year-super-savings'
URL = 'https://www.wowdeals.me/eg/kheir-zaman/catalogs/new-year-super-savings'
START, END = '2027-01-01', '2027-01-15'
DATE_TEXT = '١ يناير ٢٠٢٧ — ١٥ يناير ٢٠٢٧'
FLYER = 'سوبر توفير — عروض رأس السنة ٢٠٢٧'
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
AVAIL = 'متاح فى بعض الفروع'

# (page, idx) -> (name, price, oldPrice, saveEGP, category, size, sizeValue, sizeUnit, unitPrice)
P = {
 (1,1): ('لحم كندوز للخضار فريش ١ كيلو', 405.99, 486.99, 81.00, MEAT, '١ كيلو', 1000.0, 'g', 405.99),
 (1,2): ('لحم دوش كندوز فريش ١ كيلو', 409.99, 474.99, 65.00, MEAT, '١ كيلو', 1000.0, 'g', 409.99),
 (1,3): ('كبدة كندوز امريكي مجمدة ١ كيلو', 196.99, 233.99, 37.00, MEAT, '١ كيلو', 1000.0, 'g', 196.99),
 (1,4): ('اوراك دجاج جولي ١ كيلو', 104.99, 135.99, 31.00, MEAT, '١ كيلو', 1000.0, 'g', 104.99),
 (1,5): ('مسحوق غسالات اتوماتيك اريال ٩ كيلو', 499.00, 580.00, 81.00, CLEAN, '٩ كيلو', 9000.0, 'g', 55.44),
 (1,6): ('سكر ابيض بانه ١ كيلو', 27.50, 43.99, 16.49, GROC, '١ كيلو', 1000.0, 'g', 27.50),
 (1,7): ('لبن ألبانا ٤٥٠ جرام', 17.99, 19.99, 2.00, DAIRY, '٤٥٠ جرام', 450.0, 'g', 39.98),
 (1,8): ('جبن افانتي تتراباك فيتا طبيعي ٥٠٠ جرام', 74.99, 94.99, 20.00, DAIRY, '٥٠٠ جرام', 500.0, 'g', 149.98),
 (1,9): ('فراولة ٥٠٠ جرام', 28.99, 49.99, 21.00, VEG, '٥٠٠ جرام', 500.0, 'g', 57.98),
 (1,10): ('برتقال بصرة شبكة ٢ كيلو', 24.99, 49.99, 25.00, VEG, '٢ كيلو', 2000.0, 'g', 12.50),
 (1,11): ('ليمون إيطالي ١ كيلو', 17.99, 39.99, 22.00, VEG, '١ كيلو', 1000.0, 'g', 17.99),
 (1,12): ('خس كابوتشا ١ قطعة', 9.90, 19.99, 10.00, VEG, '١ قطعة', None, None, None),
}

OVR = {
 (1,12): {'packCount': 1, 'availabilityNote': AVAIL},
 (1,1): {'availabilityNote': AVAIL}, (1,2): {'availabilityNote': AVAIL},
 (1,3): {'availabilityNote': AVAIL}, (1,4): {'availabilityNote': AVAIL},
 (1,9): {'availabilityNote': AVAIL}, (1,10): {'availabilityNote': AVAIL},
 (1,11): {'availabilityNote': AVAIL},
}

COLS = [(3.0, 21.0), (27.0, 20.5), (51.0, 21.0), (75.0, 21.0)]
ROWS = [(18.5, 23.0), (44.5, 23.0), (70.0, 23.5)]
ROW_PAGE = {}


def box(page, idx):
    c = (idx - 1) % 4
    r = (idx - 1) // 4
    x, w = COLS[c]
    y, h = ROW_PAGE.get(page, ROWS)[r]
    return [x, y, w, h]


def build():
    out = []
    for (page, idx) in sorted(P):
        name, price, old, save, cat, size, sv, su, up = P[(page, idx)]
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = name
        r['price'] = float(price)
        r['oldPrice'] = float(old) if old else None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = cat
        r['image'] = ''
        r['size'] = size
        r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (DIR, page)
        r['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        r['srcBox'] = box(page, idx)
        r['pageNo'] = page
        r['srcWeb'] = URL
        r['id'] = 'kz-super-p%02d-%02d' % (page, idx)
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
        o = OVR.get((page, idx), {})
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
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['printedSavings'], r['unitPrice'], r['srcBox'])
