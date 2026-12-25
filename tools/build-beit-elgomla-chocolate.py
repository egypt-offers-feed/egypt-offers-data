#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيت الجملة: chocolate-festival — «مهرجان الشوكولاتة» — ٣٥ صف على ٦ صفحات.

المصدر: https://www.wowdeals.me/eg/beit-elgomla/catalogs/chocolate-festival
        ٧ صفحات، Start Date 25 Dec 2026 · End Date 07 Jan 2027 (صفحة المصدر)،
        والفوتر على كل صفحة: «هذه العروض سارية في جميع فروعنا من يوم 2026/12/25
        وحتى يوم 2027/1/7 أو حتى نفاذ الكمية» — ١٣ يوم، ساري.

ص١ غلاف «CHOCOLATE Festival» بدون منتج.
ص٢–٧: كروت بيضاء، شبكة عمودين × ٣ صفوف؛ ص٢ آخر صف كارت عريض واحد بعرض الصفحة.
كل كارت: اسم + وزن مطبوع تحت الصورة، وبادج أحمر بالسعر الحالي وسعره القديم مشطوب
على يمينه — يعني oldPrice مطبوع لكل كارت.

الوزن: القيمة المطبوعة على الكارت هي وزن القطعة. لما الكارت يطبع شرنك بعدد قطع
(«*٣ ق» / «*٥ ق» / «(٤+١)») الحقل sizeValue = الإجمالي (الوزن × العدد) وpackCount =
العدد المطبوع، وسعر الوحدة على الإجمالي (زي صفوف الراية w16 وطقم الأكواب في رنين).

كارت واحد (ص٦ يمين فوق) مطبوع عليه «دارك ٨٠٪» بدون وزن → size فاضي والسبب في sizeNote.

الصور مرفوعة ومتحقق منها على الريموت في 5f92386 قبل إضافة أي صف.
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيت الجملة'
SLUG = 'beit-elgomla/chocolate-festival'
DIR = 'magazines/' + SLUG
START, END = '2026-12-25', '2027-01-07'
SRC = 'https://www.wowdeals.me/eg/beit-elgomla/catalogs/chocolate-festival'
DT = 'من ٢٥ ديسمبر ٢٠٢٦ إلى ٧ يناير ٢٠٢٧'
CAT = 'حلويات'
AVAIL = 'حتى نفاد الكمية'

