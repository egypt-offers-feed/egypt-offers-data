#!/usr/bin/env python3
"""رنين — New Year Samsung Mobile Offers (٢٩→٣٠ ديسمبر ٢٠٢٦): ٦ صفحات، ٥ صفوف.

p01 is the cover (قسط بترايل زيرو + كاش باك، من غير منتج ولا سعر) -> skipped.
Every other page is one phone: photo in the middle, the old price struck in
small grey above the red selling price at the bottom-left, and the model name
printed bottom-right in English with the storage config under it. The red
«١ سنة ضمان» badge sits at the right of every page.

p02-p04 print a bundle line under the storage («+ Clear Magnet Case power
Adapter + Galaxy Watch 9 +») — that goes in sizeNote, never in the name.
"""
import json, os, sys, importlib.util
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('nk', os.path.join(HERE, 'tools', 'normalize-keys.py'))
nk = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nk)

SLUG = 'new-year-samsung-mobile-offers'
DIR = 'magazines/raneen/' + SLUG
KEY = 'raneen/' + SLUG
URL = 'https://www.wowdeals.me/eg/raneen/catalogs/new-year-samsung-mobile-offers'
START = '2026-12-29'
END = '2026-12-30'
DATE_TEXT = 'عروض يناير عندنا وأكتر — من ٢٩ إلى ٣٠ ديسمبر ٢٠٢٦'
STORE = 'رنين'
BRANCH = 'كل فروع رنين (٤٩ فرع) — من صفحة العرض؛ مفيش قائمة فروع مطبوعة على الصفحات'
BUNDLE = 'مع الموبايل: كفر Clear Magnet + شاحن + ساعة Galaxy Watch 9 + ضمان سنة'
WARRANTY = 'ضمان سنة'

BOX = [1.5, 8.0, 97.0, 90.0]

# name, price, old, page, size, sizeNote
ROWS = [
    ('SAMSUNG Galaxy Z Fold 8 Ultra 12GB / 256GB', 144999.00, 150049.00, 2, '١٢/٢٥٦ جيجا', BUNDLE),
    ('SAMSUNG Galaxy Z Fold 8 12GB / 512GB', 142999.00, 147999.00, 3, '١٢/٥١٢ جيجا', BUNDLE),
    ('SAMSUNG Galaxy Z Fold 8 12GB / 256GB', 128999.00, 133749.00, 4, '١٢/٢٥٦ جيجا', BUNDLE),
    ('SAMSUNG Galaxy S26 Ultra 12GB / 512GB', 81999.00, 95599.00, 5, '١٢/٥١٢ جيجا', WARRANTY),
    ('SAMSUNG Galaxy S26 FE 5G 8GB / 512GB', 53499.00, 60749.00, 6, '٨/٥١٢ جيجا', WARRANTY),
]


def build():
    out = []
    seen = {}
    for (name, price, old, page, size, note) in ROWS:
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
        row['category'] = 'إلكترونيات'
        row['image'] = ''
        row['size'] = size
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, page)
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, page)
        row['srcBox'] = list(BOX)
        row['pageNo'] = page
        row['srcWeb'] = URL
        row['id'] = 'raneen-nysam-p%02d-%02d' % (page, seen[page])
        row['flyer'] = 'raneen-' + SLUG
        row['printedDiscount'] = None
        row['packCount'] = None
        row['sizeValue'] = None
        row['sizeUnit'] = None
        row['unitBasis'] = None
        row['unitType'] = None
        row['unitPrice'] = None
        row['discountCalc'] = round((old - price) * 100.0 / old, 1)
        row['sizeNote'] = note
        row['branchNote'] = BRANCH
        row['availabilityNote'] = 'حتى نفاد الكمية'
        row['productKey'] = nk.key_for(row)
        out.append(row)
    return out


if __name__ == '__main__':
    rows = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        off_path = os.path.join(HERE, 'offers.json')
        offers = json.load(open(off_path, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('raneen-nysam-')]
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
            print(r['id'], r['name'], r['price'], '/', r['oldPrice'], '|', r['size'], '| calc', r['discountCalc'], '|', r['productKey'])
        print('rows %d' % len(rows), file=sys.stderr)
