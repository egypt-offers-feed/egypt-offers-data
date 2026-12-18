#!/usr/bin/env python3
"""One offer, one row: no two rows may be the same offer at the same store.

Why: on 17-18 December two duplicate pairs reached the live feed (Tamara tissues,
Rixona roll-on) and the customer saw the same offer twice. The index guard only
watches magazine keys, so nothing caught this.

A duplicate is the same store, the same normalised name, the same price and the
same normalised size. Normalising folds the differences that broke the build's
own key: spaces inside the size ("50مل" / "50 مل"), alef/ya/ta-marbuta variants
and tatweel.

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
    """Name words, normalised, for comparing two names that share a price and size."""
    t = norm(name)
    return set(x for x in re.split(r'[^\w\u0600-\u06FF]+', t) if x)


# words that can appear in one name and not the other without making it a
# different product: the count, the unit, «أنواع», a bonus word
FILLER = {'انواع', 'قطعه', 'قطع', 'هديه', 'مجانا', 'فري', 'او', 'مع', 'بلس'}


def same_product(a, b):
    """True when one name is the other plus only quantities, units or filler."""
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
