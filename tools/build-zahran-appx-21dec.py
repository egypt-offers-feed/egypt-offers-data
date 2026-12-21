#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""زهران ماركت: «عروض حصرية لمحمّلي تطبيق زهران ماركت» — ١٦ صفحة، ٢١–٢٣ ديسمبر ٢٠٢٦.

المصدر: https://www.wowdeals.me/eg/zahran-market/catalogs/app-exclusive-offers
ص١ غلاف. ص٢–١٥ كروت (٢×٢ أو كارت عريض فوق + صف تحت)، ص١٦ ٣×٢.
السعر الكبير + المشطوب من الكارت، ونسبة الخصم المطبوعة على بادج DISCOUNT في printedDiscount
ومقارنتها بالحساب في discountCalc. مبلغ «وفر X EGP» مطبوع كمان واتطابق مع (المشطوب - السعر) يدويًا.

التشغيل: python3 tools/build-zahran-appx-21dec.py [--apply]
"""
import json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TSV = os.path.join(HERE, 'tools', 'data', 'zh-appx-rows.tsv')
STORE = 'زهران ماركت'
KEY = 'zahran-market/app-exclusive-offers'
DIR = 'magazines/zahran-market/app-exclusive-offers'
PAGES = 16
START = '2026-12-21'
END = '2026-12-23'
DATE_TEXT = 'من ٢١ إلى ٢٣ ديسمبر ٢٠٢٦ (عروض حصرية لمحمّلي تطبيق زهران ماركت)'
PROMO = 'عروض حصرية لمحمّلي تطبيق زهران ماركت'
AVAIL = None
SRC_WEB = 'https://www.wowdeals.me/eg/zahran-market/catalogs/app-exclusive-offers'

AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩٫', '0123456789.')

# صندوق كل كارت: (x0, y0, x1, y1) بالنسبة المئوية من الصفحة
TL2, TR2 = (11.0, 19.5, 49.7, 57.0), (50.5, 19.5, 89.0, 57.0)
BL2, BR2 = (11.0, 57.8, 49.7, 93.5), (50.5, 57.8, 89.0, 93.5)
WIDE = (11.0, 19.5, 89.0, 57.0)
TLS, TRW = (7.0, 19.5, 35.0, 57.0), (36.0, 19.5, 92.5, 57.0)
BL3, BM3, BR3 = (7.0, 57.8, 35.0, 93.5), (36.0, 57.8, 64.0, 93.5), (65.0, 57.8, 92.5, 93.5)
T3 = [(7.0, 19.5, 35.0, 57.0), (36.0, 19.5, 64.0, 57.0), (65.0, 19.5, 92.5, 57.0)]
B3 = [BL3, BM3, BR3]

G22 = {'TL': TL2, 'TR': TR2, 'BL': BL2, 'BR': BR2}
GW2 = {'W1': WIDE, 'BL': BL2, 'BR': BR2}
GW3 = {'W1': WIDE, 'BL': BL3, 'BM': BM3, 'BR': BR3}
GTOP2 = {'TL': TLS, 'TR': TRW, 'BL': BL2, 'BR': BR2}
GTOP2_3 = {'TL': TLS, 'TR': TRW, 'BL': BL3, 'BM': BM3, 'BR': BR3}
G32 = {'TL': T3[0], 'TM': T3[1], 'TR': T3[2], 'BL': B3[0], 'BM': B3[1], 'BR': B3[2]}

LAYOUT = {2: G22, 3: G22, 4: G22, 5: G22, 9: G22, 10: G22, 11: G22,
          6: GW2, 7: GW2, 12: GW3, 14: GW2, 15: GW2,
          8: GTOP2_3, 13: GTOP2, 16: G32}

UNIT = {'g': ('كجم', 'وزن'), 'ml': ('لتر', 'حجم'), 'pcs': ('قطعة', 'عدد')}
UNIT_MAP = [('كجم', 'g', 1000.0), ('كيلو', 'g', 1000.0), ('جم', 'g', 1.0), ('جرام', 'g', 1.0), ('غ', 'g', 1.0),
            ('لتر', 'ml', 1000.0), ('مل', 'ml', 1.0),
            ('قطعة', 'pcs', 1.0), ('قطع', 'pcs', 1.0), ('عبوة', 'pcs', 1.0), ('بكرة', 'pcs', 1.0),
            ('فوطة', 'pcs', 1.0), ('فلتر', 'pcs', 1.0)]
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

    m = re.match(r'^%s\s*([^0-9]*?)\s*[×xX*]\s*%s\s*([^0-9]*)$' % (NUM, NUM), t)
    if m:
        a, ua, b = float(m.group(1)), m.group(2), float(m.group(3))
        u = unit_of(ua) or unit_of(m.group(4) or '')
        if u:
            word, unit, mult = u
            out.update(sizeUnit=unit, sizeValue=a * mult * b, packCount=int(b),
                       unitBasis=UNIT[unit][0], unitType=UNIT[unit][1])
        return out

    mult2 = 1.0
    mp = re.search(r'[×xX*]\s*%s\s*$' % NUM, t)
    if mp:
        mult2 = float(mp.group(1))
        t = t[:mp.start()].strip()

    # «٤+١ قطعة» أو «٦+١ بكرة»: العدد الكلي = a + b، والحجم = الحجم الداخلي × العدد
    ms = re.search(r'%s\s*\+\s*%s' % (NUM, NUM), t)
    if ms:
        a, b = float(ms.group(1)), float(ms.group(2))
        pack = int(a + b)
        head = t[:ms.start()].strip()
        u = unit_of(head) or unit_of(t[ms.end():])
        if u:
            word, unit, mult = u
            lead = re.match(r'^%s' % NUM, head)
            inner = float(lead.group(1)) * mult if lead else (1.0 if unit == 'pcs' else None)
            if inner is not None:
                out.update(sizeUnit=unit, sizeValue=inner * pack, packCount=pack,
                           unitBasis=UNIT[unit][0], unitType=UNIT[unit][1])
        return out

    # عدة مقاسات على كارت واحد («٣٦-٤٠-٤٤ قطعة»): مفيش مقاس واحد ولا سعر وحدة
    if re.match(r'^%s(\s*[-–]\s*%s){2,}' % (NUM, NUM), t):
        return out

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

    m = re.match(r'^%s\s*(.*)$' % NUM, t)
    if not m:
        return out
    a = float(m.group(1))
    u = unit_of(m.group(2) or '')
    if not u:
        return out
    word, unit, mult = u
    out.update(sizeUnit=unit, sizeValue=a * mult * mult2,
               packCount=int(mult2) if mult2 > 1 else None,
               unitBasis=UNIT[unit][0], unitType=UNIT[unit][1])
    return out


def box_for(page, cell):
    x0, y0, x1, y1 = LAYOUT[page][cell]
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
        row['id'] = 'zahran-appx-p%02d-%02d' % (pg, counters[pg])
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
        offers = [o for o in offers if not str(o.get('id', '')).startswith('zahran-appx-')]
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
