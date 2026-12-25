#!/usr/bin/env python3
"""Same product, same price, same size, but the name differs by letters.

The signal: two rows that describe one product at one price and one size, where
the difference between the names is not a digit. One of the two is a reading
error or a typo - which one only the printed card can say, so this tool reports
and never fails the build.

This is how the Beit El Gomla brand pass of 25 Dec 2026 found its misreads
(«نيتى» vs «نبتى», «البيشك» vs «اليشمك», «خبار» vs «حبار»). A pair here is a
question for the print, not a verdict.

DIGIT-ONLY pairs are left out on purpose: those are the count/size misreads
that check-quantity.py and the size guards already own.

Usage: python3 tools/check-name-variants.py [offers.json] [--ratio 0.90] [--max-diff 2]
"""
import json, re, sys, difflib
from collections import defaultdict

PUNCT = re.compile(r'[\s\-–—.,،:()\[\]/\\*+%×]')
DIGITS = re.compile(r'[٠-٩0-9]')


def norm(s):
    return PUNCT.sub('', str(s or ''))


def letters(s):
    return DIGITS.sub('', norm(s))


FOLD = str.maketrans({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ٱ': 'ا', 'ى': 'ي', 'ئ': 'ي',
                      'ؤ': 'و', 'ة': 'ه'})


def fold(s):
    """Spelling-only differences (hamza, alef maqsura, ta marbuta) fold away.

    Those pairs are the same word written twice and are not worth a print
    check; only a difference that survives the fold is a question."""
    return letters(s).translate(FOLD)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    path = args[0] if args else 'offers.json'
    ratio_min = 0.90
    max_diff = 2
    for a in sys.argv[1:]:
        if a.startswith('--ratio'):
            ratio_min = float(a.split('=', 1)[1]) if '=' in a else 0.90
        if a.startswith('--max-diff'):
            max_diff = int(a.split('=', 1)[1]) if '=' in a else 2
    rows = json.load(open(path, encoding='utf-8'))

    buckets = defaultdict(list)
    for r in rows:
        key = (round(float(r.get('price') or 0), 2), r.get('sizeValue') or '')
        buckets[key].append(r)

    pairs = []
    cosmetic = 0
    for key, group in buckets.items():
        if len(group) < 2 or len(group) > 400:
            continue
        for i in range(len(group)):
            a = group[i]
            na, la = norm(a['name']), letters(a['name'])
            for j in range(i + 1, len(group)):
                b = group[j]
                nb = norm(b['name'])
                if na == nb:
                    continue
                if abs(len(na) - len(nb)) > 6:
                    continue
                if letters(nb) == la:
                    continue          # digit-only difference: not this tool's job
                if difflib.SequenceMatcher(None, na, nb).ratio() < ratio_min:
                    continue
                if fold(na) == fold(nb):
                    cosmetic += 1
                    continue
                changed = sum(max(i2 - i1, j2 - j1) for tag, i1, i2, j1, j2
                              in difflib.SequenceMatcher(None, na, nb).get_opcodes()
                              if tag != 'equal')
                if changed > max_diff:
                    continue
                pairs.append((a['id'], a['name'], b['id'], b['name'], key[0], key[1]))

    pairs.sort()
    for p in pairs:
        print(f"PAIR {p[0]} «{p[1]}»  ||  {p[2]} «{p[3]}»  | {p[4]} | {p[5]}")
    # the TOTAL prints last so a caller that keeps only the last line keeps the count
    print(f"TOTAL {len(rows)} rows, {len(pairs)} name-variant pairs at the same price and size "
          f"(ratio >= {ratio_min}, at most {max_diff} characters apart; "
          f"{cosmetic} spelling-only pairs folded away, digit-only pairs excluded)")
    return 0


if __name__ == '__main__':
    sys.exit(main())
