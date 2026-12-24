#!/usr/bin/env python3
"""Pre-commit gate for offers.json (main, 24 Dec 08:33).

Runs the checks that used to stop publishing after the fact, before the commit:

  1. sizeUnit / unitBasis / unitType must come from the known lists.
     sizeUnit  g | ml | pcs | kg | l | cm
     unitBasis كجم | لتر | قطعة
     unitType  وزن | حجم | عدد | قطعة
     (empty / null is allowed: it means "no unit price")
  2. A percentage printed inside the NAME must agree with the two prices within
     1 point; otherwise the percentage phrase is removed from the name (and the
     productKey rebuilt). The discount is shown from the numbers, not the name.
  3. printedDiscount must agree with the two prices within 1 point; otherwise it
     is dropped (same rule as fix_printed_discount.py, TOL 1).

Usage:
  python3 tools/precommit-check.py            # report only, exit 1 if bad
  python3 tools/precommit-check.py --apply    # fix what is fixable, then verify
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fix_printed_discount import normalize  # noqa: E402

SIZE_UNITS = {'g', 'ml', 'pcs', 'kg', 'l', 'cm'}
UNIT_BASIS = {'كجم', 'لتر', 'قطعة'}
UNIT_TYPES = {'وزن', 'حجم', 'عدد', 'قطعة'}
TOL = 1.0

AR = '٠١٢٣٤٥٦٧٨٩'
PCT = re.compile(r'(\d+|[٠-٩]+)\s*[٪%]')
# Only a percentage presented as a DISCOUNT is a claim about the two prices.
# «شيكولاته ٨٠٪» / «زبادي ٧٪ دسم» / «قطن ١٠٠٪» are product attributes, and
# «زيادة ٢٠٪ مجانا» is a quantity gift - none of them is a discount claim.
DISC = re.compile(r'(?:خصم|وفر|توفير)\s*(\d+|[٠-٩]+)\s*[٪%]|(\d+|[٠-٩]+)\s*[٪%]\s*(?:خصم|وفر|توفير)')


def to_int(s):
    return int(''.join(str(AR.index(c)) if c in AR else c for c in s))


def pkey(name, size):
    return name.replace(' ', '') + '|' + (size or '').replace(' ', '')


def name_percent(name):
    m = DISC.search(name or '')
    if not m:
        return None
    return to_int(m.group(1) or m.group(2))


def strip_percent(name):
    """Remove a printed DISCOUNT phrase from a name."""
    n = DISC.sub('', name)
    n = re.sub(r'(?:خصم|وفر|توفير)\s*$', '', n)     # a bare «خصم» left behind
    n = re.sub(r'\s{2,}', ' ', n).strip(' -–')
    return n.strip()


SIZE_UNIT_FIX = {'L': 'l', 'rolls': 'pcs'}
UNIT_BASIS_FIX = {'بكرة': 'قطعة'}


def check(rows, apply=False):
    bad_units, bad_name, bad_pd = [], [], []
    for r in rows:
        for field, allowed, fixmap in (('sizeUnit', SIZE_UNITS, SIZE_UNIT_FIX),
                                       ('unitBasis', UNIT_BASIS, UNIT_BASIS_FIX),
                                       ('unitType', UNIT_TYPES, {})):
            v = r.get(field)
            if v in (None, ''):
                continue
            if v not in allowed:
                bad_units.append((r['id'], field, v))
                if apply and v in fixmap:
                    r[field] = fixmap[v]
        p, o = r.get('price'), r.get('oldPrice')
        pct = name_percent(r.get('name'))
        if pct is not None and o and p and o > p:
            calc = round((o - p) * 100.0 / o, 1)
            if abs(pct - calc) > TOL:
                bad_name.append((r['id'], pct, calc, r.get('name')))
                if apply:
                    r['name'] = strip_percent(r['name'])
                    r['productKey'] = pkey(r['name'], r.get('size'))
        pd = r.get('printedDiscount')
        if pd is not None and o and p and o > p:
            calc = round((o - p) * 100.0 / o, 1)
            if abs(pd - calc) > TOL:
                bad_pd.append((r['id'], pd, calc))
    if apply and bad_pd:
        normalize(rows)          # drops printedDiscount over tolerance
    return bad_units, bad_name, bad_pd


if __name__ == '__main__':
    path = os.path.join(HERE, '..', 'offers.json')
    rows = json.load(open(path, encoding='utf-8'))
    apply = '--apply' in sys.argv
    bu, bn, bp = check(rows, apply=apply)
    print('rows %d | bad unit values %d | name %% off by >1pt %d | printedDiscount off %d'
          % (len(rows), len(bu), len(bn), len(bp)))
    for b in bu:
        print('  UNIT  %s %s=%r' % b)
    for b in bn:
        print('  NAME  %s printed %s%% vs %s%%  %s' % (b[0], b[1], b[2], b[3]))
    for b in bp:
        print('  PD    %s printed %s vs %s' % b)
    if apply:
        with open(path, 'w', encoding='utf-8') as f:
            f.write(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
        bu2, bn2, bp2 = check(rows)
        print('after apply: bad units %d | names %d | printedDiscount %d' % (len(bu2), len(bn2), len(bp2)))
        sys.exit(0 if not (bu2 or bn2 or bp2) else 1)
    sys.exit(0 if not (bu or bn or bp) else 1)
