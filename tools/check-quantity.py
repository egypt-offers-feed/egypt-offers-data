#!/usr/bin/env python3
"""Blocking gate: the quantity printed on the card has to reach the row.

The build refuses to publish when a row prints a pack and carries no packCount, so
this gate refuses the same way, locally, before a push:

  A. the size prints a pack ("... × 3 قطع", "5 + 1") and packCount is empty;
  B. packCount is filled but sizeValue is neither the printed inner quantity times it
     nor, under Main's 23 Dec shape, the inner quantity of one unit;
  C. unitPrice does not match price / sizeValue for the stated unitBasis, or
     price / (sizeValue x packCount) when the row follows Main's 23 Dec shape
     (packCount = the printed count, sizeValue = the size of one unit).

Only rows whose sizeUnit is a count (pcs) are held to A and B: a weight or volume
size like "12 × 600 مل" already carries its total in grams or millilitres, and the
piece count of a bottle pack is not what the customer compares.
Rows listed in tools/quantity-baseline.json were known before the gate existed;
anything else exits 1.
Usage: python3 tools/check-quantity.py [offers.json]
"""
import json, os, re, sys

AR = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
SPLIT = re.compile(r'(\d+)\s*\+\s*(\d+)')
TIMES = re.compile(r'(\d+)\s*[×xX*]\s*(\d+)')
UNIT = {'g': ('كجم', 1000.0), 'ml': ('لتر', 1000.0),
        'pcs': ('قطعة', 1.0), 'kg': ('كجم', 1.0), 'l': ('لتر', 1.0)}


def norm(s):
    return str(s or '').translate(AR)


def printed_pack(row):
    """(inner, count, source) when the size prints a pack, else None."""
    text = norm(row.get('size'))
    if not text:
        return None
    # «مقاس ٦٠×١٢٠ سم» is a dimension, not a pack: 60 by 120 centimetres of towel
    # read as «60 × 120 pieces» and demanded a packCount on two 23 December rows.
    # «مقاسات (22×34 + 26×38 + 18×29 سم)» و«(35+39.5+45 سم)»: قايمة مقاسات، مش باكج.
    # لازم قبل التجريدين اللي تحت، عشان السلسلة تتشال كلها مرة واحدة.
    text = re.sub(r'\d+(?:\.\d+)?(?:\s*[×xX*]\s*\d+(?:\.\d+)?)?'
                  r'(?:\s*\+\s*\d+(?:\.\d+)?(?:\s*[×xX*]\s*\d+(?:\.\d+)?)?)+\s*سم', ' ', text)
    text = re.sub(r'\d+(?:\.\d+)?\s*[×xX*]\s*\d+(?:\.\d+)?\s*سم', ' ', text)
    text = re.sub(r'مقاس\s*\d+(?:\.\d+)?\s*[×xX*]\s*\d+(?:\.\d+)?', ' ', text)
    m = TIMES.search(text)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if 1 <= a <= 60 and 1 <= b <= 2000:
            return a, b, m.group(0)
    m = SPLIT.search(text)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        if 1 <= a <= 60 and 1 <= b <= 60:
            return None, a + b, m.group(0)
    return None


def main(path='offers.json'):
    rows = json.load(open(path))
    base = set()
    bp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quantity-baseline.json')
    if os.path.exists(bp):
        base = set(json.load(open(bp)))
    errors = []
    for r in rows:
        rid, pc, sv = r.get('id'), r.get('packCount'), r.get('sizeValue')
        su = r.get('sizeUnit')
        pack = printed_pack(r)
        if su == 'pcs' and pack:
            inner, count, src = pack
            if not pc:
                errors.append((rid, 'A', 'size prints %s but packCount is empty' % src))
            elif sv is not None and abs(float(sv) - count * (inner if inner else 1)) > 0.01 \
                    and abs(float(sv) - (inner if inner else 1)) > 0.01:
                errors.append((rid, 'B', 'size prints %s but sizeValue is %g' % (src, float(sv))))
        up, ub, price = r.get('unitPrice'), str(r.get('unitBasis') or '').strip(), r.get('price')
        if up is not None and ub and sv and price and su in UNIT:
            basis, factor = UNIT[su]
            if ub == basis:
                want = float(price) / (float(sv) / factor)
                # Main, 23 Dec: packCount = the printed count, sizeValue = one unit's
                # size, so the total is the product. Accept that shape too.
                alt = float(price) / (float(sv) * float(pc) / factor) if pc else None
                tol = max(0.005, 0.02 * want)
                if abs(float(up) - want) > tol and (alt is None or abs(float(up) - alt) > max(0.005, 0.02 * alt)):
                    errors.append((rid, 'C', 'unitPrice %g but price %g / sizeValue %g = %.4f %s'
                                   % (float(up), float(price), float(sv), want, ub)))
    new = [e for e in errors if e[0] not in base]
    for rid, rule, msg in errors:
        print('%s %s  %-22s %s' % ('KNOWN' if rid in base else 'NEW  ', rule, rid, msg))
    print('\n%d violations (%d known, %d new)' % (len(errors), len(errors) - len(new), len(new)))
    return 1 if new else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else 'offers.json'))
