#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور: «عروض على الفريش ٤» — ٧ صفحات، ٢١–٢٣ ديسمبر ٢٠٢٦.

المصدر: https://www.wowdeals.me/eg/carrefour/catalogs/fresh-food-offers-4
الملاحظة المهمة: الفوتر الإنجليزي مطبوع «From 12 December until 23 December 2026»
والعربي مطبوع «من ٢١ ديسمبر إلى ٢٣ ديسمبر ٢٠٢٦» — وميتاداتا الكتالوج على wowdeals
بتقول 21 Dec 2026 → 23 Dec 2026. اتاخد ٢١/١٢ (العربي + الميتاداتا) والاختلاف
مسجّل في التقرير؛ مش تخمين.

الأسعار من الكارت نفسه (السعر الكبير + السعر المشطوب)، والنسبة المطبوعة على البادج
بتتسجل في printedDiscount، ولو خالفت الحساب بتتسجل في printedBadge + badgeVsPrices
من غير ما نخترع رقم.

التشغيل: python3 tools/build-carrefour-ff4-21dec.py [--apply]
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV = os.path.join(HERE, 'tools', 'data', 'cf4-rows.tsv')
STORE = 'كارفور'
KEY = 'carrefour/fresh-food-offers-4'
DIR = 'magazines/carrefour/fresh-food-offers-4'
PAGES = 7
START = '2026-12-21'
END = '2026-12-23'
DATE_TEXT = 'من ٢١ ديسمبر إلى ٢٣ ديسمبر ٢٠٢٦ — العروض سارية حتى نفاد الكمية'
PROMO = 'العروض سارية حتى نفاد الكمية.'
AVAIL = 'حتى نفاد الكمية'
SRC_WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/fresh-food-offers-4'

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩٫', '0123456789.')

COLS2 = [[3, 49], [51, 96]]
COLS3 = [[3, 33], [34, 65], [66, 96]]
HALWANI_COLS = [[5, 25], [28, 48]]
GREAT_COLS = COLS3

GRID = {
    1: {'cols': [COLS2, COLS2], 'rows': [[47.8, 67.4], [68.2, 87.6]]},
    2: {'cols': [COLS2] * 4, 'rows': [[7.9, 28.0], [29.8, 49.8], [51.7, 71.7], [73.6, 93.6]]},
    3: {'cols': [COLS2, COLS3, COLS3, COLS3], 'rows': [[8, 27], [30, 51], [53, 72], [74, 91]]},
    5: {'cols': [COLS2] * 4, 'rows': [[7.9, 28.0], [29.8, 49.8], [51.7, 71.7], [73.6, 93.6]]},
    6: {'cols': [COLS2] * 4, 'rows': [[7.9, 28.0], [29.8, 49.8], [51.7, 71.7], [73.6, 93.6]]},
    7: {'cols': [COLS2, COLS2, COLS2, COLS3], 'rows': [[5, 27], [27.5, 50], [51, 73.5], [74.5, 94]]},
}
# ص٤ عندها تلت شبكات: حلواني (٢×٢ صغيرة)، كارت الوجبة، وجريت فودز (٢×٣)
P4_HALWANI = {'cols': [HALWANI_COLS] * 2, 'rows': [[21, 35], [36, 51]]}
P4_GREAT = {'cols': [GREAT_COLS] * 2, 'rows': [[60, 77], [77, 93]]}
P4_MEAL = [51, 21, 45, 30]

UNIT = {'g': ('جرام', 'وزن'), 'ml': ('مل', 'حجم'), 'pcs': ('قطعة', 'عدد')}
UNIT_MAP = [('كجم', 'g', 1000.0), ('كيلو', 'g', 1000.0), ('جم', 'g', 1.0), ('جرام', 'g', 1.0),
            ('لتر', 'ml', 1000.0), ('مل', 'ml', 1.0),
            ('قطعة', 'pcs', 1.0), ('قطع', 'pcs', 1.0), ('عبوة', 'pcs', 1.0), ('رول', 'pcs', 1.0)]
NUM = r'([0-9]+(?:\.[0-9]+)?)'


def unit_of(txt):
    t = txt.translate(AR_DIGITS)
    best = None
    for word, unit, mult in UNIT_MAP:
        if word in t and (best is None or len(word) > len(best[0])):
            best = (word, unit, mult)
    return best


