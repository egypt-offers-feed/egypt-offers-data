#!/usr/bin/env python3
"""A printed gift is part of what the customer buys.

Owner's rule, 18 December 2026: never compute a unit price from a size that
leaves out a printed gift. Three rows broke it the same day — othaim-7fe2a5c01b
sold «١ كجم + ٥٠٠ جم هدية» at 59.95 but carried sizeValue 500 g (the gift) and
119.9/kg; fergany-p06-2-1 «٨+٢ × ٨٠ جم» carried 640 g; fergany-p37-1-1
«٥٠٠ مل + ١ مجانًا», two bottles in the photo, carried 500 ml.

The check only looks at rows that publish a unit price: a gift that is missing
from the size only matters when the kilo or litre is computed from it.

It reads three printed shapes:
  A unit + B unit        «١ كجم + ٥٠٠ جم هدية»      -> A + B
  N × B unit + M مجانًا  «٨ × ٨٠ جم + ٢ مجانًا»    -> (N + M) × B
  Q unit, then «+ M مجانًا» with no unit on M       -> Q × (1 + M)
and flags the row when the total it finds is larger than sizeValue.

ERROR   a gift is printed and the published unit price leaves it out.
        Exit 1: the row stops publication until the size is fixed.

Left alone: a gift with no weight of its own (a mug, a brush, a box), a zero
bonus, «اشتري ٤ واحصل على ١» wording where the count is already the total, and
rows without a unit price.

Usage: python3 tools/check-gift-size.py [offers.json]
"""
import json, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
MULT = {'جم': 1, 'جرام': 1, 'جرامات': 1, 'كجم': 1000, 'كيلو': 1000,
        'كيلوجرام': 1000, 'مل': 1, 'ملل': 1, 'ملي': 1, 'مللي': 1,
        'لتر': 1000, 'لترات': 1000}
UNIT = '(?:' + '|'.join(sorted(MULT, key=len, reverse=True)) + ')'
GIFT = re.compile(r'مجان|هدي|هديه|جاني')
BUNDLE = re.compile(r'(\d+(?:\.\d+)?)\s*[×xX*]\s*(\d+(?:\.\d+)?)\s*(' + UNIT + r')\s*\+'
                    r'\s*(\d+(?:\.\d+)?)\s*(?:مجان|هدي)')
BARE_GIFT = re.compile(r'\+\s*(\d+(?:\.\d+)?)\s*(?:مجان|هدي)')
BUY_GET = re.compile(r'واحصل|اشتري|اشترى|هتحصل')


def norm(s):
    s = ''.join(str(AR.index(c)) if c in AR else c for c in str(s or ''))
    return re.sub(r'(?<=\d)[,\u066b](?=\d)', '.', s)


def family(unit):
    return 'ml' if unit in ('مل', 'ملل', 'ملي', 'مللي', 'لتر', 'لترات') else 'g'


def pairs(text):
    return [(float(n), u, m.start(), m.end())
            for m in re.finditer(r'(\d+(?:\.\d+)?)\s*(' + UNIT + ')', text)
            for n, u in [(m.group(1), m.group(2))]]


def gift_total(row):
    """The largest total the print supports once the gift is counted, in base units."""
    size = norm(row.get('size') or '')
    text = size + ' ' + norm(row.get('name') or '')
    fam = 'ml' if row.get('sizeUnit') == 'ml' else 'g'
    if not GIFT.search(text):
        return None
    out = []

    # N × B unit + M مجانًا
    for n, b, u, m in BUNDLE.findall(text):
        if family(u) == fam:
            out.append((float(n) + float(m)) * float(b) * MULT[u])

    # A unit + B unit (words may sit between the two, so use positions)
    ps = [p for p in pairs(text) if family(p[1]) == fam]
    for (a, ua, _, ea), (b, ub, sb, _) in zip(ps, ps[1:]):
        if '+' in text[ea:sb]:
            out.append(a * MULT[ua] + b * MULT[ub])

    # Q unit then a bare «+ M مجانًا» with no unit of its own
    if len(ps) == 1 and '×' not in size and not BUY_GET.search(text):
        m = BARE_GIFT.search(text)
        if m:
            out.append(ps[0][0] * MULT[ps[0][1]] * (1 + float(m.group(1))))
    return max(out) if out else None


def main(path='offers.json'):
    doc = json.load(open(path, encoding='utf-8'))
    rows = doc['offers'] if isinstance(doc, dict) else doc
    checked = bad = 0
    for r in rows:
        sv = r.get('sizeValue')
        if not sv or r.get('sizeUnit') not in ('g', 'ml') or r.get('unitPrice') is None:
            continue
        checked += 1
        total = gift_total(r)
        if total and total > sv * 1.02:
            bad += 1
            print('ERROR gift not counted: %-22s %-13s %-42s size=%-18s sizeValue=%s%s  print supports %s  unitPrice=%s'
                  % (r['id'], r.get('store', ''), str(r.get('name'))[:40], str(r.get('size'))[:16],
                     sv, r.get('sizeUnit'), round(total), r.get('unitPrice')))
    print('%d rows with a unit price, %d where the gift is missing from the size' % (checked, bad))
    return 1 if bad else 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sys.exit(main(args[0] if args else 'offers.json'))
