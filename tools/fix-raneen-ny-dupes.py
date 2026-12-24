#!/usr/bin/env python3
"""Raneen new-year-savings: make same-page, same-name, different-price rows distinguishable
from what the printed card actually shows (line + piece count on p17, colour/design on p25/31/33/35).
Source: https://www.wowdeals.me/eg/raneen/catalogs/new-year-savings (issue 219/277321).
Read from print at 12-14x LANCZOS crops; no value is inferred from packaging or convention.
"""
import json, os, sys, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OFFERS = os.path.join(ROOT, 'offers.json')

M_SET = 'طقم مج شورية 9 قطع بورسلين ستاند حديدية'
M_BED = 'طقم ملاية قطن مطرز 4 قطع ملاية 240×260 سم · 2 خدادية 55×75 سم · مخدة 155×45 سم'
M_SOFA = 'طقم كفر ركنة 2 قطعة ألوان · قطيفة · كفر كنبة صغيرة + كفر كنبة كبيرة'
M_RUN = 'مشاية شانيلا دابل فيس بشراشيب رسومات وألوان · مقاس 70×200 سم'

# id: (expected current name, new name)
RENAMES = {
    # p17: every card prints only "ماستر طقم"; the badge carries line (WAVE teal / FLOWER green) + piece count
    'raneen-ny-p17-01': ('ماستر طقم', 'ماستر طقم WAVE 28 قطعة'),
    'raneen-ny-p17-02': ('ماستر طقم', 'ماستر طقم FLOWER 23 قطعة'),
    'raneen-ny-p17-03': ('ماستر طقم', 'ماستر طقم WAVE 21 قطعة'),
    'raneen-ny-p17-04': ('ماستر طقم', 'ماستر طقم WAVE 20 قطعة'),
    'raneen-ny-p17-05': ('ماستر طقم', 'ماستر طقم WAVE 19 قطعة'),
    'raneen-ny-p17-06': ('ماستر طقم', 'ماستر طقم FLOWER 17 قطعة'),
    'raneen-ny-p17-08': ('ماستر طقم', 'ماستر طقم WAVE 11 قطعة'),
    # p25: same printed text, three different glaze/design variants in the photos
    'raneen-ny-p25-03': (M_SET, M_SET + ' - أبيض'),
    'raneen-ny-p25-05': (M_SET, M_SET + ' - بيج'),
    'raneen-ny-p25-12': (M_SET, M_SET + ' - أخضر'),
    # p31: Vanillia embroidered cotton sheet set, two designs
    'raneen-ny-p31-09': (M_BED, M_BED.replace('4 قطع ', '4 قطع - بيج · ', 1)),
    'raneen-ny-p31-12': (M_BED, M_BED.replace('4 قطع ', '4 قطع - وردي · ', 1)),
    # p33: quilted corner-sofa cover set, two colours
    'raneen-ny-p33-02': (M_SOFA, M_SOFA + ' - أزرق'),
    'raneen-ny-p33-03': (M_SOFA, M_SOFA + ' - رمادي'),
    # p35: double-face chenille runner 70x200, two designs
    'raneen-ny-p35-11': (M_RUN, M_RUN.replace('رسومات وألوان ', 'رسومات وألوان - أبيض وأسود ', 1)),
    'raneen-ny-p35-12': (M_RUN, M_RUN.replace('رسومات وألوان ', 'رسومات وألوان - ملون ', 1)),
}

def main():
    apply = '--apply' in sys.argv
    data = json.load(open(OFFERS, encoding='utf-8'))
    idx = {r['id']: r for r in data}
    bad = []
    for rid, (old, new) in RENAMES.items():
        r = idx.get(rid)
        if r is None:
            bad.append('missing id ' + rid); continue
        if r['name'] != old:
            bad.append('name mismatch %s: expected %r got %r' % (rid, old, r['name'])); continue
    if bad:
        print('ABORT - preconditions not met:')
        for b in bad: print('  ', b)
        return 1
    print('rows to rename: %d' % len(RENAMES))
    for rid, (old, new) in RENAMES.items():
        print('  %s\n    - %s\n    + %s' % (rid, old, new))
        idx[rid]['name'] = new
    if not apply:
        print('dry run; pass --apply to write')
        return 0
    with open(OFFERS, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    print('written', OFFERS)
    rc = subprocess.call(['python3', os.path.join(HERE, 'precommit-check.py')])
    print('precommit-check rc=%d' % rc)
    return rc

if __name__ == '__main__':
    sys.exit(main())