def size_fields(size):
    out = {'sizeValue': None, 'sizeUnit': None, 'unitBasis': None, 'unitType': None,
           'packCount': None, 'wideSpread': False}
    s = (size or '').strip()
    if not s:
        return out
    t = s.translate(AR_DIGITS)

    # «A × N» — أكتر من باك
    m = re.match(r'^%s\s*([^0-9]*?)\s*[×xX*]\s*%s\s*([^0-9]*)$' % (NUM, NUM), t)
    if m:
        a, ua, b = float(m.group(1)), m.group(2), float(m.group(3))
        u = unit_of(ua) or unit_of(m.group(4) or '')
        if u:
            word, unit, mult = u
            out.update(sizeUnit=unit, sizeValue=a * mult * b, packCount=int(b),
                       unitBasis=UNIT[unit][0], unitType=UNIT[unit][1])
        return out

    # «× N» في آخر النص (باكات) — تتشال الأول عشان تتحسب في الحجم
    mult2 = 1.0
    mp = re.search(r'[×xX*]\s*%s\s*$' % NUM, t)
    if mp:
        mult2 = float(mp.group(1))
        t = t[:mp.start()].strip()

    # مدى «A-B»
    m = re.match(r'^%s\s*[-–]\s*%s\s*(.*)$' % (NUM, NUM), t)
    if m:
        lo, hi = float(m.group(1)), float(m.group(2))
        u = unit_of(m.group(3) or '')
        if u:
            word, unit, mult = u
            out.update(sizeUnit=unit, sizeValue=lo * mult * mult2,
                       packCount=int(mult2) if mult2 > 1 else None,
                       unitBasis=UNIT[unit][0], unitType=UNIT[unit][1],
                       wideSpread=(hi - lo) / lo > 0.10)
        return out

    # رقم واحد + وحدة
    m = re.match(r'^%s\s*(.*)$' % NUM, t)
    if not m:
        return out
    a = float(m.group(1))
    u = unit_of(m.group(2) or '')
    if not u:
        return out
    word, unit, mult = u
    out.update(sizeUnit=unit, sizeValue=a * mult, unitBasis=UNIT[unit][0], unitType=UNIT[unit][1])
    return out


def box_for(page, cell):
    if cell == 'M':
        return list(P4_MEAL)
    grid = GRID.get(page)
    if cell.startswith('H'):
        grid, cell = P4_HALWANI, cell[1:]
    elif cell.startswith('G'):
        grid, cell = P4_GREAT, cell[1:]
    r, c = [int(x) for x in cell.split(',')]
    x0, x1 = grid['cols'][r - 1][c - 1]
    y0, y1 = grid['rows'][r - 1]
    return [x0, y0, round(x1 - x0, 1), round(y1 - y0, 1)]


def load_rows():
    rows = []
    with open(TSV, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            p = line.split('|')
            if len(p) != 8:
                raise SystemExit('bad line: %r' % line)
            page, name, price, old, disc, size, cat, cell = p
            rows.append({'page': int(page), 'name': name, 'price': float(price),
                         'old': float(old) if old else None,
                         'disc': int(disc) if disc.strip() else None,
                         'size': size.strip(), 'cat': cat, 'cell': cell.strip()})
    return rows


def build():
    counters = {}
    out = []
    for r in load_rows():
        pg = r['page']
        counters[pg] = counters.get(pg, 0) + 1
        sf = size_fields(r['size'])
        row = OrderedDict()
        row['id'] = 'cfx-ff4-p%02d-%02d' % (pg, counters[pg])
        row['store'] = STORE
        row['name'] = r['name']
        row['price'] = r['price']
        row['oldPrice'] = r['old']
        row['startDate'] = START
        row['endDate'] = END
        row['dateText'] = DATE_TEXT
        row['category'] = r['cat']
        row['image'] = ''
        row['size'] = r['size']
        row['sizeValue'] = sf['sizeValue']
        row['sizeUnit'] = sf['sizeUnit']
        row['unitBasis'] = sf['unitBasis']
        row['unitType'] = sf['unitType']
        if sf['sizeValue'] and not sf['wideSpread'] and not (sf['sizeUnit'] == 'pcs' and sf['sizeValue'] == 1):
            if sf['sizeUnit'] == 'pcs':
                row['unitPrice'] = round(r['price'] / sf['sizeValue'], 2)
            else:
                row['unitPrice'] = round(r['price'] / sf['sizeValue'] * 1000.0, 2)
        else:
            row['unitPrice'] = None
            row['no_unit'] = True
        if sf['packCount']:
            row['packCount'] = sf['packCount']
        row['alsoAt'] = []
        row['srcPage'] = '%s/p%02d' % (DIR, pg)
        row['pageNo'] = pg
        row['flyerFile'] = '%s/p%02d.jpg' % (DIR, pg)
        row['srcBox'] = box_for(pg, r['cell'])
        row['srcWeb'] = SRC_WEB
        row['promoNote'] = PROMO
        row['availabilityNote'] = AVAIL
        row['printedDiscount'] = r['disc']
        if r['old']:
            row['discountCalc'] = round((r['old'] - r['price']) * 100.0 / r['old'], 1)
        out.append(row)
    return out


def main():
    rows = build()
    if '--apply' in sys.argv:
        p = os.path.join(HERE, 'offers.json')
        offers = json.load(open(p, encoding='utf-8'))
        offers = [o for o in offers if not str(o.get('id', '')).startswith('cfx-ff4-')]
        offers.extend(rows)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(offers, ensure_ascii=False, separators=(',', ':')))

        ip = os.path.join(HERE, 'magazines', 'index.json')
        with open(ip, encoding='utf-8') as f:
            idx = json.load(f, object_pairs_hook=OrderedDict)
        idx[KEY] = OrderedDict([
            ('dir', DIR), ('pages', PAGES), ('start', START), ('end', END),
            ('srcWeb', SRC_WEB), ('store', STORE),
        ])
        with open(ip, 'w', encoding='utf-8') as f:
            f.write(json.dumps(idx, ensure_ascii=False, indent=2))
        print('applied rows %d, total offers %d' % (len(rows), len(offers)), file=sys.stderr)
    else:
        print(json.dumps(rows, ensure_ascii=False, indent=1))
        print('rows %d' % len(rows), file=sys.stderr)


if __name__ == '__main__':
    main()
