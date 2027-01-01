#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم — ٣ كتالوجات صغيرة (١←٣ يناير ٢٠٢٧)."""
import json, os, sys, re
from collections import OrderedDict
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'بيم'
GROC='بقالة'; PANTRY='معلبات وعطارة'; DAIRY='ألبان وأجبان'; SWEET='سكر وحلويات'
FROZ='مجمدات'; OIL='زيوت وسمن'; DRINK='مشروبات'; PAPER='مناديل وورقيات'; CARE='العناية الشخصية'


AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
def unit_calc(size, price):
    """(sizeValue, sizeUnit, unitBasis, unitType, unitPrice)"""
    if not size: return None, None, None, None, None
    t = size.translate(AR_DIGITS).replace('٫', '.').strip()
    m = re.match(r'^([0-9.]+)\s*(كجم|كيلو|جم|لتر|مل)$', t)
    if not m: return None, None, None, None, None
    v = float(m.group(1)); u = m.group(2)
    if u in ('كجم', 'كيلو'): val, su, basis, ut = v, 'kg', 'كجم', 'وزن'
    elif u == 'جم': val, su, basis, ut = v, 'g', 'كجم', 'وزن'
    elif u == 'لتر': val, su, basis, ut = v, 'l', 'لتر', 'حجم'
    else: val, su, basis, ut = v, 'ml', 'لتر', 'حجم'
    base_val = val/1000.0 if su in ('g', 'ml') else val
    return v, su, basis, ut, round(price/base_val, 2)

CATS = [
 dict(slug='super-savings-household-essentials', pages=1, start='2026-12-31', end='2027-01-03',
      dateText='٣١ ديسمبر ٢٠٢٦ — ٣ يناير ٢٠٢٧', idp='bim-ssh'),
 dict(slug='weekend-cooking-oil-ghee-tomato-paste', pages=2, start='2027-01-01', end='2027-01-03',
      dateText='١ يناير — ٣ يناير ٢٠٢٧', idp='bim-woil'),
 dict(slug='weekend-pantry-essentials', pages=1, start='2027-01-01', end='2027-01-03',
      dateText='١ يناير — ٣ يناير ٢٠٢٧', idp='bim-wpan'),
]
# (catalogue index, page, idx) -> (name, price, oldPrice, category, size, printedDiscount%, box, extra)
P = {
 (0,1,1): ('سيدم زيت زيتون بكر ممتاز ٥٠٠ مل', 239.95, 275.95, OIL, '٥٠٠ مل', 13, [0,8,30,36], {}),
 (0,1,2): ('جوسي بلس نكتار انواع ١ لتر', 29.95, 37.95, DRINK, '١ لتر', 21, [31,8,36,36], {}),
 (0,1,3): ('جوسي بلس نكتار دوم ١ لتر', 32.50, 39.95, DRINK, '١ لتر', None, [67.5,8,32.5,36], {}),
 (0,1,4): ('دومتي موزاريلا مبشورة ٨٠٠ جم', 84.95, 90.95, DAIRY, '٨٠٠ جم', 6, [0,44,31.5,17], {}),
 (0,1,5): ('جيفركس ملوخية مفرومة ٤٠٠ جم', 19.95, 23.50, FROZ, '٤٠٠ جم', 15, [32,44,33,17], {}),
 (0,1,6): ('سايلني كريمة شيكولاتة بندق ٤٠٠ جم', 139.95, 169.95, SWEET, '٤٠٠ جم', 18, [65.5,44,34.5,17], {}),
 (0,1,7): ('امتنان عسل نحل ٤٥٠ جم', 119.95, 144.95, PANTRY, '٤٥٠ جم', 17, [0,60,31.5,33], {}),
 (0,1,8): ('العبد بيتي فور ممتاز ٥٠٠ جم', 62.50, 84.45, SWEET, '٥٠٠ جم', 25, [31.5,60,16.5,34], {}),
 (0,1,9): ('وايت فليكس مناديل وجه ماجيك ٤٠ منديل', 29.95, 39.50, PAPER, '٤٠ منديل', 24, [48.5,62,23,26], {}),
 (0,1,10): ('لوكس صابونة للوجه ١٦٠ جم', 36.95, 38.95, CARE, '١٦٠ جم', 5, [74,62,26,26], {}),
 (1,1,1): ('صولي زيت ذرة ١ لتر', 69.95, 73.75, OIL, '١ لتر', 5, [0,7.5,50,42], {}),
 (1,1,2): ('صولي زيت دوار الشمس ٥ لتر', 455.95, 478.95, OIL, '٥ لتر', 5, [50,7.5,50,42], {}),
 (1,2,1): ('حلوة زيت خليط ٢٫٥ لتر', 203.95, 215.95, OIL, '٢٫٥ لتر', 5, [0,48.5,34.5,21], {}),
 (1,2,2): ('حلوة زيت خليط ١ لتر', 69.95, 73.50, OIL, '١ لتر', 5, [34.5,48.5,32.5,21], {}),
 (1,2,3): ('حلوة زيت خليط ٤٫٥ لتر', 407.95, 428.50, OIL, '٤٫٥ لتر', 5, [67,48.5,33,21], {}),
 (1,2,4): ('عافية زيت عباد الشمس ٢٫٥ لتر', 249.95, 265.75, OIL, '٢٫٥ لتر', 6, [0,69,50,25], {}),
 (1,2,5): ('عافية زيت عباد الشمس ١ لتر', 80.95, 85.45, OIL, '١ لتر', 5, [50,69,50,25], {}),
 (1,2,1): ('رواب سمن نباتي ١٫٥ كجم', 184.95, 201.45, OIL, '١٫٥ كجم', 8, [0,7.5,50,42], {}),
 (1,2,2): ('يوردوم صلصة طماطم تركيز ١٩٪-٢١٪ ٣٦٠ جم', 22.95, 26.50, PANTRY, '٣٦٠ جم', 13, [50,7.5,50,42], {}),
 (1,2,3): ('بريك تيم مايونيز ٢٥٠ جم', 39.95, 44.95, PANTRY, '٢٥٠ جم', 11, [0,47.8,34.5,43.6], {}),
 (1,2,4): ('رواب سمن نباتي ٧٠٠ جم', 95.95, 102.45, OIL, '٧٠٠ جم', 6, [34.5,47.8,32.5,43.6], {}),
 (1,2,5): ('درة صلصة طماطم تركيز ٢٤٪-٢٦٪ ٣٦٠ جم', 69.95, 80.95, PANTRY, '٣٦٠ جم', 14, [67,47.8,33,43.6], {}),
 (2,1,1): ('أفصانة ارز عريض الحبة ٥ كجم', 154.50, 169.95, GROC, '٥ كجم', 10, [0,5,50,59], {}),
 (2,1,2): ('اكلية هنية دقيق اسمر ١ كجم', 32.95, 38.95, GROC, '١ كجم', 15, [50,5,50,59], {}),
 (2,1,3): ('الملكة مكرونة انواع ١ كجم', 35.50, 39.50, GROC, '١ كجم', 11, [30,64,70,30], {}),
}


