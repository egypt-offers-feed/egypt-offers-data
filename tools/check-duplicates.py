#!/usr/bin/env python3
"""One offer, one row: no two rows may be the same offer at the same store.

Why: on 17-18 December two duplicate pairs reached the live feed (Tamara tissues,
Rixona roll-on) and the customer saw the same offer twice. The index guard only
watches magazine keys, so nothing caught this.

A duplicate is the same store, the same normalised name, the same price and the
same normalised size. Normalising folds the differences that broke the build's
own key: spaces inside the size ("50مل" / "50 مل"), alef/ya/ta-marbuta variants
and tatweel.

Three passes, because one key is not enough. The first compares store, name,
price and size exactly. The second allows the name to differ by quantities or
filler when the size is identical. The third drops the size comparison entirely
for two rows at the same store and price whose dates overlap, as long as they
agree on the amount or one of them carries no amount at all.

The rows already known on 18 December are listed in tools/duplicate-baseline.json
and do not fail the check; they are being reviewed one by one against the flyer.
Anything NEW fails. When a baseline group is fixed, delete its line from the
baseline in the same commit, so the list can only shrink.

Exit 1 on a new duplicate group.
Usage: python3 tools/check-duplicates.py [offers.json] [--list]
"""
import json, re, sys, os, collections

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, 'duplicate-baseline.json')


AR = '٠١٢٣٤٥٦٧٨٩'
UNITS = (('ملل', 'مل'), ('مليلتر', 'مل'), ('جرام', 'جم'), ('كيلوجرام', 'كجم'),
         ('كيلو', 'كجم'), ('لترات', 'لتر'))


def norm(s):
    s = str(s or '').translate(str.maketrans(AR, '0123456789'))
    s = re.sub(r'\u0640', '', s)
    s = re.sub(r'\s+', '', s)
    for a, b in (('أ', 'ا'), ('إ', 'ا'), ('آ', 'ا'), ('ى', 'ي'), ('ة', 'ه')):
        s = s.replace(a, b)
    for a, b in UNITS:
        s = s.replace(a, b)
    return s


def tokens(name):
    """Name words, normalised, for comparing two names that share a price and size.

    Split on spaces and punctuation FIRST, then normalise each word. norm()
    deletes whitespace, so tokenising after it glued every Arabic name into a
    single token and no filler word («هدية», «مجانًا», «قطع») could ever match:
    the name-variant pass was silently blind to Arabic names until 18 December
    2026, which is why othaim-7fe2a5c01b against othaim-f334e23d read as zero
    groups even though store, price and dates were identical.
    """
    words = re.split(r'[^\w\u0600-\u06FF]+', re.sub(r'\s+', ' ', str(name or '')))
    return set(norm(w) for w in words if w)


# words that can appear in one name and not the other without making it a
# different product: the count, the unit, «أنواع», a bonus word
FILLER = {'انواع', 'قطعه', 'قطع', 'هديه', 'مجانا', 'فري', 'او', 'مع'}


SPEC = re.compile(r'مقاس|دسم|fat|size|%|٪', re.I)
PACK = re.compile(r'(\d+)[^\d×xX*]{0,14}[×xX*]\s*(\d+)')


def spec_numbers(text):
    """Numbers that name a variant, not a quantity: a fat percentage, a size.

    «Almarai Greek Yogurt 0 Fat» and «… 2 Fat» are two products at one price, and
    so are diaper «Size 3» and «Size 4». Treated as filler they made both pairs
    look like one offer on 18 December.
    """
    t = norm(text)
    out = set()
    for m in re.finditer(r'\d+(?:\.\d+)?', t):
        window = t[max(0, m.start() - 6):m.end() + 6]
        if SPEC.search(window):
            out.add(m.group(0))
    return out


def pack_shape(r):
    """The printed «200 منديل × 6» structure, so two different bundles at one price
    (White Flex 200x6 against 400x3, both 1200 tissues) are not one offer."""
    return tuple(sorted(tuple(p) for p in PACK.findall(
        norm(r.get('name') or '') + ' ' + norm(r.get('size') or ''))))


def same_product(a, b):
    """True when one name is the other plus only quantities, units or filler."""
    if spec_numbers(a) != spec_numbers(b):
        return False
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return False
    small, big = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    extra = big - small
    if len(small) < 2 or len(extra) > 6:
        return False
    for x in extra:
        if x in FILLER or re.fullmatch(r'[\d.,]+[\u0600-\u06FF]{0,4}', x) or re.fullmatch(r'[\d.,]+', x):
            continue
        return False
    return True


def span(r):
    a, b = str(r.get('startDate') or ''), str(r.get('endDate') or '')
    return (a, b) if a and b else None


def dates_overlap(a, b):
    sa, sb = span(a), span(b)
    if not sa or not sb:
        return True
    return sa[0] <= sb[1] and sb[0] <= sa[1]


