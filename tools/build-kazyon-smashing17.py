#!/usr/bin/env python3
"""Kazyon Smashing Prices 17-21 December 2026 - rows read from the print.

Source: https://www.wowdeals.me/eg/kazyon/catalogs/smashing-prices-17-to-21-december (2 pages).
Every card prints its own badge: new price, the crossed old price and «وفرت» in pounds.
The card print is the source of truth for the name, the size and the price.

Multipacks: the card prints one size and a piece-count badge, so sizeValue is the
total (count x printed size) and unitPrice is price / total - except where that total
is not credible for the price (Oreo 250 g x 12 at 94.95 would be 31.65/kg), which is
left empty and reported instead of guessed.
"""
import json, os
here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = 'magazines/kazyon/smashing-prices-17-to-21-december'
WEB = 'https://www.wowdeals.me/eg/kazyon/catalogs/smashing-prices-17-to-21-december'
DATES = dict(startDate='2026-12-17', endDate='2026-12-21',
             dateText='العرض ساري من الخميس ١٧ ديسمبر حتى الاثنين ٢١ ديسمبر ٢٠٢٦ أو حتى نفاد الكمية (الكمية محدودة)')
# (page, id-suffix, name, price, oldPrice, printedDiscount, size, packCount,
#  sizeValue, sizeUnit, unitBasis, box, category)
R = [
 (1, 'lab',   'لبنيتا جبنة مثلثات ٤٨ ق', 244.95, 284.95, 14, '٤٨ ق', 48, None, None, None, [0, 17, 33, 40], 'ألبان وأجبان'),
 (1, 'kakao', 'بيت مشروب كاكاو ٣٠٠ جم', 89.95, 99.95, 10, '٣٠٠ جم', None, 300, 'g', 'كجم', [0, 57, 33, 40], 'مشروبات'),
 (1, 'lamar', 'لمار حليب مُحلى بطعم الفراولة أو الشوكولاتة ٢٥٠ مل', 50.0, 57.0, 12, '٢٥٠ مل × ٤', 4, 1000, 'ml', 'لتر', [34, 20, 33, 75], 'ألبان وأجبان'),
 (1, 'schw',  'شويبس أنواع مختلفة ١,٩٥ لتر', 28.95, 34.75, 17, '١,٩٥ لتر', None, 1950, 'ml', 'لتر', [67, 17, 33, 40], 'مشروبات'),
 (1, 'fox',   'فوكس عصير أنواع مختلفة ٢٥٠ مل', 21.95, 29.95, 27, '٢٥٠ مل × ٨', 8, 2000, 'ml', 'لتر', [67, 57, 33, 40], 'مشروبات'),
 (2, 'aseel', 'الأصيل دقيق ١ ك', 24.95, None, None, '١ ك', None, 1000, 'g', 'كجم', [0, 12, 50, 43], 'مكرونة وأرز ودقيق'),
 (2, 'omali', 'بيت أم علي', 34.95, 39.95, 13, '', None, None, None, None, [50, 12, 50, 43], 'سكر وحلويات'),
 (2, 'ulker', 'أوركر بسكويت شاي ٦٠ جم ٦ ق', 44.95, 59.7, 25, '٦٠ جم × ٦ ق', 6, 360, 'g', 'كجم', [0, 55, 50, 41], 'سكر وحلويات'),
 (2, 'oreo',  'أوريو مارفل بسكويت ٢٥٠ جم ١٢ ق', 94.95, 119.4, 20, '٢٥٠ جم ١٢ ق', 12, None, None, None, [50, 55, 50, 41], 'سكر وحلويات'),
]
rows = []
for pg, sfx, name, price, old, disc, size, cnt, sv, su, ub, box, cat in R:
    r = {'id': 'kazyon-sp17-p%02d-%s' % (pg, sfx), 'store': 'كازيون', 'name': name, 'price': price}
    if old is not None:
        r['oldPrice'] = old
    r.update(DATES)
    r['category'] = cat
    if size:
        r['size'] = size
    r['image'] = ''
    r['alsoAt'] = []
    r['srcPage'] = 'kazyon/smashing-prices-17-to-21-december/p%02d' % pg
    r['srcBox'] = box
    r['flyerFile'] = '%s/p%02d.jpg' % (DIR, pg)
    r['pageNo'] = pg
    r['srcWeb'] = WEB
    if disc is not None:
        r['printedDiscount'] = disc
    if cnt is not None:
        r['packCount'] = cnt
    if sv is not None:
        r['sizeValue'] = sv
        r['sizeUnit'] = su
        r['unitBasis'] = ub
        r['unitPrice'] = round(price / (sv / 1000.0), 2)
    rows.append(r)
p = os.path.join(here, 'offers.json')
data = json.load(open(p, encoding='utf-8'))
have = {r['id'] for r in data}
new = [r for r in rows if r['id'] not in have]
data.extend(new)
open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
print('builder: %d rows, %d new, total %d' % (len(rows), len(new), len(data)))
