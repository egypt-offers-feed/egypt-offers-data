#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""كارفور: «عروض آخر سنة» (year-end-offers) — ٣٥ صفحة.

المصدر: https://www.wowdeals.me/eg/carrefour/catalogs/year-end-offers
من ٢٣ ديسمبر إلى ٣١ ديسمبر ٢٠٢٦ (مطبوع على الغلاف).
الصفحات شبكة كروت ٤ أعمدة؛ srcBox بيتحسب من الشبكة (صف/عمود) لكل كارت.
الكارت المطبوع هو مصدر الحقيقة. مفيش سعر وحدة (سلع معلبة/أجهزة).
"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STORE = 'كارفور'
DIR = 'magazines/carrefour/year-end-offers'
PAGES = 35
START = '2026-12-23'
END = '2026-12-31'
DATE_TEXT = 'من ٢٣ ديسمبر إلى ٣١ ديسمبر ٢٠٢٦'
SRC_WEB = 'https://www.wowdeals.me/eg/carrefour/catalogs/year-end-offers'
SRC_JSONL = '/downloads/sb/carrefour-ye.jsonl'
COLS = 4
SINGLE = {1: [[1.5, 55, 32, 97]]}



AR_D = '٠١٢٣٤٥٦٧٨٩'
SIMPLE_QTY = re.compile(r'^(\d+(?:\.\d+)?)\s*(جم|جرام|كجم|كيلو|كيلوجرام|مل|ملل|ملي|لتر)$')
BUNDLE_QTY = re.compile(r'^(\d+)\s*[×x*]\s*(\d+(?:\.\d+)?)\s*(جم|جرام|كجم|مل|لتر)$')
RANGE_QTY = re.compile(r'^(\d+)\s*-\s*(\d+)\s*(جم|جرام|كجم|مل|لتر)$')
PCS_QTY = re.compile(r'^(\d+)\s*(?:قطعة|قطع)$')
PCS_BUNDLE = re.compile(r'^(\d+)\s*[×x*]\s*(\d+)\s*(?:قطعة|قطع)$')


def _norm(s):
    return ''.join(str(AR_D.index(c)) if c in AR_D else c for c in str(s))


def unit_fields(size, price):
    """سعر الوحدة لما المقاس بسيط (كمية واحدة، وحدة واحدة). غير كده مفيش تخمين."""
    t = _norm(size or '').strip()
    if not t:
        return {}
    mp = PCS_BUNDLE.match(t)
    if mp:
        v = float(mp.group(1)) * float(mp.group(2))
        return {'sizeValue': v, 'sizeUnit': 'pcs', 'unitBasis': 'قطعة',
                'unitPrice': round(price / v, 2)}
    mp1 = PCS_QTY.match(t)
    if mp1:
        v = float(mp1.group(1))
        return {'sizeValue': v, 'sizeUnit': 'pcs', 'unitBasis': 'قطعة',
                'unitPrice': round(price / v, 2)}
    mr = RANGE_QTY.match(t)
    mb = BUNDLE_QTY.match(t)
    if mr:  # مدى مطبوع: الحد الأدنى هو اللي بيتحسب، زي باقي الداتا
        q = float(mr.group(1))
        u = mr.group(3)
    elif mb:  # باكدج N × M: الإجمالي هو اللي بيتحسب
        q = float(mb.group(1)) * float(mb.group(2))
        u = mb.group(3)
    elif any(h in t for h in ('×', '*', '+', 'أو', ' او ', 'مجان', 'هدية')):
        return {}
    else:
        m = SIMPLE_QTY.match(t)
        if not m:
            return {}
        q = float(m.group(1))
        u = m.group(2)
    if u in ('كجم', 'كيلو', 'كيلوجرام'):
        v, su, basis = q * 1000.0, 'g', 'كجم'
    elif u in ('لتر',):
        v, su, basis = q * 1000.0, 'ml', 'لتر'
    elif u in ('جم', 'جرام'):
        v, su, basis = q, 'g', 'كجم'
    else:
        v, su, basis = q, 'ml', 'لتر'
    if v <= 0:
        return {}
    return {'sizeValue': v, 'sizeUnit': su, 'unitBasis': basis,
            'unitPrice': round(price / v * 1000.0, 2)}


def pkey(name):
    return re.sub(r'[\s\-–—.,،:()\[\]/\\*+%×]', '', name)


def build():
    cards = [json.loads(l) for l in open(SRC_JSONL, encoding='utf-8') if l.strip()]
    EXPLICIT = {}
    bp = os.path.join(HERE, 'tools/carrefour-ye-boxes.json')
    if os.path.exists(bp):
        EXPLICIT = json.load(open(bp, encoding='utf-8'))
    bypage = {}
    for c in cards:
        bypage.setdefault(c['p'], []).append(c)
    out = []
    for p in sorted(bypage):
        cs = bypage[p]
        n = len(cs)
        if p in SINGLE:
            boxes = SINGLE[p]
        else:
            rows = math.ceil(n / COLS)
            h = (97.0 - 1.5) / rows
            w = (98.0 - 1.5) / COLS
            boxes = []
            for i in range(n):
                rr, cc = divmod(i, COLS)
                boxes.append([round(1.5 + cc * w, 1), round(1.5 + rr * h, 1), round(w - 0.5, 1), round(h - 0.5, 1)])
        for i, c in enumerate(cs):
            rid = 'carrefour-ye23-p%02d-%02d' % (p, i + 1)
            x0, y0, w, h = EXPLICIT.get(rid) or boxes[i]
            uf = unit_fields(c.get('s'), c['pr'])
            out.append({
                'id': 'carrefour-ye23-p%02d-%02d' % (p, i + 1),
                'store': STORE,
                'name': c['n'],
                'price': c['pr'],
                'oldPrice': c.get('op'),
                'startDate': START,
                'endDate': END,
                'dateText': DATE_TEXT,
                'endType': 'date',
                'category': c['cat'],
                'image': '',
                'size': c.get('s') or '',
                'sizeValue': uf.get('sizeValue'),
                'sizeUnit': uf.get('sizeUnit', ''),
                'unitBasis': uf.get('unitBasis', ''),
                'unitType': '',
                'unitPrice': uf.get('unitPrice'),
                'alsoAt': [],
                'srcPage': '%s/p%02d' % (DIR, p),
                'pageNo': p,
                'flyerFile': '%s/p%02d.jpg' % (DIR, p),
                'srcBox': [x0, y0, w, h],
                'srcWeb': SRC_WEB,
                'qtyText': '',
                'qtyBasis': 'name',
                'pricePerPiece': c['pr'],
                'productKey': pkey(c['n']),
                'availabilityNote': '',
                'branchNote': None,
                'packCount': c.get('pc'),
                'printedDiscount': None,
                'printedSavings': None,
                'discountCalc': round((c['op'] - c['pr']) * 100.0 / c['op'], 1) if c.get('op') else None,
            })
    return out


if __name__ == '__main__':
    rows = build()
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == '--apply':
        p = os.path.join(HERE, 'offers.json')
        data = json.load(open(p, encoding='utf-8'))
        have = {r['id'] for r in data}
        new = [r for r in rows if r['id'] not in have]
        print('already on main:', len(rows) - len(new), 'new:', len(new))
        data.extend(new)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(json.dumps(data, ensure_ascii=False, separators=(',', ':')))
        print('applied %d rows -> total %d' % (len(new), len(data)))
    else:
        print('dry run: %d rows over pages %s' % (len(rows), sorted({r['pageNo'] for r in rows})))