def build(ci):
    c = CATS[ci]; out = []
    url = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/%s' % c['slug']
    dirp = 'magazines/bim-egypt/%s' % c['slug']
    for (cci, page, idx) in sorted(P):
        if cci != ci: continue
        name, price, old, cat, size, pdisc, bx, extra = P[(cci, page, idx)]
        r = OrderedDict()
        r['store'] = STORE; r['name'] = name
        r['price'] = float(price); r['oldPrice'] = float(old) if old else None
        r['startDate'] = c['start']; r['endDate'] = c['end']; r['dateText'] = c['dateText']
        r['endType'] = 'date'; r['category'] = cat; r['image'] = ''
        r['size'] = size; r['alsoAt'] = []
        r['srcPage'] = '%s/p%02d' % (dirp, page); r['flyerFile'] = '%s/p%02d.jpg' % (dirp, page)
        r['srcBox'] = bx; r['pageNo'] = page; r['srcWeb'] = url
        r['id'] = '%s-p%02d-%02d' % (c['idp'], page, idx)
        r['flyer'] = c['slug']; r['namePrinted'] = ''
        r['printedDiscount'] = pdisc; r['printedSavings'] = None
        r['packCount'] = None
        sv, su, ub, ut, up = unit_calc(size, price)
        r['sizeValue'] = sv; r['sizeUnit'] = su; r['unitBasis'] = ub; r['unitType'] = ut
        r['unitPrice'] = up
        r['discountCalc'] = round((old - price) * 100.0 / old, 1) if old else None
        for k, v in extra.items(): r[k] = v
        out.append(r)
    return out

if __name__ == '__main__':
    rows = []
    for ci in range(len(CATS)): rows += build(ci)
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json'); data = json.load(open(p, encoding='utf-8'))
        pre = tuple(c['idp'] for c in CATS)
        data = [o for o in data if not str(o.get('id', '')).startswith(pre)] + rows
        open(p, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied', len(rows), 'total', len(data))
    else:
        print('rows', len(rows))
        for r in rows: print(r['id'], r['name'], r['price'], r['oldPrice'], r['discountCalc'], r['srcBox'])
