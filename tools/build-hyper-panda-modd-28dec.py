#!/usr/bin/env python3
"""هايبر بنده — Monday One-Day Deals (٢٨ ديسمبر ٢٠٢٦ فقط): ١٠ صفحات، ٩ صفوف.

Layout: red cover on p01, then one product per page. Every product page prints
the badge block at the top centre (a green «وفر N%» or «وفر N EGP» chip, the
selling price, and the old price struck in a yellow bar), the Arabic + English
name under it, and the product photo below.

Judgement calls:
  p05 تفاح أصفر — badge 41% but 104.95 → 64.95 is 38.1%; p06 تفاح أحمر — badge
  38% but 109.95 → 64.95 is 40.9%. The two badges look swapped on the print, so
  both keep printedDiscount null and discountCalc keeps the computed figure
  (main's rule 26 Dec 12:34).
  p09 prints an absolute saving («وفر 1500 EGP»), not a percentage: printedSavings
  1500, printedDiscount null.
  p04 prints the weight as a range (١٠٠٠-١١٠٠ جم): sizeValue on the lower bound,
  sizeNote explains it.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'monday-one-day-deals-1'
DIR = 'magazines/hyper-panda/' + SLUG
KEY = 'hyper-panda/' + SLUG
URL = 'https://www.wowdeals.me/eg/hyper-panda/catalogs/monday-one-day-deals-1'
DAY = '2026-12-28'
DATE_TEXT = '٢٨ ديسمبر ٢٠٢٦ فقط (عروض يوم الاتنين — هايبر بنده)'
STORE = 'هايبر بنده'
BRANCH = ('كل فروع هايبر بنده الستة: مدينة نصر (مكرم عبيد وركون بلازا) · المعادي (برج دلة) · '
          'الرحاب (جيت واي مول) · ٦ أكتوبر (الحرية) · العبور (سلمان الفارسي) — من صفحة العرض، '
          'مفيش تحديد فروع مطبوع على الصفحات')

BOX = [7.0, 9.0, 86.0, 87.0]
BOX9 = [5.0, 9.0, 90.0, 87.0]

# name, printed, price, old, printed %, page, box, category, size, sizeValue,
# sizeUnit, unitBasis, unitType, packCount, sizeNote, specs, printedSavings
ROWS = [
    ('حلوه زيت خليط ١ لتر', 'Helwa Mixed Oil 1L',
     89.95, 99.95, 10, 2, BOX, 'زيوت وسمن', '١ لتر', 1000, 'ml', 'لتر', 'حجم', None, None, None, None),
    ('بطاطس ١ كجم', 'Potato 1Kg',
     22.95, 36.95, 38, 3, BOX, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None, None, None),
    ('وادي فود دجاج مجمد ١٠٠٠-١١٠٠ جم', 'Wadi Food Frozen Chicken 1000-1100gm',
     149.95, 189.95, 21, 4, BOX, 'لحوم ودواجن وأسماك', '١٠٠٠-١١٠٠ جم', 1000, 'g', 'كجم', 'وزن', None,
     'المقاس مطبوع كمدى ١٠٠٠-١١٠٠ جم؛ sizeValue على الحد الأدنى', None, None),
    ('تفاح أصفر ١ كجم', 'Yellow Apple 1Kg',
     64.95, 104.95, None, 5, BOX, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None,
     'البادج مطبوع ٤١٪ والحساب ٣٨٫١٪ (يبدو مبادل مع ص٦)؛ printedDiscount فاضي', None, None),
    ('تفاح أحمر ١ كجم', 'Red Apple 1Kg',
     64.95, 109.95, None, 6, BOX, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None,
     'البادج مطبوع ٣٨٪ والحساب ٤٠٫٩٪ (يبدو مبادل مع ص٥)؛ printedDiscount فاضي', None, None),
    ('تفاح سكري ١ كجم', 'Sukkary Apple 1Kg',
     64.95, 104.95, 38, 7, BOX, 'خضار وفاكهة', '١ كجم', 1000, 'g', 'كجم', 'وزن', None, None, None, None),
    ('فاين فلافي مناديل وجه ٤ قطع', 'Fine Fluffy Facial Tissues 80×4',
     139.95, 167.95, 17, 8, BOX, 'مناديل وورقيات', '٤ قطع', 4, 'pcs', 'قطعة', 'عدد', 4,
     'الكابشن مطبوع «٤٨٠ منديل ٤ قطع»؛ العبوة مطبوع عليها «عرض خاص ٤ عبوات»',
     ['٤ عبوات', '٤٨٠ منديل'], None),
    ('كولداير مبرد مياه ٢ حنفية اسود', 'Koldair Water Dispenser 2 Taps Black',
     6499.00, 7999.00, None, 9, BOX9, 'منزل وأجهزة', '—', None, None, None, None, None,
     'الكارت مش مطبوع عليه مقاس',
     ['٢ حنفية', '٣٫٣ لتر بارد', '١ لتر ساخن', 'اسود', 'Koldair', 'ضمان ٢ سنة'], 1500),
    ('بنده طقم طهي غير لاصق ١١ قطعة مشكل', 'Panda Non-Stick Cookware Set 11 Pcs',
     1699.95, 2510.95, 32, 10, BOX, 'منزل وأجهزة', '١١ قطعة', 11, 'pcs', 'قطعة', 'عدد', 11,
     None, ['١١ قطعة مشكل'], None),
]


def build():
    out = []
    seen = {}
    for (name, printed, price, old, badge, page, box, cat, size, sval, sunit,
         basis, utype, pack, sizenote, specs, savings) in ROWS:
        seen[page] = seen.get(page, 0) + 1
        row = OrderedDict()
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
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(box)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'panda-modd-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'hyper-panda-' + SLUG
        row['namePrinted'] = printed
        row['printedDiscount'] = badge
        row['printedSavings'] = savings
        row['packCount'] = pack
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        row['unitPrice'] = (round(price / sval * (1000.0 if sunit in ('g', 'ml') else 1.0), 2)
                            if sval else None)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        if sizenote:
            row['sizeNote'] = sizenote
        if specs:
            row['specs'] = specs
        row['branchNote'] = BRANCH
        row['availabilityNote'] = 'حتى نفاد الكمية'
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('panda-modd-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 10), ('start', DAY), ('end', DAY),
            ('srcWeb', URL), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'],
                  '| unit', r['unitPrice'], '| disc', r['printedDiscount'], r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
