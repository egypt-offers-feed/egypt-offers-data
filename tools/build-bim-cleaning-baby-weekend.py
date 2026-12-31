#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""بيم: «عرض نهاية الأسبوع» — ماتشيلش هم الشتا (منظفات وحفاضات) — صفحتان، ١٧ صف.

المصدر: https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-cleaning-baby-care-offers-1
الغلاف مطبوع: «عرض نهاية الأسبوع — من الخميس ٣١ ديسمبر حتى ٢ يناير» → ٣١ ديسمبر ٢٠٢٦ – ٢ يناير ٢٠٢٧.
كروت الحفاضات التلاتة: عدد القطع مش مقروء على دقة المصدر (٧٢٠/٩٦٠ بكسل) → المقاس فاضي ومفيش سعر وحدة.
كلوريل/فيبا/كلاسيك: المقاس المطبوع غير مقروء أو متضارب → مقاس فاضي.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEY = 'bim-egypt/weekend-cleaning-baby-care-offers-1'
DIR = 'magazines/' + KEY
PAGES = 2
START, END = '2026-12-31', '2027-01-02'
DATE_TEXT = 'من الخميس ٣١ ديسمبر حتى ٢ يناير'
SRC_WEB = 'https://www.wowdeals.me/eg/bim-egypt/catalogs/weekend-cleaning-baby-care-offers-1'
CAT = 'عروض متنوعة'
TITLE = 'عرض نهاية الأسبوع — ماتشيلش هم الشتا (منظفات وحفاضات)'

BOX = {
    1: [(1,25,32,45),(34,20,29,50),(63,15,34,55),(1,73,47,20),(50,73,47,20)],
    2: [(1,9,32,32),(34,9,32,32),(66,9,31,32),
        (1,41,32,17),(34,41,32,17),(66,41,31,17),
        (1,58,32,17),(33,58,32,17),(65,58,32,17),
        (1,76,32,21.5),(33,76,32,21.5),(65,76,32,21.5)],
}

# p, n, name, price, old, printedDiscount, printedSavings, size, sizeValue, sizeUnit, unitBasis, unitType
PACK = {(2, 10): 6}
NO_UNIT = {(2, 5)}  # كلوريل ١٫٥ – ٢ لتر: مدى ٣٣٪ → من غير سعر وحدة  # فاين ٦ علب × ٨٠ منديل

R = [
    (1,1,'مولفيكس بريموم حفاضات اطفال اكس لارج ٦ – ٤٦ ق',388.95,430.95,10,None,'اكس لارج ٦ – ٤٦ ق',None,None,None,None),
    (1,2,'مولفيكس بريموم حفاضات اطفال جونيور ٥ – ٦٠ ق',494.95,512.95,None,None,'جونيور ٥ – ٦٠ ق',None,None,None,None),
    (1,3,'مولفيكس بريموم حفاضات اطفال ماكس ٤ – ٥٦ ق',388.95,399.95,None,None,'ماكس ٤ – ٥٦ ق',None,None,None,None),
    (1,4,'كير فري فوط نسائية كبير ق ٤٨',129.95,179.95,28,None,'٤٨ ق',None,None,None,None),
    (1,5,'كير فري فوط نسائية ق ٥٦',129.95,179.95,28,None,'٥٦ ق',None,None,None,None),
    (2,1,'ارت ماتيك مسحوق غسيل يدوي ٢٫٥ كجم',139.95,149.95,7,10,'٢٫٥ كجم',2.5,'kg','كجم','وزن'),
    (2,2,'اريال مسحوق غسيل اتوماتيك ٢٫٥ كجم',238.95,272.45,12,None,'٢٫٥ كجم',2.5,'kg','كجم','وزن'),
    (2,3,'تايد مسحوق غسيل اتوماتيك ٨ كجم',429.95,489.00,12,None,'٨ كجم',8.0,'kg','كجم','وزن'),
    (2,4,'فيلفيتا منعم ملابس ١ لتر',73.95,78.45,6,None,'١ لتر',1000,'ml','لتر','حجم'),
    (2,5,'كلوريل كلور للجميع الاغراض ١٫٥ – ٢ لتر',49.95,59.95,17,10,'١٫٥ – ٢ لتر',1500,'ml','', ''),
    (2,6,'فيبا منظف اطباق ٣ كجم',108.95,148.95,26,40,'٣ كجم',3.0,'kg','كجم','وزن'),
    (2,7,'مستر جرين ليفة تنظيف اطباق - ١ ق',22.95,24.95,8,None,'١ ق',None,None,None,None),
    (2,8,'مستر جرين اسفنجة تنظيف اطباق - ٣ ق',29.95,32.95,9,None,'٣ ق',None,None,None,None),
    (2,9,'فاميليا مناديل مطبخ ٦ رول',63.95,89.95,29,None,'٦ رول',None,None,None,None),
    (2,10,'فاين مناديل وجه ورقية ٨٠ منديل × ٦ ق',139.95,169.95,18,None,'٨٠ منديل × ٦ ق',None,None,None,None),
    (2,11,'فاميليا مناديل تواليت ٢٤ رول',123.95,139.95,11,None,'٢٤ رول',None,None,None,None),
    (2,12,'كلاسيك مناديل مضغوط ١ بكرة',59.95,74.95,20,None,'١ بكرة',None,None,None,None),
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
            'id': 'bim-wcb' + '-p%02d-%02d' % (p, n),
            'store': store, 'name': name, 'price': pr, 'oldPrice': op,
            'startDate': START, 'endDate': END, 'dateText': DATE_TEXT, 'endType': 'date',
            'category': CAT, 'image': '',
            'size': size, 'sizeValue': sv, 'sizeUnit': su or '',
            'unitBasis': ub or '', 'unitType': ut or '',
            'unitPrice': None if (p, n) in NO_UNIT else ((round(pr / (sv / 1000.0), 2) if su == 'ml' else round(pr / sv, 2)) if sv else None),
            'alsoAt': [],
            'srcPage': '%s/p%02d' % (DIR, p), 'pageNo': p,
            'flyerFile': '%s/p%02d.jpg' % (DIR, p),
            'srcBox': list(BOX[p][n - 1]), 'srcWeb': SRC_WEB,
            'qtyText': '', 'qtyBasis': 'name', 'pricePerPiece': pr,
            'productKey': pkey(name), 'availabilityNote': '', 'branchNote': '',
            'packCount': PACK.get((p, n)), 'printedDiscount': pd, 'printedSavings': ps,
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
