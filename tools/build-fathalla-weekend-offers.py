#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""فتح الله ماركت: weekend-offers — ٣٣ صفحة أجهزة (٢٤–٢٦ ديسمبر ٢٠٢٦)، كارت واحد كبير في الصفحة.
الصفوف في rows.tsv (page, name, price, oldPrice, size) — تُقرأ من الطباعة بالتكبير.
البوكس: كارت الصفحة الأبيض كامل [2.5, 12, 95, 76] لكل الصفحات.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'فتح الله ماركت'
SLUG = 'fathalla-market/weekend-offers'
DIR = 'magazines/' + SLUG
START, END = '2026-12-24', '2026-12-26'
SRC_WEB = 'https://www.wowdeals.me/eg/fathalla-market/catalogs/weekend-offers'
DATETEXT = 'من ٢٤ إلى ٢٦ ديسمبر ٢٠٢٦'
BRANCH = '٢٩ فرع'
BOX = [2.5, 12.0, 95.0, 76.0]
CAT = 'إلكترونيات'
TSV = os.environ.get('FWO_ROWS', '/tmp/fwo/rows.tsv')


AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')


def ar_digits(text):
    """حوّل الأرقام لعربية إلا داخل توكن فيه حروف لاتينية (كود الموديل يفضل لاتيني)."""
    out = []
    for tok in text.split(' '):
        out.append(tok if re.search('[A-Za-z]', tok) else tok.translate(AR))
    return ' '.join(out)


def size_text(name, size):
    if not size:
        return ''
    if 'بوصة' in name:
        return ar_digits(size) + ' بوصة'
    if 'ريشة' in name:
        return ar_digits(size) + ' ريشة'
    if 'مم' in name:
        return ar_digits(size) + ' مم'
    if 'اكواب' in name:
        return ''
    if 'لتر' in name:
        return ar_digits(size) + ' لتر'
    if 'كيلو' in name:
        return ar_digits(size) + ' كيلو'
    return ar_digits(size)


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%"]', '', name) + '|'


def rows():
    out = []
    for line in open(TSV, encoding='utf-8'):
        line = line.rstrip('\n')
        if not line.strip():
            continue
        page, name, price, old, size = (line.split('\t') + [''])[:5]
        pno = int(page[1:])
        size = size.strip()
        sv = float(size) if size else None
        out.append({
            'id': 'fath-wo-%s-01' % page,
            'store': STORE, 'name': ar_digits(name),
            'price': float(price), 'oldPrice': float(old),
            'startDate': START, 'endDate': END, 'dateText': DATETEXT,
            'endType': 'date', 'category': CAT, 'image': '',
            'size': size_text(name, size), 'sizeValue': None, 'sizeUnit': None,
            'unitBasis': None, 'unitType': None,
            'unitPrice': None, 'packCount': None, 'alsoAt': [],
            'srcPage': '%s/%s' % (DIR, page), 'pageNo': pno,
            'flyerFile': '%s/%s.jpg' % (DIR, page), 'srcBox': BOX, 'srcWeb': SRC_WEB,
            'printedDiscount': None,
            'discountCalc': round((float(old) - float(price)) * 100.0 / float(old), 1),
            'branchNote': BRANCH, 'productKey': pkey(ar_digits(name)),
        })
    return out


if __name__ == '__main__':
    rs = rows()
    if len(sys.argv) > 1 and sys.argv[1] == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        add = [r for r in rs if r['id'] not in have]
        data.extend(add)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(add), len(data)))
    else:
        print('dry run: %d rows' % len(rs))
        for r in rs:
            print(r['id'], r['name'], '|', r['price'], r['oldPrice'], '|', r['size'], r['discountCalc'])