def has_quantity(r):
    return bool(re.search(r'[\d\u0660-\u0669]', str(r.get('size') or '')))


def quantity_agrees(a, b):
    """The two rows must agree on the amount, or one of them must not carry one.

    A placeholder size («عرض», «وزن», empty) is exactly how the Clorel pair hid:
    the row with «عرض» carried the gift bottle's 500 g while its twin carried the
    real «١ كجم + ٥٠٠ جم».
    """
    if not has_quantity(a) or not has_quantity(b):
        return True
    va, vb = a.get('sizeValue'), b.get('sizeValue')
    if va and vb:
        if a.get('sizeUnit') == b.get('sizeUnit'):
            return abs(va - vb) <= max(va, vb) * 0.01
        return False
    return norm(a.get('size')) == norm(b.get('size'))


def dims(r):
    """Printed dimensions, so two bin bags of different sizes are not one offer."""
    t = norm(r.get('name') or '') + ' ' + norm(r.get('size') or '')
    return tuple(re.findall(r'(\d+(?:\.\d+)?)(?=\s*سم)', t))


def key(r):
    return '%s|%s|%s|%s' % (r.get('store'), norm(r.get('name')),
                            r.get('price'), norm(r.get('size')))


def main(path='offers.json'):
    data = json.load(open(path, encoding='utf-8'))
    rows = data['offers'] if isinstance(data, dict) else data
    groups = collections.defaultdict(list)
    for r in rows:
        groups[key(r)].append(r['id'])
    dup = {k: v for k, v in groups.items() if len(v) > 1}
    # a second pass: same store, same price, same size, and one name is the
    # other plus a quantity. That is how the four Othaim pairs hid on 18
    # December: «بودلز» against «يودلز», «250 جرام» appended in one name only.
    pairs = set(tuple(sorted(v)) for v in dup.values())
    by_price = collections.defaultdict(list)
    for r in rows:
        by_price[(r.get('store'), r.get('price'), norm(r.get('size')))].append(r)
    for _, rs in by_price.items():
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                a, b = rs[i], rs[j]
                if a['id'] == b['id']:
                    continue
                pair = tuple(sorted([a['id'], b['id']]))
                if pair in pairs:
                    continue
                if same_product(a.get('name'), b.get('name')):
                    pairs.add(pair)
                    k = '%s|%s|%s|%s  (name variant)' % (a.get('store'), norm(a.get('name')),
                                                         a.get('price'), norm(a.get('size')))
                    dup[k] = [a['id'], b['id']]
    # third pass: same store, same price, overlapping dates, and one name is the
    # other plus quantities or filler. The size is not compared as text, because
    # the duplicate that started this (othaim-7fe2a5c01b, 18 December) said
    # «عرض» where its twin said «١ كجم + ٥٠٠ جم». Two conditions keep the noise
    # down: the rows must agree on the amount (or one must not carry one), and
    # two different printed dimensions (سم × سم) are two different products.
    by_store_price = collections.defaultdict(list)
    for r in rows:
        by_store_price[(r.get('store'), r.get('price'))].append(r)
    for _, rs in by_store_price.items():
        for i in range(len(rs)):
            for j in range(i + 1, len(rs)):
                a, b = rs[i], rs[j]
                pair = tuple(sorted([a['id'], b['id']]))
                if pair in pairs:
                    continue
                if not dates_overlap(a, b) or not same_product(a.get('name'), b.get('name')):
                    continue
                if not quantity_agrees(a, b) or dims(a) != dims(b):
                    continue
                pa, pb = pack_shape(a), pack_shape(b)
                if pa and pb and pa != pb:
                    continue
                pairs.add(pair)
                k = '%s|%s|%s|%s  (size variant)' % (a.get('store'), norm(a.get('name')),
                                                     a.get('price'), norm(a.get('size')))
                dup[k] = [a['id'], b['id']]
    try:
        base = set(json.load(open(BASE, encoding='utf-8')))
    except FileNotFoundError:
        base = set()
    new = {k: v for k, v in dup.items() if k not in base}
    stale = base - set(dup)
    if '--list' in sys.argv:
        for k, v in sorted(dup.items()):
            print(('NEW  ' if k in new else 'base ') + k + '  ' + ','.join(v))
    for k, v in sorted(new.items()):
        print('ERROR new duplicate: %s  rows %s' % (k, ','.join(v)))
    for k in sorted(stale):
        print('note: baseline entry no longer duplicated, drop it from the baseline: %s' % k)
    print('%d rows, %d duplicate groups (%d known, %d new)'
          % (len(rows), len(dup), len(dup) - len(new), len(new)))
    return 1 if new else 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sys.exit(main(args[0] if args else 'offers.json'))
