#!/usr/bin/env python3
"""The size label must not contradict sizeValue.

Owner's rule, 16 December 2026: a wrong size label is worse than a wrong unit
price, because the customer reads the label directly. metro-02a64025 printed
720 g on the card while `size` said 72 g, a 10x error the customer would see.

The check does not assume one reading of the text. It builds every plausible
reading of `size` plus `name` — a single quantity, a sum of quantities with
different units, a product, a bonus pack (9+3), a fraction (1/2) — and the row
is only flagged when sizeValue matches none of them. That is what makes the
result trustworthy: on 16 Dec it left 4816 rows clean and only six rows needed
a human read, all six correct mixed-unit sums.

ERROR   sizeValue matches no reading of the printed size.
        Exit 1: the build stops, because the label is what the customer reads.

Usage: python3 tools/check-size-text.py [offers.json]
"""
import json, itertools, re, sys

AR = '٠١٢٣٤٥٦٧٨٩'
FACTOR = {'جم': 1, 'جرام': 1, 'جرامات': 1, 'كجم': 1000, 'كيلو': 1000,
          'كيلوجرام': 1000, 'ك': 1000, 'مل': 1, 'ملل': 1, 'ملي': 1,
          'مللي': 1, 'لتر': 1000, 'لترات': 1000}
# A bare 'ك' is shorthand for kilo, but only as a standalone token:
# '١٢ كوب' is twelve cups, not 12,000 of anything.
UNIT = '(' + '|'.join(sorted(FACTOR, key=len, reverse=True)) + ')(?![\u0621-\u064A])'
NUM_UNIT = r'(\d+(?:\.\d+)?)\s*(' + UNIT + ')?'


def norm(s):
    s = ''.join(str(AR.index(c)) if c in AR else c for c in str(s))
    # a comma between two digits is the decimal separator on these flyers
    # («١,٩٥ لتر» = 1.95 l), not a thousands separator
    return re.sub(r'(?<=\d)[,\u066b](?=\d)', '.', s)


def terms(row):
    """(number, unit factor) for every printed number.

    A bare number (a pack count like the 8 in "8 ظرف") carries factor 1; a
    number followed by a unit within a few characters carries that unit's
    factor. Capturing bare numbers matters: "8 ظرف × 1.8 جم" only reads as
    14.4 g if both numbers are in play.
    """
    txt = norm(row.get('size') or '') + ' ' + norm(row.get('name') or '')
    out = []
    for m in re.finditer(NUM_UNIT, txt):
        f = FACTOR.get(m.group(2) or '', 1)
        out.append((float(m.group(1)), f))
    if re.search(r'1\s*/\s*2', txt):
        out.append((0.5, 1.0))
    return out


def readings(row):
    t = terms(row)
    vals = set()
    # «سعر الكيلو» / «سعر اللتر» is a printed size with no digit in it: the row sells by the kilo (or litre) and
    # sizeValue carries 1000 g/ml. Seven Halal Market rows print exactly that (18 Dec 2026). Read as one kilo,
    # nothing else relaxed.
    txt_sz = norm(row.get('size') or '') + ' ' + norm(row.get('name') or '')
    if re.search(r'سعر\s*(?:ال)?كيلو', txt_sz) or re.search(r'سعر\s*(?:ال)?لتر', txt_sz):
        vals.add(1000.0)
    for n, f in t:
        vals.add(n * f)
    ns = [n for n, _ in t]
    fs = sorted({f for _, f in t})
    if ns:
        for f in fs:
            vals.add(sum(ns) * f)
            prod = 1.0
            for n in ns:
                prod *= n
            vals.add(prod * f)
    if re.search(r'1\s*/\s*2', norm(row.get('size') or '') + ' ' + norm(row.get('name') or '')):
        for f in fs:
            vals.add(0.5 * f)
    # "8+1 كجم" reads as nine kilos: the unit after the group applies to both
    txt_all = norm(row.get('size') or '') + ' ' + norm(row.get('name') or '')
    for a, b, u in re.findall(r'(\d+(?:\.\d+)?)\s*\+\s*(\d+(?:\.\d+)?)\s*(' + '|'.join(sorted(FACTOR, key=len, reverse=True)) + ')', txt_all):
        vals.add((float(a) + float(b)) * FACTOR[u])
    # "450 جم + 5 × 30 جم" reads as 450 + 5*30 = 600 g: one main pack plus a
    # bonus of several small packs. Added 18 Dec 2026 for alrayah-w16-p04-31
    # (كلوروكس ٤٥٠ جم + ٥ × ٣٠ جم), where the card prints both parts.
    for a, ua, n, b, ub in re.findall(
            r'(\d+(?:\.\d+)?)\s*(' + '|'.join(sorted(FACTOR, key=len, reverse=True)) + r')'
            r'\s*\+\s*(\d+(?:\.\d+)?)\s*[×xX*]\s*(\d+(?:\.\d+)?)\s*('
            + '|'.join(sorted(FACTOR, key=len, reverse=True)) + r')', txt_all):
        vals.add(float(a) * FACTOR[ua] + float(n) * float(b) * FACTOR[ub])
    bare = [n for n, f in t if f == 1]
    for k in (2, 3):
        for combo in itertools.combinations(bare, k):
            for f in fs:
                vals.add(sum(combo) * f)
                prod = 1.0
                for n in combo:
                    prod *= n
                vals.add(prod * f)
    for k in (2, 3):
        for combo in itertools.combinations(t, k):
            ns = [n for n, _ in combo]
            fs = [f for _, f in combo]
            for perm in set(itertools.permutations(zip(ns, fs))):
                prod = 1.0
                for n, f in perm:
                    prod *= n * f
                vals.add(prod)
                vals.add(sum(n * f for n, f in perm))
                # one quantity multiplied by the sum of the others ("9+3" x 105 g)
                if k == 3:
                    (a, fa), (b, fb), (c, fc) = perm
                    vals.add((a * fa + b * fb) * c * fc)
                    vals.add(a * fa * (b * fb + c * fc))
    return vals


def main(path='offers.json'):
    doc = json.load(open(path, encoding='utf-8'))
    rows = doc['offers'] if isinstance(doc, dict) else doc
    bad = []
    for o in rows:
        sv = o.get('sizeValue')
        if not sv or o.get('sizeUnit') not in ('g', 'ml'):
            continue
        vals = readings(o)
        if any(abs(sv - v) <= max(sv, 1) * 0.01 for v in vals):
            continue
        bad.append(o)
    print('%d rows checked, %d where the size label contradicts sizeValue'
          % (sum(1 for o in rows if o.get('sizeValue') and o.get('sizeUnit') in ('g', 'ml')), len(bad)))
    for o in bad:
        print('  %-22s %-13s %-40s size=%-16s sizeValue=%s %s'
              % (o['id'], o['store'], o['name'][:38], str(o.get('size'))[:14],
                 o.get('sizeValue'), o.get('sizeUnit')))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:2]))
