#!/usr/bin/env python3
"""الراية ماركت — Meat & Poultry / عروض منتصف الأسبوع (٢٨→٣٠ ديسمبر ٢٠٢٦): ٦ صفحات، ٦ صفوف.

One product per page: the price tag sits top-left (old price struck above the
red selling price, no discount badge anywhere), the product photo fills the
middle, and the Arabic name is printed at the bottom under a red rule. The
branch list is printed in the footer of every page.

Branches: the footer prints 7 branches (زقازيق الجلاء – الوفاء والأمل – المعادي –
المنيا الأطباء – المنيا الجديدة – أسيوط – سوهاج مصنوعات). The wowdeals page says
«6 branche(s)», so the printed footer is what goes on the rows.
"""
import json, os, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLUG = 'meat-poultry-offers'
DIR = 'magazines/alrayah-market/' + SLUG
KEY = 'alrayah-market/' + SLUG
URL = 'https://www.wowdeals.me/eg/alrayah-market/catalogs/meat-poultry-offers'
START = '2026-12-28'
END = '2026-12-30'
DATE_TEXT = 'من ٢٨ إلى ٣٠ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية (عروض منتصف الأسبوع — الراية ماركت)'
STORE = 'الراية ماركت'
BRANCH = ('العروض سارية على فروع: زقازيق الجلاء – الوفاء والأمل – المعادي – المنيا الأطباء – '
          'المنيا الجديدة – أسيوط – سوهاج مصنوعات (٧ فروع مطبوعة في فوتر كل صفحة)')

BOX = [2.5, 2.5, 95.0, 91.0]

# name, printed(english n/a), price, old, page, category, size, sizeValue,
# sizeUnit, unitBasis, unitType, packCount
ROWS = [
    ('كباب حلة برازيلي مستورد ١ كجم', 349.95, 399.95, 1, 'لحوم ودواجن وأسماك',
     '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('افخاد رومى فريش ١ كجم', 129.95, 147.25, 2, 'لحوم ودواجن وأسماك',
     '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('فيليه دجاج ١ كجم', 194.95, 219.95, 3, 'لحوم ودواجن وأسماك',
     '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('وراك دجاج بالعظم ١ كجم', 74.95, 89.95, 4, 'لحوم ودواجن وأسماك',
     '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('لحم كندوز بلدى / كتف ١ كجم', 469.95, 533.25, 5, 'لحوم ودواجن وأسماك',
     '١ كجم', 1000, 'g', 'كجم', 'وزن', None),
    ('سمان جامبو طبق ٢ قطعة', 139.95, 159.95, 6, 'لحوم ودواجن وأسماك',
     '٢ قطعة', 2, 'pcs', 'قطعة', 'عدد', 2),
]


def build():
    out = []
    seen = {}
    for (name, price, old, page, cat, size, sval, sunit, basis, utype, pack) in ROWS:
        seen[page] = seen.get(page, 0) + 1
        row = OrderedDict()
        row['store'] = STORE
        row['name'] = name
        row['price'] = price
        row['oldPrice'] = old
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['endType'] = 'date'
        row['category'] = cat
        row['image'] = ''
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(BOX)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'alrayah-mp-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'alrayah-' + SLUG
        row['printedDiscount'] = None
        row['printedSavings'] = None
        row['packCount'] = pack
        row['sizeValue'] = sval
        row['sizeUnit'] = sunit
        row['unitBasis'] = basis
        row['unitType'] = utype
        row['unitPrice'] = (round(price / sval * (1000.0 if sunit in ('g', 'ml') else 1.0), 2)
                            if sval else None)
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        row['branchNote'] = BRANCH
        row['availabilityNote'] = 'حتى نفاد الكمية'
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('alrayah-mp-')]
        offers.extend(rows)
        with open(off_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))
        idx_path = os.path.join(HERE, 'magazines/index.json')
        with open(idx_path, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', 6), ('start', START), ('end', END),
            ('srcWeb', URL), ('store', STORE),
        ])
        with open(idx_path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        for r in rows:
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'],
                  '| unit', r['unitPrice'], '| calc', r['discountCalc'])
        print('rows %d' % len(rows), file=sys.stderr)
