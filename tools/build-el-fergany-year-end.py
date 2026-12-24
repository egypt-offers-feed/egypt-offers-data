# -*- coding: utf-8 -*-
"""الفرجاني ماركت: year-end-discounts (٢٤ ديسمبر ٢٠٢٦ → ١٠ يناير ٢٠٢٧).

الكارت في الكتالوج ده بيطبع سعرين: القديم مشطوب في ليبل أسود (الكيلو/قطعة/علبة)
والجديد في تاج أحمر كبير. فالصف بياخد `oldPrice` + `discountCalc`.
الكروت بتتقرا صفحة صفحة في tools/data/fer-year-end-cards.jsonl (نفس ترتيب القراءة)،
والسكربت ده بيحوّلها لصفوف. الحجم بيتسجل بس لما الطباعة تقراه.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'الفرجاني'
SLUG = 'el-fergany-market/year-end-discounts'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2027-01-10'
SRC_WEB = 'https://www.wowdeals.me/eg/el-fergany-market/catalogs/year-end-discounts'
DATETEXT = 'من ٢٤ ديسمبر ٢٠٢٦ إلى ١٠ يناير ٢٠٢٧'
CARDS_FILE = os.path.join(HERE, 'tools', 'data', 'fer-year-end-cards.jsonl')

NONFOOD = ('العناية الشخصية', 'منظفات', 'مناديل وورقيات')


def unit_bits(su, sv, price, cat=None):
    if not su or not sv:
        return None, None, None
    if cat in NONFOOD and su in ('g', 'ml') and sv <= 50:
        return None, None, None
    if su == 'g':
        return 'كجم', 'وزن', round(price / (sv / 1000.0), 2)
    if su == 'kg':
        return 'كجم', 'وزن', round(price / sv, 2)
    if su == 'ml':
        return 'لتر', 'حجم', round(price / (sv / 1000.0), 2)
    if su == 'l':
        return 'لتر', 'حجم', round(price / sv, 2)
    if su == 'pcs':
        return 'قطعة', 'عدد', round(price / sv, 2)
    return None, None, None


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def cards():
    out = []
    with open(CARDS_FILE, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def rows():
    out = []
    seen = set()
    for c in cards():
        page = c['page']
        p = 'p%02d' % page
        rid = 'el-fergany-ye-%s-%02d%02d' % (p, c['row'], c['col'])
        assert rid not in seen, rid
        seen.add(rid)
        old = c.get('old')
        price = c['new']
        sv, su = c.get('sv'), c.get('su')
        basis, utype, uprice = unit_bits(su, sv, price, c.get('cat'))
        row = {
            'id': rid,
            'store': STORE, 'name': c['name'],
            'price': price,
            'oldPrice': old if old else None,
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': c['cat'], 'image': '',
            'size': c.get('size'), 'sizeValue': float(sv) if sv else None, 'sizeUnit': su,
            'unitBasis': basis, 'unitType': utype, 'unitPrice': uprice,
            'packCount': c.get('pack'), 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, p), 'pageNo': page,
            'flyerFile': '%s/%s.jpg' % (DIR, p), 'srcBox': c['box'],
            'srcWeb': SRC_WEB,
            'printedDiscount': c.get('pd'), 'printedSavings': c.get('ps'),
            'discountCalc': round((1 - price / old) * 100, 1) if old else None,
            'productKey': pkey(c['name']),
        }
        if c.get('note'):
            row['sizeNote'] = c['note']
        out.append(row)
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        byid = {r['id']: r for r in rs}
        add = [r for r in rs if r['id'] not in {x['id'] for x in data}]
        data = [byid.get(x['id'], x) for x in data] + add
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['oldPrice'], '->', r['price'],
                  '| -%s%%' % r['discountCalc'], '|', r['size'], r['sizeValue'],
                  r['sizeUnit'], '| unit', r['unitPrice'], '|', r['category'])
