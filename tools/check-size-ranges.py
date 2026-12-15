#!/usr/bin/env python3
"""Printed size on a card: one size, a two-number range, or several sizes.

Owner's rule, 15 December 2026:
  size        keeps the printed size as text, e.g. "48 - 80 جم"
  sizeValue   = the smallest number in a two-number range (times the pack
                count when the card says "x 3")
  unitPrice   = price / smallest quantity, but ONLY when the spread is small:
                  spread = (largest - smallest) / smallest
                  spread > 10%   -> unitPrice, unitBasis, pricePer100g are null
                  spread <= 10%  -> unitPrice on the smallest quantity

Three cases, and the checker must tell them apart:
  1 number    -> nothing to check (a single printed size)
  2 numbers   -> the range rule above; a missing or wrong sizeValue, or a unit
                 price on a wide spread, is an ERROR
  3+ numbers  -> the offer covers several pack sizes ("40 - 90 - 100 جم"), so
                 there is no single size: sizeValue and unitPrice must be null.
                 This is NOT a range and NOT an error.

ERROR  = any row that breaks its case. There is no warning level: a permanent
         warning gets ignored, so a row that prints a size must carry the right
         sizeValue and unit price, or the build fails.

Exit 1 on ERROR only.

Usage: python3 tools/check-size-ranges.py [offers.json]
"""
import json, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
UNIT = r'(?:جم|جرام|كجم|كيلو|كيلوجرام|مل|لتر|قطعة|قطعه)'
SEP = r'(?:-|–|—|الى|إلى|حتى)'
NUM = r'\d+(?:\.\d+)?'
# a chain of numbers joined by a dash, immediately followed by a unit
CHAIN = re.compile(r'((?:' + NUM + r')(?:\s*' + SEP + r'\s*' + NUM + r')+)\s*' + UNIT)


def norm(s):
    for i, ch in enumerate(AR):
        s = s.replace(ch, str(i))
    return s.replace('٫', '.').replace(',', '')


def main(path='offers.json'):
    data = json.load(open(path))
    rows = data['offers'] if isinstance(data, dict) else data
    errors = []
    multi = []
    for r in rows:
        name, size = norm(str(r.get('name') or '')), norm(str(r.get('size') or ''))
        m = CHAIN.search(name) or CHAIN.search(size)
        if not m:
            continue
        nums = [float(x) for x in re.findall(NUM, m.group(1))]
        if len(nums) < 2:
            continue
        sv, up = r.get('sizeValue'), r.get('unitPrice')
        if len(nums) > 2:
            # several pack sizes on one card: no single size, so no unit price
            multi.append(r['id'])
            if sv is not None:
                errors.append((r['id'], 'several sizes %s but sizeValue is %g'
                               % ('-'.join('%g' % x for x in nums), sv)))
            if up is not None:
                errors.append((r['id'], 'several sizes %s but unitPrice is %s'
                               % ('-'.join('%g' % x for x in nums), up)))
            continue
        lo, hi = nums[0], nums[1]
        if lo >= hi or lo == 0:
            continue
        spread = (hi - lo) / lo * 100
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
    print('%d rows, %d errors, %d rows print several sizes (no single size)'
          % (len(rows), len(errors), len(multi)))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
