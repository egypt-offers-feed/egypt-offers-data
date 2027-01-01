#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""الملاوي ستورز (Mart Ville) — عروض السنة الجديدة — ص٤٩: Elite / Saula شيكولاتة وويفر — ١٧ كارت كلها ١ كيلو (٣ صفوف × ٥ + كارتين سوبر فيينا ٨٩٫٩٩).
الكتالوج: ٣١ ديسمبر ٢٠٢٦ ← ٦ يناير ٢٠٢٧. البناء إضافي فقط (لا full replacement)."""
import json, os, sys, re
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الملاوي ستورز'
DIR = 'magazines/el-mahlawy-stores/new-year-offers-el-mahlawy-mart-ville'
URL = 'https://www.wowdeals.me/eg/el-mahlawy-stores/catalogs/new-year-offers-el-mahlawy-mart-ville'
START, END = '2026-12-31', '2027-01-06'
DATE_TEXT = '٣١ ديسمبر ٢٠٢٦ — ٦ يناير ٢٠٢٧'
CHZ = 'لحوم ودواجن وأسماك'
LB = 'لحوم باردة'
NOSZ = 'الطباعة: وزن — بدون مقاس مطبوع'
DRK = 'مشروبات'
PTA = 'مكرونة وأرز ودقيق'
MJD = 'مجمدات'
SHK = 'سكر وحلويات'

# حدود الكروت على الطبعة (٪ من الصفحة) — الصفحة مش شبكة منتظمة
BOXES = [
    [0.2, 33.6, 20.9, 16.4],
    [21.6, 33.6, 18.2, 16.4],
    [40.2, 33.6, 18.3, 16.4],
    [59.0, 33.6, 18.4, 16.4],
    [77.9, 33.6, 21.9, 16.4],
    [0.2, 50.9, 20.9, 15.3],
    [21.6, 50.9, 18.2, 15.3],
    [40.2, 50.9, 18.3, 15.3],
    [59.0, 50.9, 18.4, 15.3],
    [77.9, 50.9, 21.9, 15.3],
    [0.2, 66.7, 20.9, 16.7],
    [21.6, 66.7, 18.2, 16.7],
    [40.2, 66.7, 18.3, 16.7],
    [59.0, 66.7, 18.4, 16.7],
    [77.9, 66.7, 21.9, 16.7],
    [6.0, 83.0, 46.0, 15.0],
    [52.0, 83.0, 46.0, 15.0],
]

SZ = '١ كجم'

# (idx, name, price, cat, size, note)
ROWS = [
    (1, 'ويفر ايليت مربع شيكولاتة بيضاء ومحشو', 214.99, SHK, SZ, 'الطباعة: «شيكولاتة بيضاء ومحشو» — الجملة ناقصة على الطبعة', None),
    (2, 'سوفت شيكوهند شيكولاتة بحشو جوز الهند', 209.99, SHK, SZ, '', None),
    (3, 'كرتونة ايليت بار بحشو جوز الهند بالشيكولاتة', 214.99, SHK, SZ, '', None),
    (4, 'شيكولاتة دبل تويست بحشو كريمة الشيكولاتة', 289.99, SHK, SZ, '', None),
    (5, 'شيكولاتة دبل تويست بحشو كريمة البندق', 289.99, SHK, SZ, '', None),
    (6, 'ويفر ايليت مينى شيكولاتة بيضاء بحشو', 229.99, SHK, SZ, 'الطباعة: «شيكولاتة بيضاء بحشو» — الجملة ناقصة على الطبعة', None),
    (7, 'ويفر ايليت مينى بحشو كريمة الشيكولاتة', 229.99, SHK, SZ, '', None),
    (8, 'ويفر ايليت مربع شيكولاتة ومحشو بجوز الهند', 214.99, SHK, SZ, '', None),
    (9, 'ويفر ايليت مربع مغطى ومحشو بالشيكولاتة البيضاء', 214.99, SHK, SZ, 'العنوان العربي على الكرتين واحد «مغطى ومحشو بالشيكولاتة»؛ صورة الغلاف: Wafer filled and coated with white chocolate cream', None),
    (10, 'ويفر ايليت مربع مغطى ومحشو بالشيكولاتة', 214.99, SHK, SZ, 'صورة الغلاف: Wafer filled and coated with chocolate cream', None),
    (11, 'سولا قهوة', 189.99, SHK, SZ, '', None),
    (12, 'سولا زبدة', 189.99, SHK, SZ, '', None),
    (13, 'ويفر ايليت مينى تريل شيكولاتة', 229.99, SHK, SZ, '', None),
    (14, 'ويفر ايليت مينى شيكولاتة بحشو السودانى', 229.99, SHK, SZ, '', None),
    (15, 'ويفر ايليت مينى شيكولاتة بيضاء بحشو البرتقال', 229.99, SHK, SZ, '', None),
    (16, 'سوبر فيينا ديل تويست فواكه', 89.99, SHK, SZ, 'الطباعة: عبوة فواكه واحدة (الكارت بيوضح ٥ حلويات فواكه مشكّلة) — مش بدائل', None),
    (17, 'سوبر فيينا ديل تويست نعناع', 89.99, SHK, SZ, '', None),
]


AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
AR_OUT = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def unit_calc(size, price):
    if not size:
        return None, None, None, None, None
    t = size.translate(AR_DIGITS).replace('٫', '.').strip()
    m = re.match(r'^([0-9.]+)\s*(كجم|كيلو|جرام|جم|لتر|مل)$', t)
    if not m:
        return None, None, None, None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('كجم', 'كيلو'):
        val, su, basis, ut = v, 'kg', 'كجم', 'وزن'
    elif u in ('جم', 'جرام'):
        val, su, basis, ut = v, 'g', 'كجم', 'وزن'
    elif u == 'لتر':
        val, su, basis, ut = v, 'l', 'لتر', 'حجم'
    else:
        val, su, basis, ut = v, 'ml', 'لتر', 'حجم'
    base = val / 1000.0 if su in ('g', 'ml') else val
    return v, su, basis, ut, round(price / base, 2)


def build():
    out = []
    for i, (idx, nm, pr, cat, sz, note, pack) in enumerate(ROWS, 1):
        r = OrderedDict()
        r['store'] = STORE
        r['name'] = nm
        r['price'] = float(pr)
        r['oldPrice'] = None
        r['startDate'] = START
        r['endDate'] = END
        r['dateText'] = DATE_TEXT
        r['endType'] = 'date'
        r['category'] = cat
        r['image'] = ''
        r['size'] = sz
        r['alsoAt'] = []
        r['srcPage'] = '%s/p49' % DIR
        r['flyerFile'] = '%s/p49.jpg' % DIR
        r['srcBox'] = BOXES[idx - 1]
        r['pageNo'] = 49
        r['srcWeb'] = URL
        r['id'] = 'mahlawy-nys-p49-%02d' % i
        r['flyer'] = 'new-year-offers-el-mahlawy-mart-ville'
        r['namePrinted'] = ''
        r['printedDiscount'] = None
        r['printedSavings'] = None
        r['sizeNote'] = note
        r['packCount'] = pack
        sv, su, ub, ut, up = unit_calc(sz, pr)
        r['sizeValue'] = sv
        r['sizeUnit'] = su
        r['unitBasis'] = ub
        r['unitType'] = ut
        r['unitPrice'] = up
        r['discountCalc'] = None
        out.append(r)
    return out


if __name__ == '__main__':
    rows = build()
    p = os.path.join(HERE, 'offers.json')
    if '--apply' in sys.argv:
        data = json.load(open(p, encoding='utf-8'))
        offers = data['offers'] if isinstance(data, dict) else data
        have = {str(o.get('id', '')) for o in offers}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            sys.exit('refused: ids already present %s' % clash)
        offers.extend(rows)
        if isinstance(data, dict):
            data['offers'] = offers
            payload = data
        else:
            payload = offers
        open(p, 'w', encoding='utf-8').write(json.dumps(payload, ensure_ascii=False, separators=(',', ':')))
        print('appended', len(rows), 'total', len(offers))
    else:
        print('rows', len(rows))
        for r in rows:
            print(r['id'], r['name'], r['price'], r['size'], r['unitPrice'], r['srcBox'])
