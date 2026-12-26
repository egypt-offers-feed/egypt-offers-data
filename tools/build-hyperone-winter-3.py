#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""هايبر وان — Winter Deals (٢٥–٣١ ديسمبر): الصفحات ص٢ وص٣ وص٥ فيها بانل مسعّر ومفيهاش صف.

الطباعة (صورة كل صفحة، صندوق After/Before + اسم المنتج أسفل البانل):
  ص٢ زيت صني طبخ ٤٤٠٠ مل      — After 464,50 / Before 471,75
  ص٣ طحينة حلواني ٤٧٥ جم      — After 108,00 / Before 119,95
  ص٥ أرز رمزم ١ كجم           — After  33,95 / Before  39,95
الصفحتين الموجودتين (ص٤ أرز بسمتي كريم ٧٠/٩٧.٥، ص٦ مكرونة لمتنا ٢٩.٩٥/٣٣) مطابقين للطباعة.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = 'magazines/hyper-one/winter-deals-savoury-grocery-offers'
SRC_WEB = 'https://www.wowdeals.me/eg/hyper-one/catalogs/winter-deals-savoury-grocery-offers'
DATE_TEXT = 'عروض الشتاء — من ٢٥ إلى ٣١ ديسمبر ٢٠٢٦'
BOX = [1.0, 48.0, 98.0, 34.0]

CARDS = [
    ('hyperone-wds-p02-01', 2, 'زيت صني طبخ ٤٤٠٠ مل', 464.50, 471.75, 'زيوت وسمن', '٤٤٠٠ مل', 4400, 'ml', 'لتر', 'حجم', round(464.50/4.4, 2)),
    ('hyperone-wds-p03-01', 3, 'طحينة حلواني ٤٧٥ جم', 108.00, 119.95, 'معلبات وعطارة', '٤٧٥ جم', 475, 'g', 'كجم', 'وزن', round(108.00/0.475, 2)),
    ('hyperone-wds-p05-01', 5, 'أرز رمزم ١ كجم', 33.95, 39.95, 'مكرونة وأرز ودقيق', '١ كجم', 1.0, 'kg', 'كجم', 'وزن', 33.95),
]


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def main():
    apply = '--apply' in sys.argv
    p = os.path.join(HERE, 'offers.json')
    rows = json.load(open(p, encoding='utf-8'))
    by = {r['id']: r for r in rows}
    tpl = by['hyperone-wds-p04-01']
    added = 0
    for rid, page, name, price, old, cat, size, sv, su, ub, ut, up in CARDS:
        if rid in by:
            print('SKIP', rid); continue
        r = dict(tpl)
        r.update({
            'id': rid, 'name': name, 'price': price, 'oldPrice': old, 'category': cat,
            'size': size, 'sizeValue': sv, 'sizeUnit': su, 'unitBasis': ub, 'unitType': ut,
            'unitPrice': up, 'srcPage': '%s/p%02d' % (DIR, page), 'pageNo': page,
            'flyerFile': '%s/p%02d.jpg' % (DIR, page), 'srcBox': list(BOX), 'srcWeb': SRC_WEB,
            'dateText': DATE_TEXT, 'productKey': pkey(name),
            'printedDiscount': None, 'printedSavings': None,
            'discountCalc': round((old - price) * 100.0 / old, 1),
        })
        print('ADD %-20s %-26s %7s / %-7s up=%-7s %s' % (rid, name, price, old, up, cat))
        rows.append(r); added += 1
    if apply:
        open(p, 'w', encoding='utf-8').write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
        print('applied +%d -> total %d' % (added, len(rows)))
    else:
        print('dry run +%d' % added)


if __name__ == '__main__':
    main()
