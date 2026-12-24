#!/usr/bin/env python3
"""Shared helper: is a row's sizeValue the PER-PACK size or the pack TOTAL?

The print decides. A card that prints "5X 250 gm" (sizeValue 250, packCount 5)
stores the per-pack size; a card that prints "100 ml x 2" with sizeValue 200
stores the total. unitPrice must divide by the TOTAL quantity, so the two cases
need different arithmetic, and guessing from packCount alone breaks correct rows.
"""
import re

AR = '٠١٢٣٤٥٦٧٨٩'
U = r'(كجم|كج|جم|جرام|ملل|مل|لتر|قطعة|قطع|قطعه|ق|منديل|pcs|kg|g|ml|l)'
NUM = r'(\d+(?:\.\d+)?)'


def ar2en(s):
    return ''.join(str(AR.index(c)) if c in AR else c for c in s)


def to_base(v, u):
    u = u.lower()
    if u in ('جم', 'جرام', 'g'):
        return v, 'g'
    if u in ('كجم', 'كج', 'kg'):
        return v * 1000, 'g'
    if u in ('مل', 'ملل', 'ml'):
        return v, 'ml'
    if u in ('لتر', 'ل', 'l'):
        return v * 1000, 'ml'
    return v, 'pcs'


def pack_of(row):
    """(per_pack_base, count, unit) when the print shows 'size x count', else None."""
    t = ar2en(((row.get('size') or '') + ' || ' + (row.get('name') or ''))).replace('٫', '.')
    m = re.search(NUM + r'\s*' + U + r'\s*[×xX*]\s*(\d+)', t, re.I)
    if m:
        v, u, n = float(m.group(1)), m.group(2), float(m.group(3))
        if n > 1:
            bv, bu = to_base(v, u)
            return bv, n, bu
    m = re.search(r'(\d+)\s*[×xX*]\s*' + NUM + r'\s*' + U, t, re.I)
    if m:
        n, v, u = float(m.group(1)), float(m.group(2)), m.group(3)
        if n > 1:
            bv, bu = to_base(v, u)
            return bv, n, bu
    m = re.search(r'(\d+)\s*ق\s*' + NUM + r'\s*' + U, t, re.I)
    if m:
        n, v, u = float(m.group(1)), float(m.group(2)), m.group(3)
        if n > 1:
            bv, bu = to_base(v, u)
            return bv, n, bu
    return None


def sv_base(sv, su):
    if su in ('g', 'ml', 'pcs'):
        return float(sv)
    if su in ('kg', 'l'):
        return sv * 1000.0
    return None


def near(a, c):
    return abs(a - c) <= max(0.02, c * 0.001)


def classify(row):
    """'per-pack' | 'total' | 'unknown' for the row's sizeValue."""
    pc = row.get('packCount') or 1
    sv = row.get('sizeValue')
    if not sv:
        return 'unknown'
    b = sv_base(sv, row.get('sizeUnit'))
    if b is None:
        return 'unknown'
    po = pack_of(row)
    if not po:
        return 'unknown'
    pv, cnt, _ = po
    if near(b, pv * cnt) and not near(b, pv):
        return 'total'
    if near(b, pv) and not near(b, pv * cnt):
        return 'per-pack'
    return 'unknown'


def expected_unit_price(row):
    """unitPrice on the TOTAL quantity, or None when it cannot be computed."""
    sv = row.get('sizeValue')
    p = row.get('price')
    if not sv or p is None:
        return None
    b = sv_base(sv, row.get('sizeUnit'))
    if b is None:
        return None
    div = b / 1000.0 if row.get('sizeUnit') in ('g', 'ml') else b
    if classify(row) == 'per-pack':
        div *= (row.get('packCount') or 1)
    return round(p / div, 2)
