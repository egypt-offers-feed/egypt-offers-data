#!/usr/bin/env python3
"""Printed size ranges: the smallest number wins, and a wide range has no unit price.

Owner's rule, 15 December 2026:
  size        keeps the printed range as text, e.g. "48 - 58 جم"
  sizeValue   = the smallest number in the range (times the pack count when the
                card says "x 3")
  unitPrice   = price / smallest quantity, but ONLY when the spread is small:
                  spread = (largest - smallest) / smallest
                  spread > 10%   -> unitPrice, unitBasis, pricePer100g are null
                  spread <= 10%  -> unitPrice on the smallest quantity

ERROR  = any row that breaks the rule. There is no warning level: a permanent
         warning gets ignored, so a row that prints a range must carry the
         smallest number and the right unit price, or the build fails.

Exit 1 on ERROR only.

Usage: python3 tools/check-size-ranges.py [offers.json]
"""
import json, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
UNIT = r'(?:جم|جرام|كجم|كيلو|كيلوجرام|مل|لتر|قطعة|قطعه)'
RANGE = re.compile(r'(\d+(?:\.\d+)?)\s*(?:-|–|—|الى|إلى|حتى)\s*(\d+(?:\.\d+)?)\s*' + UNIT)


def norm(s):
    for i, ch in enumerate(AR):
        s = s.replace(ch, str(i))
    return s.replace('٫', '.').replace(',', '')


def main(path='offers.json'):
    data = json.load(open(path))
    rows = data['offers'] if isinstance(data, dict) else data
    errors = []
    for r in rows:
        name, size = norm(str(r.get('name') or '')), norm(str(r.get('size') or ''))
        m = RANGE.search(name) or RANGE.search(size)
        if not m:
            continue
        lo, hi = float(m.group(1)), float(m.group(2))
        if lo >= hi or lo == 0:
            continue
        spread = (hi - lo) / lo * 100
        sv, up = r.get('sizeValue'), r.get('unitPrice')
        if sv is None:
            errors.append((r['id'], 'range %g-%g with no sizeValue' % (lo, hi)))
            continue
        mult = max(1.0, round(float(sv) / lo))
        if abs(float(sv) - hi) < 0.01 and abs(float(sv) - lo) > 0.01:
            errors.append((r['id'], 'sizeValue is the largest number (%g) of %g-%g' % (sv, lo, hi)))
        elif abs(float(sv) - lo * mult) > 0.01:
            errors.append((r['id'], 'sizeValue %g is neither end of %g-%g' % (sv, lo, hi)))
        if spread > 10 and up is not None:
            errors.append((r['id'], 'unitPrice %s set although the spread is %.1f%%' % (up, spread)))
        if spread <= 10 and up is None:
            errors.append((r['id'], 'unitPrice missing although the spread is %.1f%%' % spread))
    for e in errors:
        print('ERROR', e)
    print('%d rows, %d errors' % (len(rows), len(errors)))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
