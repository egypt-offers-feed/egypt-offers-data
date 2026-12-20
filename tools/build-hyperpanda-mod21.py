#!/usr/bin/env python3
"""هايبر بنده — عروض يوم الاثنين / Monday One-Day Deals — ٢١ ديسمبر ٢٠٢٦ (٩ صفحات).

المصدر: https://www.wowdeals.me/eg/hyper-panda/catalogs/monday-one-day-deals
        (٩ صفحات، من ٢١ إلى ٢١ ديسمبر ٢٠٢٦، ٦ فروع، «while stocks last» — من صفحة الكتالوج)

ص١ غلاف «عروض يوم الاثنين» بدون منتج. الصفحات ٢–٩ فيها كل واحدة منتج واحد:
تاج السعر فوق في النص (بادج أخضر + السعر الأبيض + الشريط الأصفر المشطوب)،
واسم المنتج تحته، وصورة المنتج في النص، ولوجو «عروض يوم الاثنين» يمين.
البادج الأخضر إما نسبة («29% وفر») أو مبلغ («800 EGP وفر») — المبلغ بيتسجل في
printedSavings والنسبة في printedDiscount.

بادج «١ قطعة» الأزرق/الأصفر = حد أقصى قطعة لكل عميل → promoNote.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'monday-one-day-deals'
DIR = 'magazines/hyper-panda/' + SLUG
SRC = 'hyper-panda/' + SLUG
KEY = 'hyper-panda/' + SLUG
WEB = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/monday-one-day-deals'
DAY = '2026-12-21'
DATE_TEXT = 'عرض يوم واحد — الاثنين ٢١ ديسمبر ٢٠٢٦'
STORE = 'هايبر بنده'
BOX = [5.0, 8.0, 87.0, 84.0]

ONE_PIECE = '١ قطعة فقط لكل عميل'

# page, name, price, old, printed %, printed savings, category, size, sizeValue,
# sizeUnit, unitBasis, unitType, promoNote, packCount, packSize, packUnit
ROWS = [
    (2, 'تورنيدو هاند بلندر ١٠٠٠ واط + محضرة طعام', 3199.95, 3999.95, None, 800,
     'منزل وأجهزة', '—', None, None, None, None, ONE_PIECE, None, None, None),
    (3, 'الفتال بطانية كبيرة دبل سادة أشكال', 999.95, 1399.95, 29, None,
     'مفروشات', '—', None, None, None, None, '', None, None, None),
    (4, 'أي سي مناديل وجه ٥٠ منديل × ٣ قطع', 54.95, 79.95, 31, None,
     'مناديل وورقيات', '٥٠ منديل × ٣ قطع', 150, 'pcs', 'قطعة', 'عدد', '', 3, 50, 'منديل'),
    (5, 'ابو عوف قهوة محوج ١٠٠ جم/انواع', 119.95, 168.50, 29, None,
     'بقالة', '١٠٠ جم', 100, 'g', 'كجم', 'وزن', ONE_PIECE, None, None, None),
    (6, 'ملوكن ناجتس دجاج ١ كجم', 134.95, 229.95, 41, None,
     'مجمدات', '١ كجم', 1000, 'g', 'كجم', 'وزن', '', None, None, None),
    (7, 'فرانكس استربس بريميوم عادي أو حار ٩٠٠ جم', 259.95, 309.95, 16, None,
     'مجمدات', '٩٠٠ جم', 900, 'g', 'كجم', 'وزن', '', None, None, None),
    (8, 'بطاطس ١ كجم', 26.95, 34.95, 23, None,
     'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', '', None, None, None),
    (9, 'حلوه زيت عباد ٤٫٥ لتر', 494.95, 528.50, None, 34,
     'زيوت وسمن', '٤٫٥ لتر', 4500, 'ml', 'لتر', 'حجم', '', None, None, None),
]


def build():
    out = []
    for (page, name, price, old, pct, save, cat, size,
         sval, sunit, basis, utype, promo, pc, psize, punit) in ROWS:
        row = OrderedDict()
        row['id'] = 'panda-mod21-p%02d-1' % page
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = DAY
        row['endDate'] = DAY
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        if sunit == 'pcs':
            row['qtyText'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (SRC, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(BOX)
        row['pageNo'] = page
        row['srcWeb'] = WEB
        row['sizeValue'] = None if sval is None else float(sval)
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        if sval is None:
            row['unitPrice'] = None
        elif sunit in ('pcs', 'kg', 'l'):
            row['unitPrice'] = round(price / float(sval), 2)
        else:
            row['unitPrice'] = round(price / float(sval) * 1000.0, 2)
        if pc:
            row['packCount'] = pc
            row['packSize'] = psize
            row['packUnit'] = punit
        row['printedDiscount'] = pct
        row['printedSavings'] = save
        if promo:
            row['promoNote'] = promo
        row['availabilityNote'] = 'حتى نفاد الكمية'
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        if sval is None:
            row['no_unit'] = True
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('panda-mod21-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 9), ('start', DAY), ('end', DAY),
            ('srcWeb', WEB), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows %d' % len(rows), file=sys.stderr)