# (page, slot, name, price, oldPrice, size, sizeValue(g), packCount, sizeNote)
CARDS = [
    # ---- ص٢: أربع كروت + كارت عريض تحت
    (2, 1, 'جالاكسي شيكولاته ساده ٣٦ جم (٤+١) شرنك', 145.00, 149.00, '٣٦ جم × ٥', 180, 5,
     'الشرنك ٤+١ = ٥ قطع (٤ مدفوعة + ١ هدية) — ١٨٠ جم مطبوع على العبوة'),
    (2, 2, 'سنيكرز شيكولاته نوجا كراميل ٤٠ جم شرنك *٣ ق', 100.00, 106.00, '٤٠ جم × ٣', 120, 3, None),
    (2, 3, 'ام اند امز شوكولاتة ٤٥ جم', 120.00, 125.00, '٤٥ جم', 45, None, None),
    (2, 4, 'سنيكرز شيكولاته نوجا كراميل ٢٣ جم شرنك *٥ ق', 100.00, 103.00, '٢٣ جم × ٥', 115, 5, None),
    (2, 5, 'تويکس شيكولاته بسكويت كراميل ٥٠ جم شرنك *٣ ق', 90.00, 95.00, '٥٠ جم × ٣', 150, 3, None),
    # ---- ص٣
    (3, 1, 'سلبريشنز شيكولاته ميني أطعم ٣٤٠ جم', 405.00, 430.00, '٣٤٠ جم', 340, None, None),
    (3, 2, 'سلبريشنز شيكولاته ميني أطعم ٣١٦ جم', 225.00, 239.00, '٣١٦ جم', 316, None, None),
    (3, 3, 'ام اند امز شوكولاته - سوداني ٨٢ جم', 115.00, 119.00, '٨٢ جم', 82, None, None),
    (3, 4, 'سلبريشنز شيكولاته ميني أطعم ٥٠٠ جم', 760.00, 825.00, '٥٠٠ جم', 500, None, None),
    (3, 5, 'ام اند امز شوكولاته - سوداني ١٥٠ جم', 190.00, 194.00, '١٥٠ جم', 150, None, None),
    (3, 6, 'باونتي شيكولاته جوز هند ٥٠ جم شرنك *٣ ق', 115.00, 117.00, '٥٠ جم × ٣', 150, 3, None),
    # ---- ص٤
    (4, 1, 'سنيكرز شيكولاته نوجا كراميل ٧٠ جم', 70.00, 73.00, '٧٠ جم', 70, None, None),
    (4, 2, 'باونتي شيكولاته جوز هند ٥٠ جم', 45.00, 47.00, '٥٠ جم', 50, None, None),
    (4, 3, 'كيت كات شيكولاته ٢ طوب ١٧.٧ جم', 17.50, 18.50, '٢ طوب ١٧.٧ جم', 17.7, 2,
     '٢ طوب في العبوة — ١٧.٧ جم مطبوع للعبوة كاملة، مش للطوب الواحد'),
    (4, 4, 'جالاكسي شيكولاته حليب ٥٦ جم', 60.00, 62.00, '٥٦ جم', 56, None, None),
    (4, 5, 'كيت كات شانكي احمر ٤٠ جم', 44.00, 45.50, '٤٠ جم', 40, None, None),
    (4, 6, 'كيندر جوي شيكولاته ٢٠ جم بنين - بنات', 54.00, 55.00, '٢٠ جم', 20, None, None),
    # ---- ص٥
    (5, 1, 'هيرشيز شيكولاته بار ٤٠ جم أنواع', 78.00, 86.00, '٤٠ جم', 40, None, None),
    (5, 2, 'هيرشيز كيسيز شوكولاته ١٠٠ جم أنواع', 245.00, 295.00, '١٠٠ جم', 100, None, None),
    (5, 3, 'هيرشيز كيسيز شوكولاته ٣٢٥ جم أنواع', 615.00, 795.00, '٣٢٥ جم', 325, None, None),
    (5, 4, 'هيرشيز كيسيز سبيشيال سيليكشن ١٠٠ جم', 270.00, 305.00, '١٠٠ جم', 100, None, None),
    (5, 5, 'روسا دبوس دجاج شيكولاتة ٥٠ جم أنواع', 90.00, 100.00, '٥٠ جم', 50, None, None),
    (5, 6, 'سنيكرز اكستريم نوجا كراميل مكسرات ٤٠ جم', 40.00, 42.00, '٤٠ جم', 40, None, None),
    # ---- ص٦
    (6, 1, 'روشين شيكولاتة دارك ٥٦٪ ٨٥ جم', 125.00, 177.75, '٨٥ جم', 85, None, None),
    (6, 2, 'روشن شيكولاتة دارك ٨٠٪', 155.00, 220.00, '', None, None,
     'الوزن مش مطبوع على الكارت (دارك ٨٠٪ بس) — سيبنا size فاضي'),
    (6, 3, 'فري ميلك تشوكليت ٨٥ جم أنواع', 58.00, 74.00, '٨٥ جم', 85, None, None),
    (6, 4, 'روشن شيكولاتة بابلبي حليب - غامق ٨٠ جم', 86.00, 122.50, '٨٠ جم', 80, None, None),
    (6, 5, 'ماندولين ويفر ٣٣ جم', 8.50, 9.25, '٣٣ جم', 33, None, None),
    (6, 6, 'كادبوري شيكولاته فليك ٢٨ جم', 40.00, 42.00, '٢٨ جم', 28, None, None),
    # ---- ص٧
    (7, 1, 'شوكولاتة سي دي ام اكياس ١٥٦ جم أنواع', 155.00, 199.00, '١٥٦ جم', 156, None, None),
    (7, 2, 'سويس فرو شوكولاتة ٤٠ جم أنواع', 64.00, 70.00, '٤٠ جم', 40, None, None),
    (7, 3, 'سويس فرو شوكولاتة ٩٠ جم أنواع', 114.00, 125.00, '٩٠ جم', 90, None, None),
    (7, 4, 'سويس فرو شوكولاتة بلوند كنافة بكريمة الفستق ٤٨ جم', 68.50, 75.00, '٤٨ جم', 48, None, None),
    (7, 5, 'شيكولاتة نيترشين كينج شيكولاتة ٨٠ جم أنواع', 74.00, 78.00, '٨٠ جم', 80, None, None),
    (7, 6, 'هيرشيز شوكولاتة ريسيز بالحبيبات ٤٣ جم', 74.00, 78.00, '٤٣ جم', 43, None, None),
]

ROW_Y = {1: (22.4, 21.4), 2: (45.0, 21.4), 3: (67.6, 21.5)}
COL = {1: (6.9, 41.6), 2: (51.5, 41.6)}


def box(page, slot):
    if page == 2 and slot == 5:          # الكارت العريض آخر ص٢
        return [6.9, 67.6, 86.2, 21.5]
    row = (slot + 1) // 2
    col = 1 if slot % 2 else 2
    y, h = ROW_Y[row]
    x, w = COL[col]
    return [x, y, w, h]


def pkey(name, size):
    k = re.sub(r'[\s\-–—.,،:()\[\]/\\*+%٪]', '', name)
    return k + '|' + re.sub(r'[\s]', '', size or '')


def build():
    out = []
    for (page, slot, name, price, old, size, sval, pc, note) in CARDS:
        row = OrderedDict()
        row['id'] = 'beitelgomla-choc-p%02d-%02d' % (page, slot)
        row['store'] = STORE
        row['name'] = name
        row['price'] = float(price)
        row['oldPrice'] = float(old)
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DT
        row['endType'] = 'date'
        row['category'] = CAT
        row['image'] = ''
        row['size'] = size
        row['sizeValue'] = None if sval is None else float(sval)
        row['sizeUnit'] = None if sval is None else 'g'
        row['unitBasis'] = None if sval is None else 'كجم'
        row['unitType'] = None if sval is None else 'وزن'
        row['unitPrice'] = None if sval is None else round(price * 1000.0 / sval, 2)
        row['packCount'] = pc
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (SLUG, page)
        row['pageNo'] = page
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = box(page, slot)
        row['srcWeb'] = SRC
        row['printedDiscount'] = None
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        row['availabilityNote'] = AVAIL
        row['productKey'] = pkey(name, size)
        if note:
            row['sizeNote'] = note
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        clash = [r['id'] for r in rows if r['id'] in have]
        if clash:
            print('CLASH', clash); sys.exit(1)
        data.extend(rows)
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d -> %d' % (len(rows), len(data)))
    else:
        print('dry %d rows' % len(rows))
        for r in rows:
            print(r['id'], r['name'], r['price'], r['oldPrice'], r['size'], r['sizeValue'],
                  r['packCount'], r['unitPrice'], r['srcBox'])
