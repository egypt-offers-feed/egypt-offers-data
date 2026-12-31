"""بيم: «عرض نهاية الأسبوع — ملابس ومنزل» — صفحة واحدة، ١٧ صف.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-clothing-household-offers
الغلاف مطبوع: «عرض نهاية الأسبوع — من الخميس ٣١ ديسمبر حتى ٢ يناير» → ٣١ ديسمبر ٢٠٢٦ – ٢ يناير ٢٠٢٧.
الكروت العشرة الأولى ملابس (كمفورت فاميلي)، والباقي منزل: بطاريات، قفازات، ملمع موبيليا، معطر جو، أكياس فريزر.
الكاتيجوري لكل صف على حسب نوعه، مش «عروض متنوعة».
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekend-clothing-household-offers'
DIR = 'magazines/' + KEY
PAGES = 1
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = 'من الخميس ٣١ ديسمبر حتى ٢ يناير'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-clothing-household-offers'
CAT = 'ملابس'
TITLE = 'عرض نهاية الأسبوع — ملابس ومنزل'

BOX = {
    1: [(0,10,50,20),(50,10,50,20),
        (1,30,29,17),(33,30,29,17),(65,30,33,17),
        (0,47,20,15),(20,47,20,15),(40,47,20,15),(60,47,20,15),(80,47,20,15),
        (0,62,24,22),(24,62,20,22),(44,62,18,22),(62,62,16,22),(78,62,22,22),
        (0,84,50,15),(50,84,50,15)],
}

# id -> category override (the catalogue mixes clothing with household)
CAT_ROW = {
    11: 'إلكترونيات', 12: 'إلكترونيات',
    13: 'منظفات', 14: 'منظفات', 15: 'منظفات',
    16: 'مستلزمات منزلية', 17: 'مستلزمات منزلية',
}
PACK = {3: 2, 4: 3, 11: 4, 12: 4, 16: 50, 17: 50}

# p, n, name, price, old, printedDiscount, printedSavings, size, sizeValue, sizeUnit, unitBasis, unitType
R = [
    (1,1,'كمفورت فاميلي بادي حريمي',84.95,115.00,26,30,'',None,None,None,None),
    (1,2,'كمفورت فاميلي فانلة رجالي',89.95,125.00,28,35,'',None,None,None,None),
    (1,3,'كمفورت فاميلي كلوت حريمي خضرعالي',91.95,130.00,29,38,'٢ قطعة',None,None,None,None),
    (1,4,'كمفورت فاميلي كلوت حريمي',119.95,165.00,27,45,'٣ قطع',None,None,None,None),
    (1,5,'كمفورت فاميلي بوكسر رجالي',79.95,110.00,27,30,'',None,None,None,None),
    (1,6,'كمفورت فاميلي شراب ليكرا حريمي',53.95,69.95,22,16,'',None,None,None,None),
    (1,7,'كمفورت فاميلي شراب اطفال',39.95,49.95,20,10,'',None,None,None,None),
    (1,8,'كمفورت فاميلي شراب رجالي كلاسيك',74.95,94.95,None,20,'',None,None,None,None),
    (1,9,'كمفورت فاميلي شراب رجالي رياضي',69.95,89.95,22,20,'',None,None,None,None),
    (1,10,'كمفورت فاميلي شراب رجالي قصير',45.95,57.00,19,11,'',None,None,None,None),
    (1,11,'باروي بي بطاريه الخالين AA - ٤ حجر',49.95,64.95,23,None,'٤ حجر',None,None,None,None),
    (1,12,'باروي بي بطاريه الخالين AAA - ٤ حجر',39.95,54.95,27,None,'٤ حجر',None,None,None,None),
    (1,13,'مستر جرين قفازات مطاطية للتنظيف',27.95,39.95,30,12,'',None,None,None,None),
    (1,14,'مورال ملمع و منظف للموبيليا - ٤٠٠ مل',59.95,69.95,14,10,'٤٠٠ مل',400,'ml','لتر','حجم'),
    (1,15,'رومستار معطر جو انواع - ٤٠٠ مل',49.95,58.95,15,9,'٤٠٠ مل',400,'ml','لتر','حجم'),
    (1,16,'سوكس أكياس سهلة الغلق حجم وسط ٢٠×٣٠ سم - ٥٠ ق',65.95,94.95,31,29,'٢٠×٣٠ سم - ٥٠ ق',None,None,None,None),
    (1,17,'سوكس أكياس سهلة الغلق حجم صغير ٢٠×٣٠ سم - ٥٠ ق',55.95,79.95,30,24,'٢٠×٣٠ سم - ٥٠ ق',None,None,None,None),
]
def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def store_name():
    idx = json.load(open(os.path.join(HERE, 'magazines/index.json'), encoding='utf-8'))
    for k, v in idx.items():
        if k.startswith('bim-egypt/'):
            return v['store']
    return 'بيم'


def build():
    store, out, seen = store_name(), [], {}
    for p, n, name, pr, op, pd, ps, size, sv, su, ub, ut in R:
        seen[p] = seen.get(p, 0) + 1
        assert seen[p] == n, (p, n)
        out.append({
            'id': 'bim-wch' + '-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT_ROW.get(n, CAT), 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': ((round(pr / (sv / 1000.0), 2) if su == 'ml' else round(pr / sv, 2)) if sv else None),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX[p][n - 1]), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': PACK.get(n), 'printedDiscount': pd, 'printedSavings': ps,
            'discountCalc': round((op - pr) * 100.0 / op, 1) if op else None,
            'sizeNote': '',
        })
    return out


def apply_index():
    p = os.path.join(HERE, 'magazines/index.json')
    idx = json.load(open(p, encoding='utf-8'))
    idx[KEY] = {'cover': 'p01.jpg', 'dir': DIR, 'end': END, 'endDate': END, 'pages': PAGES,
                 'srcWeb': SRC_WEB, 'start': START, 'store': store_name(), 'title': TITLE}
    with open(p, 'w', encoding='utf-8') as f:
        f.write(json.dumps(idx, ensure_ascii=False, indent=1, sort_keys=True)); f.write('\n')
    print('index key added, entries:', len(idx))


if __name__ == '__main__':
    rows = build()
    if (sys.argv[1] if len(sys.argv) > 1 else '') == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
        apply_index()
    else:
        for r in rows:
            d = r['discountCalc']
            flag = ''
            if r['printedDiscount'] is not None and d is not None and abs(r['printedDiscount'] - d) > 1:
                flag += ' PD_MISMATCH'
            if r['printedSavings'] is not None and r['oldPrice'] and abs(r['printedSavings'] - (r['oldPrice'] - r['price'])) > 0.5:
                flag += ' PS_MISMATCH'
            print('%-14s %-52s %8s %8s pd=%-4s ps=%-5s up=%s%s' % (r['id'], r['name'][:50], r['price'], r['oldPrice'], r['printedDiscount'], r['printedSavings'], r['unitPrice'], flag))
        print('total', len(rows))
