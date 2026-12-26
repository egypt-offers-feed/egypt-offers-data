#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""تصحيحات من الطباعة — ٢٦ ديسمبر ٢٠٢٦.

حلال ماركت weekly-offers-1 (٢٥–٢٨ ديسمبر)، صورة النشرة magazines/halal/weekly-offers-1/p01.jpg:
  halal-wo1-p01-08 «جبنة ميكس سعر الكيلو»: المطبوع ٢٠٠ مشطوب → **١٨٤.٩٩**. كان عندنا ١٧٤.٩٩ (غلط ١٠ جنيه).
  halal-wo1-p01-03 «اطياب دجاج مقلي بارد وحار ١٢ قطعة»: المطبوع **٢١٨** → ١٨٩.٩٩. كان oldPrice ٢١٦.

بيم super-savings-on-essentials، p03 «حياة مياه طبيعية ١.٥ لتر × ٦»:
  المطبوع عليه بادج %25 والسعرين (٨٠.٧٥ → ٥٩.٧٥) بيدّوا ٢٦.٠١٪. main وافق (٢٦ ديسمبر) إن الفلاير هو المرجع،
  فالبادج المطبوع ٢٥ بيرجع للصف، والصف متسجل في cache/quantity-guard-baseline.json باستثناء للصف ده بس.
"""
import json, os, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXES = {
    'halal-wo1-p01-08': {'price': 184.99, 'discountCalc': 7.5},
    'halal-wo1-p01-03': {'oldPrice': 218, 'discountCalc': 12.8},
    'bim-ss-p03-01': {'printedDiscount': 25},
}
apply = '--apply' in sys.argv
p = os.path.join(HERE, 'offers.json')
rows = json.load(open(p, encoding='utf-8'))
by = {r['id']: r for r in rows}
for rid, fields in FIXES.items():
    r = by.get(rid)
    if not r:
        print('MISSING', rid); continue
    for k, v in fields.items():
        print('%-18s %-14s %r -> %r' % (rid, k, r.get(k), v))
        r[k] = v
if apply:
    open(p, 'w', encoding='utf-8').write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
    print('applied -> total %d' % len(rows))
