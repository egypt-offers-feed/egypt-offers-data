"""بيم: «عرض نهاية الأسبوع — Fireway لحوم مجمدة» — صفحة واحدة، ٧ صف.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/fireway-frozen-meat-offers-1
الغلاف مطبوع: «عرض نهاية الأسبوع — من الخميس ٣١ ديسمبر حتى ٢ يناير» → ٣١ ديسمبر ٢٠٢٦ – ٢ يناير ٢٠٢٧.
تنبيه: صورة الصفحة من المتجر ٧٢٠×٨٩٩ بس (أقل من باقي الكتالوجات)، والأوزان المطبوعة («... جم») مش مقروءة
على الدقة دي → كل الصفوف بمقاس فاضي ومن غير سعر وحدة، والأسماء من الجزء المقروء.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/fireway-frozen-meat-offers-1'
DIR = 'magazines/' + KEY
PAGES = 1
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = 'من الخميس ٣١ ديسمبر حتى ٢ يناير'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/fireway-frozen-meat-offers-1'
CAT = 'لحوم ودواجن وأسماك'
TITLE = 'عرض نهاية الأسبوع — لحوم مجمدة (فايرواي)'

BOX = {
    1: [(3,20,32,26),(35,20,32,26),(67,20,32,26),
        (5,46,42,26),(55,46,42,26),
        (5,72,42,24),(55,72,42,24)],
}

R = [
    (1,1,'فايرواي كفتة بقري',132.95,143.95,8,11,'',None,None,None,None),
    (1,2,'فايرواي برجر بقري',132.95,143.95,8,11,'',None,None,None,None),
    (1,3,'فايرواي كبدة برازيلي شرائح',132.95,139.95,5,7,'',None,None,None,None),
    (1,4,'فايرواي سجق بقري',143.95,156.95,8,13,'',None,None,None,None),
    (1,5,'فايرواي لحم خضار',188.95,196.95,4,8,'',None,None,None,None),
    (1,6,'فايرواي كفتة',129.95,139.95,None,10,'',None,None,None,None),
    (1,7,'فايرواي لحم مفروم بالبصل',168.95,179.95,6,11,'',None,None,None,None),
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
            'id': 'bim-fwy' + '-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': ((round(pr / (sv / 1000.0), 2) if su == 'ml' else round(pr / sv, 2)) if sv else None),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX[p][n - 1]), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': None, 'printedDiscount': pd, 'printedSavings': ps,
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
