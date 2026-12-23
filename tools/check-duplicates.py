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
FILLER = {'انواع', 'قطعه', 'قطع', 'هديه', 'مجانا', 'فري', 'او', 'مع',
          # units: a name that repeats its own size («… 100 جرام» against «…») is
          # the same product. They were missing until 19 December 2026, which is
          # why othaim-5406cb6f against othaim-5b3a37dfde read as one row twice.
          'جم', 'جرام', 'جرامات', 'كجم', 'كيلو', 'كيلوجرام', 'مل', 'ملل',
          'ملي', 'مللي', 'لتر', 'لترات',
          # packaging words: «توك بسكويت ٣٢ جم علبة» and «توك بسكويت» are one product
          'علبه', 'كيس', 'ظرف', 'برطمان', 'كرتونه', 'باكت'}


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


def core(r):
    """The words that identify the product: no filler, no size repetition.

    A number in the name is dropped only when the row's own size already carries
    it - «أطياب لانشون دجاج 250جم» against «أطياب لانشون دجاج» with size 250 جم is
    one product. A number that is NOT in the size («اوريو … 12 قطعة» with size
    12 قطعة is the same, but «اوريو … 48جم» against it is not) keeps its word, so
    two real pack sizes stay two products.
    """
    own = set(re.findall(r'\d+(?:\.\d+)?', norm(r.get('size') or '')))
    out = set()
    for t in tokens(r.get('name')):
        if t in FILLER:
            continue
        if re.fullmatch(r'[\d.,]+', t) and t in own:
            continue
        out.add(t)
    return out


def one_edit(x, y):
    """True when two words are one keystroke apart, or the same letters reordered.

    بودلز / يودلز (one letter) and بريداوي / بريدواي (same letters, swapped) are
    one brand read twice. احمر / اصفر and الأطيب / الأصيل are two different
    products, so a wider edit distance is deliberately NOT allowed.
    """
    if x == y:
        return True
    if sorted(x) == sorted(y):
        return True
    if abs(len(x) - len(y)) > 2:
        return False
    if len(x) < 3:
        return False
    prev = list(range(len(y) + 1))
    for i, cx in enumerate(x, 1):
        cur = [i]
        for j, cy in enumerate(y, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (cx != cy)))
        prev = cur
    return prev[-1] <= 1


def same_product(a, b):
    """True when the two names name the same product.

    Same identifying words, ignoring filler words, counts and units; or the same
    words with exactly one of them misread by a keystroke (بودلز / يودلز, which
    cost a duplicate on 18 December 2026).
    """
    if spec_numbers(a.get('name')) != spec_numbers(b.get('name')):
        return False
    ca, cb = core(a), core(b)
    if len(ca) < 2 or len(cb) < 2:
        return False
    if ca == cb:
        return True
    diff = set(t for t in (ca ^ cb) if not re.fullmatch(r'[\d.,]+', t))
    if not diff:
        return True
    if len(diff) == 2:
        x, y = sorted(diff)
        return one_edit(x, y)
    return False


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
    if norm(a.get('name')) == norm(b.get('name')):
        # the same name at the same price: a size difference is a misread size on
        # one of the two rows, not a second offer (شير صابون ٤ كيلو against ١ كجم).
        return True
    va, vb = a.get('sizeValue'), b.get('sizeValue')
    if va and vb:
        if a.get('sizeUnit') == b.get('sizeUnit'):
            # ٣٢ جم against ٣٤ جم is the same pack read twice (main, 19 December);
            # ٩٠ against ١٠٠ is two packs, so the window stays under 10%.
            return abs(va - vb) <= max(va, vb) * 0.08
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
    by_id = {r['id']: r for r in rows}

    def overlaps_within(ids):
        # same store, same name, same price, same size is one offer read twice -
        # but only when the two rows are live on the same day. Two consecutive
        # catalogues that repeat an item in disjoint windows (raneen htc20 p42
        # 22-23 Dec against curtains p42 24-26 Dec) never show the customer the
        # same offer twice, so they are not a duplicate. Flagging them date-blind
        # made every renewed offer a false alarm.
        for i in range(len(ids)):
            for j in range(i + 1, len(ids)):
                if dates_overlap(by_id[ids[i]], by_id[ids[j]]):
                    return True
        return False

    dup = {}
    renewed = {}
    for k, v in groups.items():
        if len(v) < 2:
            continue
        if overlaps_within(v):
            dup[k] = v
        else:
            renewed[k] = v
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
                if same_product(a, b) and dates_overlap(a, b):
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
                if not dates_overlap(a, b) or not same_product(a, b):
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
        raw = json.load(open(BASE, encoding='utf-8'))
    except FileNotFoundError:
        raw = []
    # سطر الاستثناء ممكن يحمل توثيقه بعد « — » (المنتجان والصفحة والسبب)؛
    # المفتاح اللي بيتطابق هو اللي قبله بس، والحارس نفسه ما اتلينش.
    base = set(e.split(' \u2014 ')[0] if ' \u2014 ' in e else e for e in raw)
    new = {k: v for k, v in dup.items() if k not in base}
    stale = base - set(dup)
    if '--list' in sys.argv:
        for k, v in sorted(dup.items()):
            print(('NEW  ' if k in new else 'base ') + k + '  ' + ','.join(v))
    for k, v in sorted(new.items()):
        print('ERROR new duplicate: %s  rows %s' % (k, ','.join(v)))
    for k in sorted(stale):
        print('note: baseline entry no longer duplicated, drop it from the baseline: %s' % k)
    for k, v in sorted(renewed.items()):
        print('note: same offer in disjoint date windows, not a duplicate: %s  rows %s'
              % (k, ','.join(v)))
    print('%d rows, %d duplicate groups (%d known, %d new)'
          % (len(rows), len(dup), len(dup) - len(new), len(new)))
    return 1 if new else 0


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    sys.exit(main(args[0] if args else 'offers.json'))
